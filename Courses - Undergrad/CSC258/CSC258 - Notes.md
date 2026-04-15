---
course: "CSC258"
title: "CSC258 - Notes"
tags: [undergrad, notes]
---



Something something electricty

MOSFETs Metal Oxide Semiconductor Field Effect Transistor
layer of semiconductor with 2 layers on top

NPN, connected to positive side is reverse biased
Does not conduct due to depletion layer creation
The metal plate on top is on a oxide layer (non conducting)

Connect positive side to metal and the negative charges are all pulled over to the top
Creates a bridge of electrons that connect the n material and now it conducts

nMOS and pMOS are the different types of transistors
nMOS is NPN, conducts when the applied voltage is 5V
pMOS is PNP, conducts when the applied voltage is 0V

NOT Gate
A=0 -> Y=1
A=1 -> Y=0

Connect A to 0 volt with nMOS, then go to Y
Connect A to 5 volt with pMOS, then go to Y

Vcc means Common Collector Voltage, which is the high voltage

Output must always be connected to a voltage, otherwise it gives you another value, Z, a non value

Connect the power 4head


wowow swuch gwooooood nowotes uwu

nMOS is drawn without an o
pMOS is drawn with an o, meaning not




----- Jan 14 -----
Circuit Formation
Representing Gates is retarded

----- Jan 16 -----
Minterm is an AND of ALL the inputs
Maxterm is an OR of ALL the inputs

Minterm is off for all the inputs you dont specify, and only for the one you specify

m_9 => binary of 9 is 1001 => A * B'* C'* D
M_2 => binary of 2 is 0010 => A * B * C'* D

Maxterm is the opposite of minterm

Use m_x + m_y to get a sum of minterms
Use M_x * M_y to get a product of maxterms

Karnaugh Maps (K-maps)
2D grid of minterms such that adjacent minterm locations differ by a single literal
Group together the pairs of ones adjacent to each other
Also the map wraps around, thats important too

boxes can overlap on each other

Verilog is dumb
module xor_gate(Y,A,B);
input A, B;
output Y;
assign Y = ~A&B | A&~B;
endmodule

Componentized and stuff

assign LEDR[9:0] = SW[9:0]
For assign LEDR[9] = SW[9]
and keeps copy and pasting during compile time

7 segment HEX needs 0 for it to turn on
7 circuits per display

----- Jan 21 -----
NAND = A


----- Jan 25 -----
Case Statements in verilog procide outut behaviour for possible input values
Like a giant multiplexer
Usually under an always block

ALU - Arithmetic Logic Unit
uses a mux to choose a single output
Select bits choose which operation to do

Verilog operators
Bitwise operations
Reduction operations, takes a multibit input into a single bit output (Or's all them together or And's or whatever)

More Complex Force Commands
force {a} 0 0, 1 20 -repeat 40


----- Jan 30 -----
Set Reset Latch
It remebers what signal is held when both are turned off
Unstable behavior when turning both from 00 to 11
Its considered a forbidden state, cause one will randomly come later


----- Feb 1 -----
RS Flip Flop
Latch can change whenever clock is high
Flip flop only chages when the clock changes
Flip flop is 2 latches
Output updates when clock turns from 0 to 1
AKA positive edge triggered flip flops

T Flip Flop
Flips whenever clock is high

JK Flip Flop
is an RS Flip Flop
and if J and K are 1, toggle the output value

Shift Register
This is what reg in verilog is

A << N is A*2^N
A >> N is A/2*N

A >>> N is arithemetic shift does signed division properly, fills in empty spots with whatever was there


input clk;
input d;
input reset_n;
output q;
reg q;

always @(posedge clk) begin
q<=d;
end


blocking and nonblocking
Blocking assignment statement is =, which makes things always go in order
Non Blocking assignment statement is <=, assignment order doesnt matter


----- Feb 4 -----
Sequential Circuit Design
How to use flip flops in circuit design
Input should not be changing at the same time as the active edge
Data should change slightly before the active edge
Want margins of error everywhere
Called "Setup Time" and "Hold Time"
- input should be stable for some time before active edge
- input should be stable for a bit after active edge
These longest delays between input and effect is used to calculate clock speed

Load Registers
Maintain values in register until enable signal is high























