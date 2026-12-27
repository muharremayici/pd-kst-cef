"""SEDM companion. Read and classify fictional receipt records.
Run with Python 3.9 or later. No network, external service or installation.
"""
import json
from pathlib import Path

def evaluate(record):
    # The electronic route only. Keep the historical rationale separate.
    t = record["request"]
    about = {f for f, event in record["about"] if event == t["event"]}
    grounds = {f for f, rev, duty in record["grounds"]
               if (rev, duty) == (t["revision"], t["duty"])}
    reason = "yes" if about & grounds else (
        "no" if record["history_complete"] else "open")
    # Build success says nothing about which version the job actually used.
    if not record["run_known"]:
        return reason, "open", "open", "open"
    active = record["running"]
    selected = (active["build"], active["enabled"]) == (t["build"], True)
    applied = "no"
    if selected:
        applied = "open" if not record["work_complete"] else "no"
        for item in record["receipts"]:
            if (item["system"], item["revision"], item["duty"], item["job"]) != (
                    t["system"], t["revision"], t["duty"], t["job"]):
                continue
            if (item["fixture"], item["reference"]) != (t["fixture"], t["reference"]):
                continue
            if not (t["start"] <= item["checked"] <= item["used"] < t["classified"]):
                continue
            return reason, "yes", "yes", "yes" if item["permitted"] else "no"
    return reason, "yes" if selected else "no", applied, applied

def main():
    demo = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    seen = set()
    for case in demo["tests"]:
        case_id = case["case"]
        if case_id in seen:
            raise ValueError(case_id)
        seen.add(case_id)
        record = {**demo["base"], **case["replace"]}
        record["receipts"] = [{**demo["receipt"], **patch} for patch in record["receipts"]]
        if len(record["receipts"]) > 1:
            raise ValueError("This teaching format admits at most one candidate receipt.")
        if record["built"] != record["request"]["build"] or record["built"] != "B7":
            raise ValueError("This exercise holds the successful B7 build fixed.")
        result = list(evaluate(record))
        if result != case["expected"]:
            raise ValueError((case_id, case["expected"], result))
        print(case_id, *result, sep=" | ")
    if len(seen) != 16:
        raise ValueError("Expected 16 named cases")
    print("All 16 examples agree with the recorded expectations.")

if __name__ == "__main__":
    main()
