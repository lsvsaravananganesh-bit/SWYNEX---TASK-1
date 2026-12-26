# 03 — Validation Report

## Purpose
Validate the Boolean model inferred from the supplied practice data and check the documented binary-input constraints and dataset integrity.

## Supplied practice data
All 16 records in `input/original/practice-data.csv` are evaluated using:

`y = (reset == 0) AND (enable == 1) AND (input_a == 1) AND (input_b == 1)`.

Each calculated result is compared with the supplied `expected_output`.

## Dataset-integrity checks
The validator checks:
- Required CSV files and required columns are present.
- CSV headers do not contain duplicate column names.
- Data rows are present.
- Practice case IDs and synthetic test IDs are non-empty and unique.
- All practice inputs and expected outputs are binary (0 or 1).
- The practice dataset contains exactly 16 records and all 16 unique input combinations.
- Synthetic test expectations use only ACCEPT or REJECT.

Invalid source data is reported before output regeneration, preventing invalid inputs from silently producing new evidence.

## Synthetic negative tests
The separate synthetic file checks a missing input_b, a non-binary input_a=2 and a non-binary reset=3. Each must be rejected before logic evaluation.

## Checklist validation cases
`output/validation-template-completed.csv` records three explicit cases:
1. Normal vector T08: expected ACCEPT and y=1.
2. Missing input_b: expected REJECT.
3. Constraint violation input_a=2: expected REJECT.

Each row contains expected result, observed result, pass/fail and evidence. The original supplied `validation-template.csv` remains unchanged.

## Reproducible execution
From the repository root, run `python src/validate_logic.py` with Python 3. The script regenerates the truth table, all result CSVs and the validation log. It exits with status 1 if an input-integrity or validation check fails.

## Existing committed results
The committed output files record 16/16 practice rows, 3/3 synthetic invalid-input tests and 3/3 checklist cases passing. Rerun the updated validator after checkout to regenerate the outputs and verify the current result.

This is Python functional/data validation only; it is not Verilog RTL simulation, synthesis, FPGA implementation or hardware testing.

## Assumptions and limitations
The four inputs are binary. Reset is interpreted as active-high for this dataset-derived truth table. No clock or timing field is supplied, so no synchronous/asynchronous reset timing or sequential behaviour is inferred. The practice data is fictional.
