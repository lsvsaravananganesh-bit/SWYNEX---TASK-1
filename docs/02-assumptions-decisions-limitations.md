# 02 – Assumptions, Decisions and Limitations

## 1. Dataset-derived assumptions

- The four logic inputs are `reset`, `enable`, `input_a` and `input_b`.
- Each input is expected to be a binary value: 0 or 1.
- The reset input is interpreted as active-high for the purpose of reproducing the supplied rows: reset = 1 forces the output to 0.
- The supplied 16 records are treated as the reference practice dataset.
- The case identifier is text and is not converted to a number.

## 2. Clock assumption

The supplied data dictionary and practice dataset do not define a clock signal, clock period, or active clock edge. Therefore, this task's Boolean model is treated as combinational. No synchronous or asynchronous timing behaviour is inferred.

## 3. Reset assumption

The dataset shows output = 0 whenever reset = 1. This supports an active-high reset interpretation for the truth-table model. The dataset does not specify whether a physical reset would be synchronous or asynchronous, nor does it specify reset timing.

## 4. Input validation decisions

- Missing or blank input fields are rejected before evaluating the Boolean function.
- Values other than the strings `0` and `1` are rejected.
- The validator reports invalid records; it does not silently coerce values.
- Synthetic negative tests are kept separate from the supplied practice records.

## 5. Limitations

- The data is identified as fictional practice data.
- The Boolean expression is inferred from the supplied examples; there is no separate complete prose specification in the dataset.
- There is no clock signal or sequential state in the provided input data.
- Python functional validation is not RTL simulation.
- No Verilog synthesis, FPGA implementation, timing analysis, power analysis, or hardware measurement is claimed.
- Synthetic invalid-input checks validate the Python data-validation flow, not electrical behaviour of a hardware input pin.

## 6. Decision record

| Topic | Decision | Basis |
|---|---|---|
| Reset polarity | Active-high in this model | All rows with reset = 1 have output 0 |
| Logic style | Combinational | No clock or state field is supplied |
| Input domain | 0 or 1 only | Binary signal interpretation |
| Missing values | Reject | Cannot evaluate a complete input vector |
| Invalid values | Reject | Outside binary input domain |
