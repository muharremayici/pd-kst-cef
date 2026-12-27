"""Fictional product family. Run with Python 3.9+ using the standard library."""
from itertools import product
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
LOCAL = ("system", "revision", "duty", "job", "fixture", "reference")
SCOPE = ("product", "station")


def match(job, reply, fields):
    if reply is None:
        return "open"
    if not job["start"] <= reply["checked"] <= reply["used"] < job["classified"]:
        return "no"
    if any(reply.get(f) is not None and reply[f] != job[f] for f in fields):
        return "no"
    return "open" if any(reply.get(f) is None for f in fields) else "yes"


def classify(job, reply):
    use = match(job, reply, LOCAL + SCOPE)
    # A prohibition on this reply rules out permitted matching use
    # even when the origin is unknown. The match itself stays open.
    if use == "open" and reply is not None and reply.get("permitted") is False:
        return "open", "no"
    if use != "yes":
        return use, use  # No qualifying use, or insufficient evidence of one.
    return use, {True: "yes", False: "no", None: "open"}[reply["permitted"]]


def exercise(d):
    scopes = list(product(d["products"], d["stations"]))
    if len(scopes) != 4 or len(set(scopes)) != 4:
        raise ValueError("Four different local histories are required")
    # Independent work log supplies the intended relation via the run number.
    jobs = [dict(d["job"], product=p, station=s) for p, s in scopes]
    replies = [dict(d["reply"], product=p, station=s) for p, s in scopes]
    # The partition model assumes correct isolation and routing. Each local
    # table contains exactly the record issued by that station for that product.
    tables = {(r["product"], r["station"]): [index] for index, r in enumerate(replies)}
    for (j, job), (k, reply) in product(enumerate(jobs), enumerate(replies)):
        a, b, c = [match(job, reply, fields) == "yes" for fields in
                   (LOCAL, LOCAL + ("product",), LOCAL + SCOPE)]
        routed = k in tables[job["product"], job["station"]] and a
        yield [*scopes[j], *scopes[k], *map(int, (j == k, a, b, c, routed))]


def main():
    d = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    matrix = list(exercise(d))
    totals = [sum(row[col] for row in matrix) for col in range(4, 9)]
    if totals != [4, 16, 8, 4, 4] or any(row[4] != row[7] or row[4] != row[8] for row in matrix):
        raise ValueError(totals)
    with (HERE / "pairs.csv").open(encoding="utf-8", newline="") as stream:
        saved = list(csv.reader(stream))
    if saved[1:] != [[str(t) for t in row] for row in matrix]:
        raise ValueError("Pair table differs")
    print("16 pairs. Eligible / local / product / both / partition", *totals)
    job = dict(d["job"], product="Bench", station="A")
    base = dict(d["reply"], product="Bench", station="A")
    if len(set(t["case"] for t in d["tests"])) != len(d["tests"]) or len(d["tests"]) != 16:
        raise ValueError("Expected 16 distinct cases")
    for t in d["tests"]:
        r = None if t["reply"] is None else {**base, **t["reply"]}
        answer = list(classify(job, r))
        if answer != t["expected"]:
            raise ValueError((t["case"], answer, t["expected"]))
        print(t["case"], *answer, sep=" | ")
    print("16 single-reply examples matched.")


if __name__ == "__main__":
    main()
