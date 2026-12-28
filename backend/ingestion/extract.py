"""Untrusted parsers run in a bounded child. Never follow document references."""

import itertools
import json
import sys
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from backend.ingestion.quality import (
    Invalid,
    clean,
    observation,
    require,
    unit,
    validate,
)


@lru_cache(maxsize=1)
def engine():
    import rapidocr

    root = Path(rapidocr.__file__).parent / "models"
    params = {
        "EngineConfig.onnxruntime.intra_op_num_threads": 2,
        "Global.log_level": "error",
        "Det.unclip_ratio": 1.1,
        "Det.limit_type": "max",
        "Det.limit_side_len": 1280,
    }
    for part, name, digest in [
        (
            "Det",
            "PP-OCRv6_det_small",
            "090f04abcd9d9a7498bc4ebf677e4cb9bdce1fe4197ddb7e529f1ef44e1ff94f",
        ),
        (
            "Rec",
            "PP-OCRv6_rec_small",
            "6f327246b50388f3c176ae304bd95767ea6dc0c9ae92153ef8cbe210b3c14884",
        ),
        (
            "Cls",
            "ch_ppocr_mobile_v2.0_cls_mobile",
            "e47acedf663230f8863ff1ab0e64dd2d82b838fceb5957146dab185a89d6215c",
        ),
    ]:
        path = root / (name + ".onnx")
        require(
            sha256(path.read_bytes()).hexdigest() == digest,
            "Local OCR model verification failed.",
        )
        params[part + ".model_path"] = str(path)
    return rapidocr.RapidOCR(params=params)


def ocr(image, steps):
    from PIL import ImageOps, ImageStat

    image = image.convert("RGB")
    if max(image.size) > 1800:
        image.thumbnail((1800, 1800))
        steps.append("fit 1800")
    if ImageStat.Stat(image.convert("L")).stddev[0] < 18:
        image = ImageOps.autocontrast(image)
        steps.append("low contrast stretch")
    result = engine()(image)
    blocks = [
        {
            "text": t,
            "box": result.boxes[i].tolist(),
            "score": float(result.scores[i]) if result.scores is not None else None,
        }
        for i, t in enumerate(result.txts or [])
    ]
    return observation(
        "ocr",
        "RapidOCR 3.10.1 PP-OCRv6 small CPU",
        blocks,
        preprocessing=steps,
        pixels=image.size,
    )


def photo(data, kind, inspect):
    from PIL import Image, ImageOps

    with Image.open(BytesIO(data), formats=[kind.upper()]) as im:
        require(
            im.width * im.height <= 12000000
            and max(im.size) <= 6000
            and getattr(im, "n_frames", 1) == 1,
            "Image dimensions exceed limits.",
        )
        im.verify()
    with Image.open(BytesIO(data), formats=[kind.upper()]) as im:
        im.load()
        orientation = im.getexif().get(274, 1)
        if inspect:
            return {}, [], 1
        obs = ocr(ImageOps.exif_transpose(im), [f"EXIF orientation {orientation}"])
        return {}, [unit(0, "scan:1", [obs], "photograph")], 1


