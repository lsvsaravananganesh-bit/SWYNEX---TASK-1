# 01 – Logic Specification

## 1. Objective
Specify the behaviour represented by the supplied synthetic practice dataset. Identify the inputs and output, derive the Boolean function, and document the complete input/output relationship.

## 2. Interface

| Signal | Direction | Type | Description |
|---|---|---|---|
| reset | Input | 1-bit binary | Reset control; treated as active-high for this dataset-derived model |
| enable | Input | 1-bit binary | Enables evaluation of the data inputs |
| input_a | Input | 1-bit binary | First data input |
| input_b | Input | 1-bit binary | Second data input |
| expected_output | Dataset field | 1-bit binary | Reference output supplied in the practice dataset |
| y | Derived output | 1-bit binary | Output calculated by the Boolean model |

The `case_id` field is a synthetic identifier and must be preserved as text.

## 3. Derived Boolean Function

Inspection of all 16 supplied records shows that the reference output is 1 only for:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

The derived expression is:

\[
y = \overline{reset} \cdot enable \cdot input\_a \cdot input\_b
\]

For all other binary input combinations, y = 0.

This expression is inferred from the supplied practice records. It is not presented as an independently provided design specification.

## 4. Truth Table

| reset | enable | input_a | input_b | y |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

## 5. Behavioural Rules

1. If reset = 1, y = 0 for every combination of the other inputs.
2. If reset = 0 and enable = 0, y = 0.
3. If reset = 0 and enable = 1, y = input_a AND input_b.
4. y = 1 only when reset = 0, enable = 1, input_a = 1 and input_b = 1.

## 6. Scope
This is a combinational Boolean specification derived from a dataset with no clock field. It does not define a clocked state machine, flip-flop behaviour, reset recovery/removal timing, or physical hardware implementation.
