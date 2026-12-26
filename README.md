# SWYNEX VLSI Internship — Task 1: Specify Logic

## Objective
Specify the logic represented by the supplied fictional practice dataset. The assignment is to produce the truth table, document clock/reset assumptions, provide at least three validation cases with expected and observed results plus evidence, and explain the original-to-output workflow.

## Derived logic
The inputs are `reset`, `enable`, `input_a` and `input_b`. Inspection of all 16 supplied practice records gives:

`y = NOT(reset) AND enable AND input_a AND input_b`

The output is 1 only when reset=0, enable=1, input_a=1 and input_b=1. This is inferred from the supplied practice records, not from a separate design specification.

## Repository contents
- `input/original/`: supplied data dictionary, practice data and validation template. These source files are retained separately from generated results.
- `input/synthetic/`: clearly labelled synthetic negative-test inputs used to demonstrate missing and non-binary input rejection.
- `docs/`: logic specification, clock/reset assumptions, decisions, limitations and validation report.
- `src/validate_logic.py`: Python standard-library validator.
- `output/truth-table.csv`: all 16 binary combinations with calculated output column `y`.
- `output/practice-data-results.csv`: comparison of calculated results against the supplied expected outputs.
- `output/validation-template-completed.csv`: completed three-case validation template.
- `output/synthetic-results.csv`, `output/validation-results.csv`, `output/validation-log.txt`: supporting validation results and summary.

This is a logic-specification and data-validation submission. Verilog RTL, a Verilog testbench, Vivado simulation, FPGA implementation and hardware testing are outside the stated Task 1 deliverables and are not claimed here.

## Original-to-output workflow
1. Keep the supplied CSV files in `input/original/` unchanged.
2. Record the field meanings and dataset assumptions in `docs/`.
3. Use the separate, clearly labelled synthetic file for negative input-validation examples; do not mix it into the supplied practice dataset.
4. Run the validator to derive the truth table and compare the calculated output with each supplied `expected_output`.
5. Record the normal, missing-input and invalid-value cases in the completed validation template.
6. Review the generated CSVs and validation log before submission.

## Reproduce the results
Requires Python 3; no third-party packages are needed. From the repository root run:

```bash
python src/validate_logic.py
```

The validator checks required CSV columns, non-empty records, unique IDs, binary signal and expected-output values, and the complete set of 16 unique practice input combinations. It reports invalid source data and does not regenerate output evidence when input checks fail.

## Clock and reset assumptions
The supplied dataset has no clock field, clock edge or timing information. The model is therefore combinational. Reset is treated as active-high because every supplied row with reset=1 has output 0. The dataset does not establish synchronous versus asynchronous reset behaviour.

## Validation evidence
The committed output files record 16/16 supplied practice records, 3/3 synthetic invalid-input checks and 3/3 checklist cases passing. The three required checklist cases are:
- Normal input (practice case T08): expected ACCEPT and y=1.
- Missing input_b: expected REJECT.
- Constraint violation (input_a=2): expected REJECT.

Evidence and observed results are recorded in `output/validation-template-completed.csv`, with supporting detail in the other output CSVs and `output/validation-log.txt`. Do not treat expected results as observed until the validator has been run and the generated outputs reviewed.

## Limitations
The data is fictional practice data. The Boolean function is inferred from the examples. No clocked state machine, physical timing, power, RTL simulation, synthesis, FPGA or hardware behaviour is claimed.
