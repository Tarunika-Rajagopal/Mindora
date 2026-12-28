"""Run once on the frozen original teaching texts, independent from app fixtures."""

import hashlib
from collections import Counter
from pathlib import Path

from backend.insights.core import classify
from backend.learning import project
from backend.quiz import candidate
from backend.tutor import Query, build, retrieve

path = Path(__file__).with_name("final_corpus.txt")
print(hashlib.sha256(path.read_bytes()).hexdigest())
counts = Counter()
for d, section in enumerate(path.read_text(encoding="utf-8").strip().split("\n\n")):
    header, *lines = section.splitlines()
    title, genre = header.split("|")
    docs = [row.split("|") for row in lines]
    items = build(
        [
            ({"unit": i + 1, "block": 0, "stamp": "0" * 64, "location": title}, row[0])
            for i, row in enumerate(docs)
        ]
    )
    for item in items:
        item["ref"] = item["id"]
    hits = []
    for i, (line, question, target) in enumerate(docs):
        assert target.casefold() in line.casefold()
        answers = retrieve(Query(edition="0" * 64, question=question), items)
        if answers:
            h = answers[0]
            counts["returned"] += 1
            counts["provenance"] += int(h["text"] == docs[h["unit"] - 1][0])
            if h["unit"] == i + 1 and target.casefold() in h["text"].casefold():
                hits.append(i + 1)
                counts["correct"] += 1
            else:
                print("wrong", d, i + 1, h["unit"])
        c = candidate(items[i], "choice", "General", "standard")
        if c:
            counts["quiz"] += 1
            restored = c["prompt"].split(" · ", 1)[-1].replace("____", c["key"])
            counts["restore"] += int(
                restored.casefold() == line.casefold()
                and c["options"].count(c["key"]) == 1
                and len(set(c["options"])) == len(c["options"])
            )
    for q in [
        "Who invented the telescope?",
        "What happens later?",
        "Why?",
        "What is the launch date of Apollo?",
    ]:
        counts["abstain"] += int(
            not retrieve(Query(edition="0" * 64, question=q), items)
        )
    observed = classify(
        [
            {
                "id": "E1",
                "source": "category",
                "value": genre.lower(),
                "status": "reader supplied",
            }
        ],
        {},
    )["suggestion"]
    counts["genre"] += int(observed == genre)
    report = project(items, [], not d)
    print(
        d + 1,
        "correct",
        hits,
        "genre",
        observed,
        "terms",
        [x["term"] for x in report["concepts"] if x["term"].isascii()],
        "links",
        [(x["source"], x["verb"], x["target"]) for x in report["relations"]],
    )
print(counts)
