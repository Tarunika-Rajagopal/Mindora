"""Synthetic reader fixtures. Enumerate integer sets independently of interval code."""

from base64 import b64decode
from itertools import product
from pathlib import Path
from time import perf_counter

import pymupdf

from backend.ingestion.quality import Invalid
from backend.ingestion.sandbox import run
from backend.reading.domain import coverage
from tests.evaluate_documents import epub, image, pdf


def fixtures():
    folder = Path(".local/stage7")
    folder.mkdir(exist_ok=True, parents=True)
    raw = pdf("Front matter", "Printed page 1", image())
    with pymupdf.open(stream=raw, filetype="pdf") as f:
        f[2].set_rotation(90)
        f[0].set_cropbox(pymupdf.Rect(0, 0, 510, 720))
        f.set_page_labels(
            [
                {"startpage": 0, "style": "r"},
                {"startpage": 1, "style": "D", "firstpagenum": 1},
            ]
        )
        data = f.tobytes()
    (folder / "River.pdf").write_bytes(data)
    (folder / "Excerpt.pdf").write_bytes(pdf("River B printed page 2"))
    (folder / "River.epub").write_bytes(epub())
    return data


def evaluate():
    data = fixtures()
    for name, raw in [
        ("mixed", data),
        ("native", pdf("Separate edition")),
        ("scan", pdf(image())),
    ]:
        count = run(raw, "pdf", inspect=True)["count"]
        for i in range(count):
            t = perf_counter()
            page = run(raw, "pdf", inspect=True, page=f"view:{i}")
            assert page["count"] == count and b64decode(page["png"]).startswith(
                b"\x89PNG"
            )
            print(name, i + 1, round((perf_counter() - t) * 1000, 2), "ms")
    r = run(epub(), "epub")
    assert [u["chapter"] for u in r["units"]] == ["a", "b"]
    assert "hidden()" not in str(r)
    for bad in (b"%PDF-bad", pdf("private", encrypted=True)):
        try:
            run(bad, "pdf", inspect=True, page="view:0")
        except Invalid:
            continue
        raise AssertionError
    spans = [(x, y) for x in range(1, 7) for y in range(x, 7)]
    count = 0
    for items in product(spans, repeat=3):
        used = {k for a, b in items for k in range(a, b + 1)}
        result = coverage(items, 6)
        missing = {k for a, b in result["unread"] for k in range(a, b + 1)}
        assert missing == set(range(1, 7)) - used
        assert result["unique"] == len(used) and result["remaining"] == 6 - len(used)
        assert result["continuous"] == min(missing, default=7) - 1
        assert abs(result["percent"] - 100 * len(used) / 6) < 0.01
        count += 1
    print(
        count,
        "ordered triples verified. Two EPUB sections and two expected rejections.",
    )


if __name__ == "__main__":
    evaluate()
