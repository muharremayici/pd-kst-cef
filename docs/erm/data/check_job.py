"""ERM §14. Inspect stated finite alternatives for one path. Python 3.9+, stdlib.
Only an explicit completeness declaration licenses a negative inference here.
No field data, causal estimate, general permission engine or reliability claim.
"""
from pathlib import Path
import json

def verdict(exists, complete):
    return "yes" if exists else ("no" if complete else "open")

def inspect(target, record):
    event, rev, duty, job, deadline = (target[k] for k in
        ("event", "revision", "duty", "job", "classification_minute"))
    about = {f for f, e in record["about"] if e == event}
    grounds = {f for f, v, d in record["grounds"] if (v, d) == (rev, duty)}
    reason = verdict(about & grounds, record["history_complete"])
    uses = [r for r in record["work"]
            if (r["revision"], r["duty"], r["job"]) == (rev, duty, job)
            and r["fixture"] and r["reference"]
            and r["verified_at"] <= r["used_at"] < deadline]
    delivered = verdict(uses, record["job_complete"])
    permitted = verdict(any(r["authorized"] for r in uses), record["job_complete"])
    def path(*parts):
        if "no" in parts:
            return "no"
        return "open" if "open" in parts else "yes"
    return [reason, delivered, permitted, path(reason, delivered, permitted)]

def main():
    data = json.loads(Path(__file__).with_name("job.json").read_text(encoding="utf-8"))
    seen = set()
    for case in data["cases"]:
        key = case["case"]
        if key in seen:
            raise ValueError("Duplicate case " + key)
        seen.add(key)
        record = {**data["base"], **case["replace"]}
        record["work"] = [data["work"][w] for w in record["work"]]
        actual = inspect(data["target"], record)
        if actual != case["expected"]:
            raise ValueError((key, actual, case["expected"]))
        print(f"{key:28} " + " / ".join(actual))
    if len(seen) != 12:
        raise ValueError("Expected 12 teaching cases")
    print("All 12 named teaching cases match their expected judgments.")

if __name__ == "__main__":
    main()
