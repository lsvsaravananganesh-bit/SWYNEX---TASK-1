#!/usr/bin/env python3
"""Reproducible functional/data validator for SWYNEX Task 1."""
from __future__ import annotations
import csv
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRACTICE = ROOT / "input/original/practice-data.csv"
SYNTHETIC = ROOT / "input/synthetic/synthetic-invalid-cases.csv"
OUTPUT = ROOT / "output"
SIGNALS = ("reset", "enable", "input_a", "input_b")

def evaluate(v: dict[str, int]) -> int:
    """Dataset-derived model: y = NOT(reset) AND enable AND input_a AND input_b."""
    return int(v["reset"] == 0 and v["enable"] == 1 and v["input_a"] == 1 and v["input_b"] == 1)

def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_rows(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    truth = []
    for n, (r, e, a, b) in enumerate(product((0, 1), repeat=4), 1):
        truth.append({"case_id": f"T{n:02d}", "reset": r, "enable": e, "input_a": a,
                      "input_b": b, "expected_output": evaluate(dict(reset=r, enable=e, input_a=a, input_b=b))})
    write_rows(OUTPUT / "truth-table.csv",
        ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"], truth)

    practice_results = []
    for row in read_rows(PRACTICE):
        values = {s: int(row[s]) for s in SIGNALS}
        observed, expected = evaluate(values), int(row["expected_output"])
        practice_results.append({"case_id": row["case_id"], "expected_output": expected,
            "calculated_output": observed, "pass_fail": "PASS" if observed == expected else "FAIL"})
    write_rows(OUTPUT / "practice-data-results.csv",
        ["case_id", "expected_output", "calculated_output", "pass_fail"], practice_results)

    synthetic_results = []
    for row in read_rows(SYNTHETIC):
        errors = []
        for signal in SIGNALS:
            raw = (row.get(signal) or "").strip()
            if not raw:
                errors.append(f"{signal}: missing")
            elif raw not in ("0", "1"):
                errors.append(f"{signal}: non-binary value {raw}")
        observed = "REJECT" if errors else "ACCEPT"
        expected = row["expected_validation"]
        synthetic_results.append({"test_id": row["test_id"], "test_case": row["test_case"],
            "expected_validation": expected, "observed_validation": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": "; ".join(errors) if errors else "All inputs present and binary"})
    write_rows(OUTPUT / "synthetic-results.csv",
        ["test_id", "test_case", "expected_validation", "observed_validation", "pass_fail", "evidence"],
        synthetic_results)

    normal = next(x for x in practice_results if x["case_id"] == "T08")
    missing = next(x for x in synthetic_results if x["test_id"] == "S01")
    invalid = next(x for x in synthetic_results if x["test_id"] == "S02")
    checks = [
        {"test_id": "T01", "test_case": "Normal input (T08)", "expected": "ACCEPT; y=1",
         "observed": f"ACCEPT; y={normal['calculated_output']}",
         "pass_fail": "PASS" if normal["calculated_output"] == 1 else "FAIL",
         "evidence": "practice-data-results.csv, case T08"},
        {"test_id": "T02", "test_case": "Missing input_b", "expected": "REJECT missing input",
         "observed": missing["observed_validation"], "pass_fail": missing["pass_fail"],
         "evidence": missing["evidence"]},
        {"test_id": "T03", "test_case": "Constraint violation: input_a=2", "expected": "REJECT non-binary input",
         "observed": invalid["observed_validation"], "pass_fail": invalid["pass_fail"],
         "evidence": invalid["evidence"]},
    ]
    write_rows(OUTPUT / "validation-template-completed.csv",
        ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"], checks)

    combined = [
        {"test_id": x["case_id"], "test_type": "supplied_practice", "expected": x["expected_output"],
         "observed": x["calculated_output"], "pass_fail": x["pass_fail"],
         "evidence": "Boolean model compared with supplied expected_output"} for x in practice_results
    ] + [
        {"test_id": x["test_id"], "test_type": "synthetic_input_validation",
         "expected": x["expected_validation"], "observed": x["observed_validation"],
         "pass_fail": x["pass_fail"], "evidence": x["evidence"]} for x in synthetic_results
    ]
    write_rows(OUTPUT / "validation-results.csv",
        ["test_id", "test_type", "expected", "observed", "pass_fail", "evidence"], combined)

    pp = sum(x["pass_fail"] == "PASS" for x in practice_results)
    sp = sum(x["pass_fail"] == "PASS" for x in synthetic_results)
    cp = sum(x["pass_fail"] == "PASS" for x in checks)
    summary = (
        "SWYNEX Task 1 validation summary\n"
        "================================\n"
        f"Practice records: {len(practice_results)}\nPractice passed: {pp}\nPractice failed: {len(practice_results)-pp}\n"
        f"Synthetic invalid-input tests: {len(synthetic_results)}\nSynthetic tests passed: {sp}\nSynthetic tests failed: {len(synthetic_results)-sp}\n"
        f"Checklist validation cases: {len(checks)}\nChecklist cases passed: {cp}\nChecklist cases failed: {len(checks)-cp}\n"
        "Note: Python functional/data validation only; not RTL simulation or hardware testing.\n"
    )
    (OUTPUT / "validation-log.txt").write_text(summary, encoding="utf-8")
    print(summary, end="")
    return 0 if pp == len(practice_results) and sp == len(synthetic_results) and cp == len(checks) else 1

if __name__ == "__main__":
    raise SystemExit(main())
