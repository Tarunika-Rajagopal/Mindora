"""Explicit local setup, never run on user requests."""

from hashlib import sha256

import httpx

from backend.retrieval import HASHES, ROOT

if __name__ == "__main__":
    ROOT.mkdir(exist_ok=True, parents=True)
    for name, expected in HASHES.items():
        path = ROOT / name
        if path.exists() and sha256(path.read_bytes()).hexdigest() == expected:
            continue
        suffix = ("onnx/" if name.endswith("onnx") else "") + name
        url = (
            "https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/resolve/e8f8c211226b894fcb81acc59f3b34ba3efd5f42/"
            + suffix
        )
        with httpx.stream("GET", url, follow_redirects=True, timeout=180) as r:
            r.raise_for_status()
            raw = bytearray()
            for piece in r.iter_bytes():
                raw.extend(piece)
                if len(raw) > 120000000:
                    raise ValueError("Size")
            if sha256(raw).hexdigest() != expected:
                raise ValueError("Integrity")
            path.write_bytes(raw)