def pdf_pages(data, inspect):
    import pymupdf as pdf
    from PIL import Image

    pdf.TOOLS.mupdf_display_errors(False)
    pdf.TOOLS.mupdf_display_warnings(False)
    require(b"%%EOF" in data[-1024:])
    with pdf.open(stream=data, filetype="pdf") as doc:
        require(
            not doc.needs_pass
            and not doc.is_encrypted
            and not doc.metadata.get("encryption"),
            "Encrypted PDF is unsupported.",
        )
        require(
            not doc.is_repaired and not doc.embfile_count(),
            "Damaged PDF or embedded files.",
        )
        require(1 <= len(doc) <= 32, "PDF requires 1 to 32 pages.")
        meta = {
            "title": clean(doc.metadata.get("title") or "")[:240],
            "outline": [
                [level, clean(title)[:200], page]
                for level, title, page in doc.get_toc()[:200]
            ],
        }
        units = []
        for i, p in enumerate(doc):
            w, h = p.rect.width, p.rect.height
            require(
                1 <= min(w, h) and max(w, h) <= 3000 and w * h <= 4000000,
                "PDF page dimensions exceed limits.",
            )
            images = p.get_image_info()
            require(
                len(images) <= 80
                and sum(x["width"] * x["height"] for x in images) <= 24000000,
                "Excessive image resources.",
            )
            if inspect:
                continue
            flags = []
            if images:
                flags.append("image regions not interpreted")
            blocks = [
                {"text": b[4], "box": b[:4], "source_order": b[5]}
                for b in p.get_text("blocks", sort=True)
                if b[6] == 0
            ]
            words = p.get_text("words")
            separated = any(
                abs(a[1] - b[1]) < 5 and b[0] - a[2] > w * 0.12
                for a, b in itertools.pairwise(words)
            )
            if (
                separated
                or len({round(b["box"][0] / 100) for b in blocks}) > 1
                or p.get_drawings()
                or any(any(c in b["text"] for c in "=∑∫") for b in blocks)
            ):
                flags.append("layout or mathematics requires review")
            native = observation(
                "pdf",
                "PyMuPDF " + pdf.VersionBind,
                blocks,
                dimensions=[w, h],
                rotation=p.rotation,
                regions=[x["bbox"] for x in images],
            )
            evidence = [native]
            reason = "native text"
            if native["issues"]:
                pix = p.get_pixmap(
                    matrix=pdf.Matrix(
                        min(2, 1800 / max(w, h)), min(2, 1800 / max(w, h))
                    ),
                    colorspace=pdf.csGRAY,
                    alpha=False,
                )
                frame = Image.frombytes("L", (pix.width, pix.height), pix.samples)
                if frame.getextrema()[0] >= 250:
                    flags.append("visually blank")
                    reason = "blank candidate"
                else:
                    reason = "weak native text, raster fallback"
                    evidence.append(ocr(frame, ["PDF grayscale render"]))
            units.append(
                unit(
                    i,
                    f"pdf:{i + 1}",
                    evidence,
                    reason,
                    flags,
                    label=p.get_label() or None,
                )
            )
        return meta, units, len(doc)


def process(data, kind, inspect=False):
    require(0 < len(data) <= 5242880, "File must be between 1 byte and 5 MiB.")
    if kind == "epub":
        from backend.ingestion.epub import parse

        meta, units = parse(data)
        count = len(units)
    elif kind == "pdf":
        meta, units, count = pdf_pages(data, inspect)
    else:
        meta, units, count = photo(data, kind, inspect)
    if inspect:
        return {"title": meta.get("title", ""), "count": count}
    result = {
        "metadata": meta,
        "expected": count,
        "units": validate(units, count),
        "normalization": "NFC-LF-v1",
    }
    require(len(json.dumps(result)) <= 4000000, "Extraction exceeds evidence limit.")
    return result


def single_page(data, kind, index):
    import base64

    import pymupdf as pdf
    from PIL import Image, ImageOps

    if kind == "pdf":
        with pdf.open(stream=data, filetype="pdf") as source:
            p = source[index]
            z = min(2, 1800 / max(p.rect.width, p.rect.height))
            pix = p.get_pixmap(matrix=pdf.Matrix(z, z), alpha=False)
            frame = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    else:
        require(kind in ("png", "jpeg") and index == 0)
        with Image.open(BytesIO(data), formats=[kind.upper()]) as im:
            frame = ImageOps.exif_transpose(im).convert("RGB")
            frame.thumbnail((1800, 1800))
    out = BytesIO()
    Image.frombytes("RGB", frame.size, frame.tobytes()).save(out, "PDF", resolution=144)
    require(out.tell() < 5242880)
    return {"pdf": base64.b64encode(out.getvalue()).decode()}


def reader_page(data, index):
    import base64

    import pymupdf as pdf

    _, _, count = pdf_pages(data, True)
    require(0 <= index < count, "Page outside document.")
    with pdf.open(stream=data, filetype="pdf") as source:
        page = source[index]
        scale = min(3, 2048 / max(page.rect.width, page.rect.height))
        image = page.get_pixmap(
            matrix=pdf.Matrix(scale, scale),
            colorspace=pdf.csRGB,
            alpha=False,
            annots=False,
        )
        return {"count": count, "png": base64.b64encode(image.tobytes("png")).decode()}


if __name__ == "__main__":
    try:
        data = sys.stdin.buffer.read(5242881)
        answer = (
            reader_page(data, int(sys.argv[2][5:]))
            if sys.argv[2].startswith("view:") and sys.argv[1] == "pdf"
            else single_page(data, sys.argv[1], int(sys.argv[2]))
            if sys.argv[2].isdigit()
            else process(data, sys.argv[1], sys.argv[2] == "inspect")
        )
    except Invalid as exc:
        answer = {"error": str(exc)}
    except Exception:  # noqa: BLE001 - native parser messages may contain private text
        answer = {
            "error": "Malformed or unsupported content, or local engine unavailable."
        }
    sys.stdout.buffer.write(
        b"\nBIBLION:" + json.dumps(answer, allow_nan=False).encode()
    )
