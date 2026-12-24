# 03 – Validation Report

## 1. Purpose
This report defines the checks used to validate the dataset-derived Boolean model and input-validation rules.

## 2. Supplied practice dataset
All 16 records in `input/original/practice-data.csv` are evaluated using:

`y = (reset == 0) AND (enable == 1) AND (input_a == 1) AND (input_b == 1)`

The calculated output is compared with the supplied `expected_output`.

## 3. Synthetic input-validation cases
The separate synthetic dataset contains:
- S01: missing input_b
- S02: input_a = 2 (non-binary)
- S03: reset = 3 (non-binary)

Each is expected to be rejected before Boolean evaluation.

## 4. Acceptance criteria

| Test group | Acceptance criterion |
|---|---|
| Practice data | Every calculated output equals supplied expected_output |
| Missing input | Reject before Boolean evaluation |
| Non-binary input | Reject before Boolean evaluation |

## 5. Reference results

The checked-in CSVs contain deterministic reference results from evaluating the stated expression against the supplied 16 rows and applying the documented input-domain checks to the three synthetic cases. Run `python src/validate_logic.py` to independently regenerate the output files and validation log.

## 6. Evidence files
- `output/truth-table.csv`
- `output/practice-data-results.csv`
- `output/synthetic-results.csv`
- `output/validation-results.csv`
- `output/validation-log.txt`

## 7. Scope limitation
These are Python functional and input-data validation checks. They are not Verilog simulation results, RTL synthesis results, FPGA measurements, or physical hardware tests.
