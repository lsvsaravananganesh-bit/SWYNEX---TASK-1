// SWYNEX VLSI Internship - Task 1
// Self-checking testbench covering all 16 possible input combinations.

`timescale 1ns/1ps

module tb_digital_controller;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire y;

    reg expected_y;
    integer i;
    integer pass_count;
    integer fail_count;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .y(y)
    );

    initial begin
        $dumpfile("waveform.vcd");
        $dumpvars(0, tb_digital_controller);

        pass_count = 0;
        fail_count = 0;

        $display("SWYNEX Task 1 - Digital Controller Simulation");
        $display("reset enable input_a input_b | expected actual | result");
        $display("--------------------------------------------------------");

        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            expected_y = (~reset) & enable & input_a & input_b;
            #10;

            if (y === expected_y) begin
                pass_count = pass_count + 1;
                $display("  %b      %b      %b       %b   |    %b       %b    | PASS",
                         reset, enable, input_a, input_b, expected_y, y);
            end else begin
                fail_count = fail_count + 1;
                $display("  %b      %b      %b       %b   |    %b       %b    | FAIL",
                         reset, enable, input_a, input_b, expected_y, y);
            end
        end

        $display("--------------------------------------------------------");
        $display("Total test cases : 16");
        $display("Passed           : %0d", pass_count);
        $display("Failed           : %0d", fail_count);

        if (fail_count == 0)
            $display("FINAL RESULT     : ALL TESTS PASSED");
        else
            $display("FINAL RESULT     : TEST FAILURE");

        $finish;
    end

endmodule
