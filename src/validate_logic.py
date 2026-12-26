#!/usr/bin/env python3
"""Reproducible dataset and functional validator for SWYNEX Task 1.

The Boolean function is inferred from the supplied fictional practice data.
This script validates the data and model; it does not simulate or verify RTL.
"""
from __future__ import annotations

import csv
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRACTICE = ROOT / "input/original/practice-data.csv"
SYNTHETIC = ROOT / "input/synthetic/synthetic-invalid-cases.csv"
OUTPUT = ROOT / "output"

SIGNALS = ("reset", "enable", "input_a", "input_b")
PRACTICE_COLUMNS = ("case_id", *SIGNALS, "expected_output")
SYNTHETIC_COLUMNS = (
    "test_id", "test_case", *SIGNALS, "expected_validation"
)
EXPECTED_COMBINATIONS = set(product(("0", "1"), repeat=4))


class ValidationError(Exception):
    """Raised when an input CSV cannot be safely validated."""


def evaluate(values: dict[str, int]) -> int:
    """Return y = NOT(reset) AND enable AND input_a AND input_b."""
    return int(
        values["reset"] == 0
        and values["enable"] == 1
        and values["input_a"] == 1
        and values["input_b"] == 1
    )


def read_rows(path: Path, required_columns: tuple[str, ...]) -> list[dict[str, str]]:
    """Read a CSV and check that its file and required header are present."""
    if not path.is_file():
        raise ValidationError(f"Required file not found: {path.relative_to(ROOT)}")

    try:
        with path.open(newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)
            headers = reader.fieldnames
            if not headers:
                raise ValidationError(f"{path.name}: file is empty or has no header.")
            if len(headers) != len(set(headers)):
                raise ValidationError(f"{path.name}: duplicate column names found.")

            missing = [column for column in required_columns if column not in headers]
            if missing:
                raise ValidationError(
                    f"{path.name}: missing required column(s): {', '.join(missing)}"
                )

            rows = [row for row in reader if row and any(
                value not in (None, "") for value in row.values()
            )]
    except (OSError, UnicodeError, csv.Error) as exc:
        raise ValidationError(f"Could not read {path.name}: {exc}") from exc

    if not rows:
        raise ValidationError(f"{path.name}: header exists but no data rows were found.")
    return rows


def required_text(row: dict[str, str], column: str, label: str, errors: list[str]) -> str:
    """Return a trimmed non-empty field, recording a useful error otherwise."""
    value = (row.get(column) or "").strip()
    if not value:
        errors.append(f"{label}: {column} is blank.")
    return value


def check_unique_ids(
    rows: list[dict[str, str]], column: str, label: str, errors: list[str]
) -> None:
    seen: set[str] = set()
    for index, row in enumerate(rows, start=2):
        value = required_text(row, column, f"{label} row {index}", errors)
        if value and value in seen:
            errors.append(f"{label} row {index}: duplicate {column} '{value}'.")
        if value:
            seen.add(value)


