"""Compare local retrieval paths without a database, user content or network."""

from pathlib import Path
from statistics import median
from time import perf_counter

from backend.retrieval import embed
from backend.tutor import Query, build, retrieve

NEGATIVES = (
    "Who invented the telescope?",
    "What happens later?",
    "Why?",
    "What is the launch date of Apollo?",
)


def main():
    embed(["warm up"])
    timings = ([], [])
    correct = [0, 0]
    refused = [0, 0]
    changed = 0
    corpus = Path(__file__).with_name("final_corpus.txt").read_text(encoding="utf8")
    for d, section in enumerate(corpus.strip().split("\n\n")):
        header, *lines = section.splitlines()
        docs = [r.split("|") for r in lines]
        items = build(
            [
                (
                    {"unit": i + 1, "block": 0, "stamp": "0" * 64, "location": header},
                    r[0],
                )
                for i, r in enumerate(docs)
            ]
        )
        for i, question in enumerate([r[1] for r in docs] + list(NEGATIVES)):
            results = []
            for j, scope in enumerate((None, ("example", d))):
                query = Query(edition="0" * 64, question=question)
                start = perf_counter()
                hits = retrieve(query, items, scope)
                if i < len(docs):
                    timings[j].append((perf_counter() - start) * 1000)
                unit = hits[0]["unit"] if hits else None
                results.append(unit)
                if i < len(docs):
                    correct[j] += int(unit == i + 1)
                else:
                    refused[j] += int(not hits)
            changed += results[0] != results[1]
    print("Median ms (uncached, cached)", [round(median(t), 2) for t in timings])
    print("Correct", correct, "Abstentions", refused, "Changed top results", changed)
    assert changed == 0 and correct[1] >= 45 and refused[1] == 20


if __name__ == "__main__":
    main()
