# C Language Basics: 223-page beginner course notes shared by the SYUCT embedded control group

<!-- source: https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document -->
<!-- section: learning/embedded-courses -->
<!-- about: Beginner C course notes from the SYUCT embedded group's learning repository, covering syntax, pointers, structs, memory, linked lists and files, with no robot-specific content. -->

General C programming course notes for complete beginners, kept in the learning repository of the embedded control group at Shenyang University of Chemical Technology (SYUCT). The text appears to come from an outside programming course and has no RoboMaster or microcontroller content.

[Chinese PDF](https://raw.githubusercontent.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document/main/C%E8%AF%AD%E8%A8%80%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86.pdf) · [Repo](https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document) · 223 pages · Shenyang University of Chemical Technology (SYUCT), Gongxin Zhumeng team

## Key points

- Scope runs from what a program is to pointers, structs, heap memory, linked lists and file I/O. Examples are desktop console programs, so registers, interrupts, HAL and motor control must be learned elsewhere.
- The toolchain is Qt Creator, installed with Qt 5.11.0 and 32-bit MinGW 5.3 on Windows. Setup advice: select every component, avoid Chinese characters in the install path, and add both MinGW bin folders to the system Path.
- A type-size table compares 16-, 32- and 64-bit compilers: int is 2/4/4 bytes, long 4/4/8, pointers 2/4/8. Handy when moving code from a PC to a 32-bit controller. Our caution: long is still 4 bytes on 64-bit Windows.
- Bitwise section covers the six operators with uses such as odd/even checks, permission flags and swapping values by XOR. It follows number-base conversion and two's complement, all needed later for CAN frames and registers.
- Struct alignment is worked through by example: the same int, char and double members take 16 or 24 bytes depending on their order. This matters when a struct is mapped onto a communication packet.
- Unions are introduced with a practical use: receiving packets whose format is not known in advance, then reading the data out according to the packet type.
- Coding habits it recommends: put the constant first in equality tests, do not compare floats with ==, keep ++ and -- on their own line, prefer loops over recursion, and wrap macro arguments and results in parentheses.
- Storage coverage explains static and extern for variables and functions, the four const pointer forms, stack overflow from large local arrays, and malloc, calloc, realloc and free.
- Algorithm practice includes counting, selection, bubble, insertion and Shell sort, binary search, and linked lists with insert, search, delete, sort and reverse. A maze game is the main 2D array exercise.
- Some statements are loose, so check against a standard reference: it says main may omit its int or return void, and that a Chinese character always takes 3 bytes. English readers lose little by using an English C course instead.

## Where to look

| Pages | Topic |
|---|---|
| 1-5 | Table of contents |
| 10-31 | Qt Creator install, environment variables, shortcuts |
| 32-49 | Program structure, comments, keywords, naming |
| 50-66 | Data types, variables, printf and scanf |
| 67-82 | Operators and type conversion |
| 82-103 | Branches, loops, jumps |
| 103-110 | Functions and recursion |
| 110-123 | Number bases, two's complement, bitwise operators, memory, type modifiers |
| 124-136 | Arrays, sorting, binary search |
| 137-150 | 2D arrays and strings |
| 150-162 | Pointers and function pointers |
| 162-171 | Structs, alignment, unions, enums |
| 172-180 | Variable scope, static, extern, build stages |
| 180-190 | Macros, conditional compilation, typedef, const |
| 190-204 | Stack, heap, linked lists |
| 204-222 | File I/O |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
