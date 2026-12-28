"""Synthetic material only. Run from root with python -m tests.evaluate_documents."""

import json
from io import BytesIO
from pathlib import Path
from time import perf_counter
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFont

from backend.ingestion.extract import process

SAMPLE = "At dawn the green ferry leaves."
OTHER = "Three silver bells ring twice."


def image(text=SAMPLE, angle=False, noise=False):
    im = Image.new("RGB", (1150, 620), "white")
    font = ImageFont.truetype("arial.ttf", 48)
    ImageDraw.Draw(im).text((45, 60), text, font=font, fill="black")
    if noise:
        pixels = np.asarray(im).astype(float) + np.random.default_rng(42).normal(
            0, 23, (620, 1150, 1)
        )
        im = Image.fromarray(pixels.clip(0, 255).astype("uint8"))
    buf = BytesIO()
    if angle:
        exif = Image.Exif()
        exif[274] = 6
        im.rotate(90, expand=True).save(buf, "JPEG", exif=exif)
    else:
        im.save(buf, "PNG")
    return buf.getvalue()


def pdf(*pages, title="", encrypted=False):
    with pymupdf.open() as doc:
        doc.set_metadata({"title": title})
        for page in pages:
            p = doc.new_page()
            if isinstance(page, bytes):
                p.insert_image(p.rect, stream=page)
            elif isinstance(page, tuple):
                for x, y, line in page:
                    p.insert_text((x, y), line)
            elif page:
                p.insert_text((30, 80), page)
        if encrypted:
            return doc.tobytes(
                encryption=pymupdf.PDF_ENCRYPT_AES_256,
                user_pw="secret",
                owner_pw="owner",
            )
        return doc.tobytes(deflate=True)


def epub(extra=None):
    out = BytesIO()
    with ZipFile(out, "w") as z:
        z.writestr("mimetype", "application/epub+zip")
        z.writestr(
            "META-INF/container.xml",
            '<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OPS/index.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',
        )
        z.writestr(
            "OPS/index.opf",
            '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>River</dc:title><dc:language>en</dc:language><dc:identifier id="uid">river</dc:identifier></metadata><manifest><item id="b" href="second.xhtml" media-type="application/xhtml+xml"/><item id="a" href="first.xhtml" media-type="application/xhtml+xml"/></manifest><spine><itemref idref="a"/><itemref idref="b"/></spine></package>',
        )
        for file, body in [
            (
                "first",
                "<h1>River</h1><p>Water flows east.</p><script>hidden()</script>",
            ),
            (
                "second",
                "<h2>Bridge</h2><p>தமிழ் text</p><pre>if ready:\n    wait()</pre>",
            ),
        ]:
            z.writestr(
                "OPS/" + file + ".xhtml",
                '<html xmlns="http://www.w3.org/1999/xhtml"><head><title>Sample</title></head><body>'
                + body
                + "</body></html>",
            )
        if extra:
            z.writestr(*extra, compress_type=ZIP_DEFLATED)
    return out.getvalue()


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(current[-1] + 1, row[j] + 1, row[j - 1] + (x != y)))
        row = current
    return row[-1]


def evaluate():
    columns = (
        (40, 60, "North lane"),
        (330, 60, "South lane"),
        (40, 120, "North gate"),
        (330, 120, "South gate"),
    )
    chapter = "Chapter A\nRevenue     32\nx = 2 + 3\nif test:\n    print(1)"
    cases = [
        ("clean", "pdf", pdf(SAMPLE, OTHER), [SAMPLE, OTHER]),
        ("scan", "pdf", pdf(image()), [SAMPLE]),
        ("mixed", "pdf", pdf(SAMPLE, image(OTHER)), [SAMPLE, OTHER]),
        (
            "columns",
            "pdf",
            pdf(columns),
            ["North lane North gate South lane South gate"],
        ),
        ("blank", "pdf", pdf(""), [None]),
        ("rotated", "jpeg", image(OTHER, angle=True), [OTHER]),
        ("noisy", "png", image(noise=True), [SAMPLE]),
        (
            "bilingual",
            "png",
            image("Blue sky. Le ciel est bleu."),
            ["Blue sky. Le ciel est bleu."],
        ),
        ("table-math-code", "pdf", pdf(chapter), [chapter]),
        (
            "reflow",
            "epub",
            epub(),
            ["River Water flows east.", "Bridge தமிழ் text if ready: wait()"],
        ),
        ("repeated", "pdf", pdf(SAMPLE, SAMPLE), [SAMPLE, SAMPLE]),
        ("partial", "pdf", pdf(OTHER), [OTHER]),
    ]
    for name, kind, data, truth in cases:
        start = perf_counter()
        result = process(data, kind)
        seconds = round(perf_counter() - start, 3)
        assert len(result["units"]) == len(truth)
        for i, u in enumerate(result["units"]):
            expected = {
                "pdf": f"pdf:{i + 1}",
                "epub": "OPS/first.xhtml" if i == 0 else "OPS/second.xhtml",
            }.get(kind, "scan:1")
            assert u["index"] == i and u["location"] == expected
            obs = u["evidence"][u["selected"]]
            ref = " ".join(truth[i].split()) if truth[i] else None
            raw = " ".join(obs["normalized"].split())
            print(
                json.dumps(
                    {
                        "name": name,
                        "index": i,
                        "location": u["location"],
                        "method": obs["method"],
                        "quality": u["quality"],
                        "seconds": seconds,
                        "cer": round(distance(ref, raw) / len(ref), 4) if ref else None,
                        "wer": round(
                            distance(ref.split(), raw.split()) / len(ref.split()), 4
                        )
                        if ref
                        else None,
                        "output": raw,
                    }
                )
            )
    root = Path(".local/stage4-fixtures")
    root.mkdir(exist_ok=True)
    (root / "ingest.pdf").write_bytes(pdf("A lantern beside the river.", "?!"))
    with pymupdf.open() as doc:
        page = doc.new_page(width=1000, height=2000)
        page.insert_text((10, 20), ("River " * 60 + "\n") * 370, fontsize=3)
        (root / "failure.pdf").write_bytes(doc.tobytes(deflate=True))


if __name__ == "__main__":
    evaluate()
