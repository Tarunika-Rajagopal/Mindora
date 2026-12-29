"""CPU-only multilingual transformer retrieval, rebuilt within authorized scope."""

import math
import re
from collections import Counter, OrderedDict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from threading import Lock
from time import monotonic

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

VERSION = "MiniLM-L12-multi/e8f8c211/avx2-384/mean/v1"
ROOT = Path(__file__).resolve().parents[1] / ".local" / "minilm"
HASHES = {
    "model_quint8_avx2.onnx": "98a01d88b7de996cdea58c32ca71208c09968d143798814b2ea09d3439dc334f",
    "tokenizer.json": "2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8",
}

INFERENCE = Lock()


@lru_cache(maxsize=1)
def model():
    for name, expected in HASHES.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Model integrity")
    t = Tokenizer.from_file(str(ROOT / "tokenizer.json"))
    t.no_truncation()
    t.enable_padding(pad_id=1, pad_token="<pad>")
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = 2
    return t, ort.InferenceSession(
        str(ROOT / "model_quint8_avx2.onnx"), opt, providers=["CPUExecutionProvider"]
    )


def embed(texts):
    with INFERENCE:
        t, session = model()
        result = []
        for i in range(0, len(texts), 8):
            enc = t.encode_batch(texts[i : i + 8])
            fields = {
                name: np.array([getattr(e, key)[:128] for e in enc], dtype=np.int64)
                for name, key in (
                    ("input_ids", "ids"),
                    ("attention_mask", "attention_mask"),
                    ("token_type_ids", "type_ids"),
                )
            }
            mask = fields["attention_mask"][:, :, None]
            hidden = session.run(None, fields)[0]
            mean = (hidden * mask).sum(axis=1) / mask.sum(axis=1)
            result.append(
                mean / np.maximum(np.linalg.norm(mean, axis=1, keepdims=True), 1e-8)
            )
        return np.vstack(result)


def pieces(text, width=96, overlap=12):
    # Token spans are in Python character coordinates. Never cross a block.
    ids = model()[0].encode(text, add_special_tokens=False).offsets
    for i in range(0, len(ids), width - overlap):
        end = min(i + width, len(ids))
        a, b = ids[i][0], ids[end - 1][1]
        if text[a:b].strip():
            yield a, b, text[a:b]
        if end == len(ids):
            break


def words(text):
    return [
        x
        for x in re.findall(r"[\w\u0b80-\u0bff]+", text.casefold())
        if x
        not in [
            "the",
            "for",
            "and",
            "a",
            "an",
            "from",
            "i",
            "you",
            "does",
            "in",
            "of",
            "this",
            "do",
            "on",
            "at",
            "with",
            "what",
            "where",
            "how",
            "is",
            "why",
            "to",
            "about",
            "are",
            "did",
            "it",
            "that",
        ]
    ]


def bm25(query, texts):
    bags = [Counter(words(t)) for t in texts]
    avg = sum(sum(c.values()) for c in bags) / len(bags) or 1
    scores = np.zeros(len(texts))
    for term in sorted(set(words(query))):
        df = sum(term in c for c in bags)
        weight = math.log(1 + (len(bags) - df + 0.5) / (df + 0.5))
        for i, c in enumerate(bags):
            scores[i] += (
                weight
                * c[term]
                * 2.2
                / (c[term] + 1.2 * (0.25 + 0.75 * sum(c.values()) / avg))
            )
    return scores


class PassageCache:
    """Process-local vectors only. Callers must reauthorize every passage first."""

    def __init__(self, capacity=512, ttl=300):
        self.capacity = capacity
        self.ttl = ttl
        self.rows = OrderedDict()
        self.lock = Lock()

    def vectors(self, scope, texts):
        keys = [(VERSION, scope, sha256(t.encode()).digest()) for t in texts]
        found = {}
        now = monotonic()
        with self.lock:
            for key in list(self.rows):
                if self.rows[key][0] <= now:
                    del self.rows[key]
            for key in keys:
                if key in self.rows:
                    found[key] = self.rows[key][1]
                    self.rows.move_to_end(key)
        missing = {k: t for k, t in zip(keys, texts, strict=True) if k not in found}
        if missing:
            vectors = embed(list(missing.values()))
            with self.lock:
                for key, vector in zip(missing, vectors, strict=True):
                    found[key] = vector.copy()
                    self.rows[key] = (now + self.ttl, found[key])
                while len(self.rows) > self.capacity:
                    self.rows.popitem(last=False)
        return np.vstack([found[key] for key in keys])


passages = PassageCache()


def rank(question, texts, scope=None):
    if scope is None or not texts:
        vectors = embed([question, *texts])
        dense = vectors[1:] @ vectors[0]
    else:
        dense = passages.vectors(scope, texts) @ embed([question])[0]
    lex = bm25(question, texts)
    combined = np.zeros(len(texts))
    for metric in (lex, dense):
        for i, k in enumerate(np.argsort(-metric, kind="stable")):
            if metric[k] > 0:
                combined[k] += 1 / (61 + i)
    return lex, dense, combined
