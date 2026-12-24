#!/usr/bin/env python3
"""Validate the dataset-derived SWYNEX Task 1 Boolean model.

Run from the repository root:
    python src/validate_logic.py

Uses only the Python standard library.
"""
from __future__ import annotations

import csv
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "input" / "original" / "practice-data.csv"
SYNTHETIC = ROOT / "input" / "synthetic" / "synthetic-invalid-cases.csv"
OUTPUT = ROOT / "output"
SIGNALS = ("reset", "enable", "input_a", "input_b")


def evaluate(values: dict[str, int]) -> int:
    """Evaluate y = NOT(reset) AND enable AND input_a AND input_b."""
    return int(
        (values["reset"] == 0)
        and (values["enable"] == 1)
        and (values["input_a"] == 1)
        and (values["input_b"] == 1)
    )


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)

    # Generate all 16 binary combinations in the same order as the practice data.
    truth_rows = []
    for index, (reset, enable, input_a, input_b) in enumerate(product((0, 1), repeat=4), 1):
        truth_rows.append({
            "case_id": f"T{index:02d}",
            "reset": reset,
            "enable": enable,
            "input_a": input_a,
            "input_b": input_b,
            "expected_output": evaluate({
                "reset": reset, "enable": enable,
                "input_a": input_a, "input_b": input_b,
            }),
        })
    write_csv(
        OUTPUT / "truth-table.csv",
        ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"],
        truth_rows,
    )

    practice_rows = read_csv(ORIGINAL)
    practice_results = []
    mismatches = 0
    for row in practice_rows:
        values = {signal: int(row[signal]) for signal in SIGNALS}
        calculated = evaluate(values)
        expected = int(row["expected_output"])
        passed = calculated == expected
        mismatches += int(not passed)
        practice_results.append({
            "case_id": row["case_id"],
            "expected_output": expected,
            "calculated_output": calculated,
            "pass_fail": "PASS" if passed else "FAIL",
        })
    write_csv(
        OUTPUT / "practice-data-results.csv",
        ["case_id", "expected_output", "calculated_output", "pass_fail"],
        practice_results,
    )

    synthetic_rows = read_csv(SYNTHETIC)
    synthetic_results = []
    for row in synthetic_rows:
        errors = []
        for signal in SIGNALS:
            raw = (row.get(signal) or "").strip()
            if raw == "":
                errors.append(f"{signal}: missing")
            elif raw not in {"0", "1"}:
                errors.append(f"{signal}: non-binary value {raw}")
        passed = bool(errors) and row["expected_validation"] == "REJECT"
        synthetic_results.append({
            "test_id": row["test_id"],
            "test_case": row["test_case"],
            "expected_validation": row["expected_validation"],
            "observed_validation": "REJECT" if errors else "ACCEPT",
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": "; ".join(errors) if errors else "No input validation error detected",
        })
    write_csv(
        OUTPUT / "synthetic-results.csv",
        ["test_id", "test_case", "expected_validation", "observed_validation", "pass_fail", "evidence"],
        synthetic_results,
    )

    all_rows = [
        {
            "test_id": row["case_id"],
            "test_type": "supplied_practice",
            "expected": row["expected_output"],
            "observed": row["calculated_output"],
            "pass_fail": row["pass_fail"],
            "evidence": "Boolean model evaluated against supplied expected_output",
        }
        for row in practice_results
    ] + [
        {
            "test_id": row["test_id"],
            "test_type": "synthetic_input_validation",
            "expected": row["expected_validation"],
            "observed": row["observed_validation"],
            "pass_fail": row["pass_fail"],
            "evidence": row["evidence"],
        }
        for row in synthetic_results
    ]
    write_csv(
        OUTPUT / "validation-results.csv",
        ["test_id", "test_type", "expected", "observed", "pass_fail", "evidence"],
        all_rows,
    )

    passed_practice = sum(row["pass_fail"] == "PASS" for row in practice_results)
    failed_practice = len(practice_results) - passed_practice
    passed_synthetic = sum(row["pass_fail"] == "PASS" for row in synthetic_results)
    failed_synthetic = len(synthetic_results) - passed_synthetic
    summary = (
        "SWYNEX Task 1 validation summary\n"
        "================================\n"
        f"Practice records: {len(practice_results)}\n"
        f"Practice passed: {passed_practice}\n"
        f"Practice failed: {failed_practice}\n"
        f"Synthetic invalid-input tests: {len(synthetic_results)}\n"
        f"Synthetic tests passed: {passed_synthetic}\n"
        f"Synthetic tests failed: {failed_synthetic}\n"
        "Note: Python functional/data validation only; not RTL simulation.\n"
    )
    (OUTPUT / "validation-log.txt").write_text(summary, encoding="utf-8")
    print(summary, end="")
    return 1 if failed_practice or failed_synthetic else 0


if __name__ == "__main__":
    raise SystemExit(main())
