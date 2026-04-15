---
course: "ECE568"
title: "ECE568 - Additional Notes"
tags: [undergrad, notes]
---

Stacks grow down, so main is at top
Stack pointers point to where a function's stack begins
Method's stack contains local variables, parameters, and register states of the previous function

Arbitrary code Execution
overwriting the return state for the functions allows us to run the buffer we write to main (has to be a small program)
Generally, program attacked has elevated priveleges, attacker migh want to gain a cmd chell so they can do new stuff
Code to get a shell is called shellcode:
- Unix/Linux: exec("/bin/sh");
- Windows: exec("cmd.exe");

Writing short UNIX C code that replaces itself with shell
Compile it statically so it does assume any dynamic libaries are available (adds all necessary code to binary)

Aleph One: Optimized shellcode

