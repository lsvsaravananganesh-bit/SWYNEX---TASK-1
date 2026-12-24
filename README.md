# SWYNEX VLSI Internship – Task 1: Specify Logic

This repository contains the logic specification and Python-based functional/data validation for the supplied synthetic practice dataset.

## Derived logic

The four binary inputs are `reset`, `enable`, `input_a` and `input_b`. The dataset-derived Boolean model is:

\[
y = \overline{reset} \cdot enable \cdot input\_a \cdot input\_b
\]

The output is 1 only when reset = 0, enable = 1, input_a = 1 and input_b = 1.

## Repository structure

```text
SWYNEX---TASK-1/
├── input/
│   ├── original/
│   │   ├── data-dictionary.csv
│   │   ├── practice-data.csv
│   │   └── validation-template.csv
│   └── synthetic/
│       └── synthetic-invalid-cases.csv
├── docs/
│   ├── 01-logic-specification.md
│   ├── 02-assumptions-decisions-limitations.md
│   └── 03-validation-report.md
├── output/
│   ├── truth-table.csv
│   ├── practice-data-results.csv
│   ├── synthetic-results.csv
│   ├── validation-results.csv
│   └── validation-log.txt
└── src/
    └── validate_logic.py
```

## Run the validator

Use Python 3 from the repository root:

```bash
python src/validate_logic.py
```

The script uses only the Python standard library. It generates the truth table and validation outputs under `output/`.

## Validation scope

- All 16 supplied practice records are checked against the derived Boolean expression.
- Synthetic negative cases check missing and non-binary input handling.
- Supplied practice data and synthetic negative tests are kept separate.

## Assumptions and limitations

The reset is treated as active-high for this dataset-derived model. No clock signal is present in the supplied dataset, so the logic is treated as combinational. This Python validator is not Verilog RTL simulation, FPGA synthesis, or hardware testing. See the documents in `docs/` for details.

## Source data

The files in `input/original/` are preserved copies of the supplied CSV source files. The additional negative test cases in `input/synthetic/` are authored for validation and are not part of the original dataset.
