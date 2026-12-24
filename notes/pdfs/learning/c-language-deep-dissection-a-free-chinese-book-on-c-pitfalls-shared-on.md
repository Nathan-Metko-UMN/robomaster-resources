# C Language Deep Dissection: a free Chinese book on C pitfalls (shared on the RoboMaster forum)

<!-- source: https://bbs.robomaster.com/article/1560 -->
<!-- section: learning/embedded-courses -->
<!-- about: Chinese book draft on C pitfalls for embedded programmers: keywords, pointers, struct alignment, macros, memory faults and coding style rules. -->

A 131-page book draft on tricky parts of C, written by an embedded software engineer who also teaches C, and shared on the forum in 2015 as STM32 study material. It is not about robots. Examples assume 32-bit systems and Visual C++ 6.0, so some results differ on modern compilers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/05/165232k10gckasrskws6r4.attach/C%E8%AF%AD%E8%A8%80%E6%B7%B1%E5%BA%A6%E5%89%96%E6%9E%90.pdf) · [Forum post](https://bbs.robomaster.com/article/1560) · 131 pages

## Key points

- Covers all 32 C keywords one by one, then symbols, the preprocessor, pointers and arrays, memory management, functions and file layout. It is aimed at people who know basic C and want to pass interviews or stop making subtle errors.
- Most useful for STM32 work: volatile tells the compiler not to optimize accesses to a variable that hardware, the operating system or another thread can change, so each read goes back to memory.
- static has two jobs: it keeps a local variable alive between calls, and it limits a global variable or function to its own file. The second avoids name clashes when several people write firmware.
- const makes a read-only variable, not a true constant. To read pointer declarations, ignore the type name and see what const sits next to: the pointer itself or the data it points to.
- Struct packing: each member aligns to the smaller of its own size and the #pragma pack value, and total size is padded to a multiple of the largest alignment used. This matters when a struct maps onto a communication frame.
- Includes a short union test for byte order: store 1 in an int and read the first byte. A result of 1 means little-endian, 0 means big-endian.
- Arrays and pointers are different things. Defining an array in one file and declaring it extern as a pointer in another breaks access, and an array passed to a function arrives only as a pointer, so sizeof gives 4 on a 32-bit system.
- Memory chapter lists common faults: uninitialized pointers, allocations that are too small, missing initialization, leaks and use after free. Advice: match every malloc with one free, then set the pointer to NULL.
- Macro advice: put parentheses around every argument and around the whole expression. An unprotected square macro given 10+1 expands to 10+1*10+1, which is wrong.
- Gives numbered style rules a team could adapt: always initialize variables, end each case with break and keep a default, nest loops at most 3 deep, keep loop bodies under about 20 lines, and check parameters with assert.
- Read with care: it bases some claims on one old compiler, and its account of signed numbers as a sign bit plus magnitude is loose, though the next page explains two's complement. An English C reference is a safer authority.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Table of contents |
| 10-19 | Keyword table, definition vs declaration, static, naming rules |
| 19-31 | sizeof, signed types, if, switch and loop rules |
| 32-39 | void, const, volatile, extern |
| 39-49 | struct, union, byte order test, enum, typedef |
| 50-61 | Comments, bit operations, ++ and --, operator precedence |
| 62-74 | Preprocessor: macros, conditional compilation, #pragma |
| 70-73 | Memory alignment and #pragma pack |
| 75-94 | Pointers and arrays, including 2D arrays |
| 95-101 | Passing arrays and pointers to functions |
| 101-107 | Function pointers and arrays of them |
| 108-116 | Memory management: stack, heap, common faults, leaks |
| 117-124 | Function style and design rules |
| 124-127 | Recursion |
| 128-131 | Header and source file templates |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