def write_rows(
    path: Path, fields: list[str], rows: list[dict[str, object]]
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def validate_practice(
    rows: list[dict[str, str]], errors: list[str]
) -> list[dict[str, object]]:
    """Validate the supplied complete truth-table dataset and calculate results."""
    check_unique_ids(rows, "case_id", "Practice data", errors)

    seen_combinations: set[tuple[str, ...]] = set()
    results: list[dict[str, object]] = []

    for index, row in enumerate(rows, start=2):
        values: dict[str, int] = {}
        raw_values: list[str] = []
        row_valid = True

        for signal in SIGNALS:
            raw = (row.get(signal) or "").strip()
            raw_values.append(raw)
            if raw not in ("0", "1"):
                errors.append(
                    f"Practice data row {index}: {signal} must be 0 or 1; got {raw!r}."
                )
                row_valid = False
            else:
                values[signal] = int(raw)

        expected_raw = (row.get("expected_output") or "").strip()
        if expected_raw not in ("0", "1"):
            errors.append(
                f"Practice data row {index}: expected_output must be 0 or 1; "
                f"got {expected_raw!r}."
            )
            row_valid = False

        if all(raw_values):
            combination = tuple(raw_values)
            if combination in seen_combinations:
                errors.append(
                    f"Practice data row {index}: duplicate input combination "
                    f"{combination}."
                )
            seen_combinations.add(combination)

        if row_valid:
            calculated = evaluate(values)
            expected = int(expected_raw)
            results.append({
                "case_id": (row.get("case_id") or "").strip(),
                "expected_output": expected,
                "calculated_output": calculated,
                "pass_fail": "PASS" if calculated == expected else "FAIL",
            })

    if len(rows) != 16:
        errors.append(
            f"Practice data must contain exactly 16 records; found {len(rows)}."
        )

    missing_combinations = EXPECTED_COMBINATIONS - seen_combinations
    if missing_combinations:
        errors.append(
            f"Practice data is missing {len(missing_combinations)} input combination(s)."
        )

    return results


def validate_synthetic(
    rows: list[dict[str, str]], errors: list[str]
) -> list[dict[str, object]]:
    """Check whether intentionally malformed test vectors are accepted/rejected."""
    check_unique_ids(rows, "test_id", "Synthetic data", errors)
    results: list[dict[str, object]] = []

    for index, row in enumerate(rows, start=2):
        test_id = required_text(row, "test_id", f"Synthetic row {index}", errors)
        test_case = required_text(row, "test_case", f"Synthetic row {index}", errors)
        expected = (row.get("expected_validation") or "").strip().upper()

        if expected not in ("ACCEPT", "REJECT"):
            errors.append(
                f"Synthetic row {index}: expected_validation must be ACCEPT or REJECT."
            )

        input_errors: list[str] = []
        for signal in SIGNALS:
            raw = (row.get(signal) or "").strip()
            if not raw:
                input_errors.append(f"{signal}: missing")
            elif raw not in ("0", "1"):
                input_errors.append(f"{signal}: non-binary value {raw}")

        observed = "REJECT" if input_errors else "ACCEPT"
        results.append({
            "test_id": test_id,
            "test_case": test_case,
            "expected_validation": expected,
            "observed_validation": observed,
            "pass_fail": (
                "PASS" if expected in ("ACCEPT", "REJECT") and observed == expected
                else "FAIL"
            ),
            "evidence": "; ".join(input_errors) if input_errors
            else "All inputs are present and binary",
        })

    return results


def main() -> int:
    errors: list[str] = []

    try:
        practice_rows = read_rows(PRACTICE, PRACTICE_COLUMNS)
        synthetic_rows = read_rows(SYNTHETIC, SYNTHETIC_COLUMNS)
    except ValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    practice_results = validate_practice(practice_rows, errors)
    synthetic_results = validate_synthetic(synthetic_rows, errors)

    # Do not overwrite previously generated evidence when source data is invalid.
    if errors:
        print("Input validation failed; no output files were regenerated.")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    truth_table = []
    for number, (reset, enable, input_a, input_b) in enumerate(
        product((0, 1), repeat=4), start=1
    ):
        truth_table.append({
            "case_id": f"T{number:02d}",
            "reset": reset,
            "enable": enable,
            "input_a": input_a,
            "input_b": input_b,
            "y": evaluate({
                "reset": reset, "enable": enable,
                "input_a": input_a, "input_b": input_b,
            }),
        })

    write_rows(
        OUTPUT / "truth-table.csv",
        ["case_id", "reset", "enable", "input_a", "input_b", "y"],
        truth_table,
    )
    write_rows(
        OUTPUT / "practice-data-results.csv",
        ["case_id", "expected_output", "calculated_output", "pass_fail"],
        practice_results,
    )
    write_rows(
        OUTPUT / "synthetic-results.csv",
        ["test_id", "test_case", "expected_validation", "observed_validation",
         "pass_fail", "evidence"],
        synthetic_results,
    )

    practice_by_id = {str(row["case_id"]): row for row in practice_results}
    synthetic_by_id = {str(row["test_id"]): row for row in synthetic_results}

    required_synthetic_ids = ("S01", "S02")
    missing_ids = [test_id for test_id in required_synthetic_ids
                   if test_id not in synthetic_by_id]
    if "T08" not in practice_by_id or missing_ids:
        print(
            "ERROR: Cannot build the existing checklist: expected practice case "
            "T08 and synthetic cases S01/S02 are required.",
            file=sys.stderr,
        )
        return 1

    normal = practice_by_id["T08"]
    missing = synthetic_by_id["S01"]
    invalid = synthetic_by_id["S02"]

    checklist = [
        {
            "test_id": "T01",
            "test_case": "Normal input (T08)",
            "expected": "ACCEPT; y=1",
            "observed": f"ACCEPT; y={normal['calculated_output']}",
            "pass_fail": "PASS" if normal["calculated_output"] == 1 else "FAIL",
            "evidence": "practice-data-results.csv, case T08",
        },
        {
            "test_id": "T02",
            "test_case": "Missing input_b",
            "expected": "REJECT missing input",
            "observed": missing["observed_validation"],
            "pass_fail": missing["pass_fail"],
            "evidence": missing["evidence"],
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation: input_a=2",
            "expected": "REJECT non-binary input",
            "observed": invalid["observed_validation"],
            "pass_fail": invalid["pass_fail"],
            "evidence": invalid["evidence"],
        },
    ]
    write_rows(
        OUTPUT / "validation-template-completed.csv",
        ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"],
        checklist,
    )

    combined = [
        {
            "test_id": row["case_id"],
            "test_type": "supplied_practice",
            "expected": row["expected_output"],
            "observed": row["calculated_output"],
            "pass_fail": row["pass_fail"],
            "evidence": "Boolean model compared with supplied expected_output",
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
    write_rows(
        OUTPUT / "validation-results.csv",
        ["test_id", "test_type", "expected", "observed", "pass_fail", "evidence"],
        combined,
    )

    practice_passed = sum(row["pass_fail"] == "PASS" for row in practice_results)
    synthetic_passed = sum(row["pass_fail"] == "PASS" for row in synthetic_results)
    checklist_passed = sum(row["pass_fail"] == "PASS" for row in checklist)

    summary = (
        "SWYNEX Task 1 validation summary\n"
        "================================\n"
        f"Practice records: {len(practice_results)}\n"
        f"Practice passed: {practice_passed}\n"
        f"Practice failed: {len(practice_results) - practice_passed}\n"
        f"Synthetic input tests: {len(synthetic_results)}\n"
        f"Synthetic tests passed: {synthetic_passed}\n"
        f"Synthetic tests failed: {len(synthetic_results) - synthetic_passed}\n"
        f"Checklist cases: {len(checklist)}\n"
        f"Checklist cases passed: {checklist_passed}\n"
        f"Checklist cases failed: {len(checklist) - checklist_passed}\n"
        "Dataset checks: required columns, binary values, unique IDs, and all 16 "
        "input combinations\n"
        "Note: Python functional/data validation only; not RTL simulation or hardware testing.\n"
    )
    (OUTPUT / "validation-log.txt").write_text(summary, encoding="utf-8")
    print(summary, end="")

    all_passed = (
        practice_passed == len(practice_results)
        and synthetic_passed == len(synthetic_results)
        and checklist_passed == len(checklist)
    )
    return 0 if all_passed else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, csv.Error) as exc:
        print(f"ERROR: Could not write validation outputs: {exc}", file=sys.stderr)
        raise SystemExit(1)
