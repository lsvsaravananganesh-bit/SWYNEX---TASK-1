# SWYNEX VLSI Internship — Task 1: Specify Logic

## Objective
Derive and document the Boolean behaviour represented by the supplied fictional practice dataset, produce the complete truth table, and provide reproducible validation evidence.

## Derived logic
The inputs are reset, enable, input_a and input_b. The dataset-derived function is:

`y = NOT(reset) AND enable AND input_a AND input_b`

The output is 1 only for reset=0, enable=1, input_a=1 and input_b=1. This is inferred from the supplied 16 practice rows, not from a separate design specification.

## Repository contents
- `input/original/`: unchanged supplied CSV source files.
- `input/synthetic/`: clearly labelled negative-test examples created for input validation.
- `docs/`: logic specification, assumptions/decisions/limitations and validation report.
- `src/validate_logic.py`: Python standard-library validator.
- `output/truth-table.csv`: all 16 binary combinations, with calculated output column `y`.
- `output/practice-data-results.csv`: comparison against all supplied practice outputs.
- `output/validation-template-completed.csv`: completed three-case checklist evidence (normal, missing input, invalid value).
- `output/synthetic-results.csv`, `validation-results.csv`, `validation-log.txt`: detailed and consolidated results.

## Reproduce the results
Requires Python 3; no third-party packages are needed. From the repository root run:

```bash
python src/validate_logic.py
```

The validator checks required CSV columns, non-empty records, unique case/test IDs, binary input and expected-output values, and the complete set of 16 unique practice input combinations. It then regenerates the files under `output/`. It returns a non-zero exit code if validation fails. If source data is invalid, it reports the errors and does not regenerate output evidence.

## Clock and reset assumptions
The dataset has no clock field, clock edge or timing information. The model is therefore combinational. Reset is treated as active-high because every supplied row with reset=1 has output 0. The dataset does not establish synchronous versus asynchronous reset behaviour.

## Validation evidence
The committed output files show the previously recorded result of 16/16 practice records, 3/3 synthetic invalid-input tests, and 3/3 checklist cases passing. After updating the validator, rerun the command above to regenerate the outputs and confirm the current result. The validator's additional schema and dataset-integrity checks are distinct from the Boolean functional checks.

These are Python functional/data checks only, not Verilog simulation, synthesis, FPGA or hardware results.

## Limitations
The data is fictional practice data. The Boolean function is inferred from examples. No RTL, clocked state machine, physical timing, power or hardware behaviour is claimed. Original supplied CSV files are preserved separately from generated outputs.
