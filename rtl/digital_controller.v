// SWYNEX VLSI Internship - Task 1
// Dataset-derived combinational digital controller.
// Boolean function: y = ~reset & enable & input_a & input_b

module digital_controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire y
);

    assign y = (~reset) & enable & input_a & input_b;

endmodule
