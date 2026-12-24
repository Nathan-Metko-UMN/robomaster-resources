# High-Quality C++/C Programming Guide (2001 style and memory guide, shared 2018)

<!-- source: https://bbs.robomaster.com/article/4245 -->
<!-- section: learning/embedded-courses -->
<!-- about: General C and C++ coding guide from 2001 covering style, memory errors and class design, with a code review checklist and a graded self-test. -->

A 101-page C and C++ coding guide written in July 2001 as an in-house standard and training text at Shanghai Bell, later shared on the RoboMaster forum in 2018. It is general programming advice with no robot content, and it predates modern C++.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/12/172020hlh77uhoh8yl7hok.attach/%E9%AB%98%E8%B4%A8%E9%87%8F-C%20%20C-%E7%BC%96%E7%A8%8B%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/4245) · 101 pages

## Key points

- Structure: chapters 1-6 cover style (files, layout, naming, expressions, constants, functions); chapters 7-11 cover harder topics (memory, overloading, class basics, inheritance, const and efficiency).
- The author suggests taking the 90-minute test in Appendix B first, then grading it with Appendix C. He reports that only about 10% of the nearly 100 programmers he interviewed or tested met his quality bar.
- Zero comparisons: test booleans directly, compare integers with == 0, compare pointers with NULL, and never use == on floats. Check that a float lies within a small tolerance instead (the answer key uses 0.00001).
- Memory rules: check the result of malloc or new at once, initialize arrays and heap memory, pair every allocation with one release, and set pointers to NULL after freeing. A NULL check does not catch a dangling pointer.
- Common trap: a function that takes a plain pointer cannot hand newly allocated memory back to the caller. Pass a pointer to a pointer or return the pointer, and never return the address of a local array.
- Asserts are for situations that should never happen, such as a NULL argument at function entry. Expected errors need real handling, because asserts only work in debug builds.
- Classes that own a pointer need their own copy constructor and assignment operator. The default ones copy only the address, which causes a leak, shared data and a double free. A String class is worked through in full.
- Class design: inherit only when B is truly a kind of A and all of A's features make sense for B. If A is a part of B, use composition. Give base classes virtual destructors.
- Efficiency: find the bottleneck first, and improve data structures and algorithms before tuning code. The guide also advises setting the compiler to its strictest warning level.
- Read with care: it uses old headers such as iostream.h, and says new returns NULL on failure, while standard C++ throws an exception. The layout and naming rules are one house style, partly aimed at Windows programs.

## Where to look

| Pages | Topic |
|---|---|
| 11-14 | File and header structure |
| 15-21 | Code layout, spacing and comments |
| 22-25 | Naming rules |
| 26-32 | Expressions, if, loops, switch, goto |
| 33-35 | Constants: const versus #define |
| 36-43 | Function design, asserts, references versus pointers |
| 44-56 | Memory management and dangling pointers |
| 57-68 | Overloading, hiding, default arguments, inline |
| 69-77 | Constructors, destructors and assignment |
| 78-81 | Inheritance and composition |
| 82-86 | Use of const, efficiency, general tips |
| 88-92 | Appendix A: code review checklist |
| 93-96 | Appendix B: 90-minute C++/C test |
| 97-101 | Appendix C: answers and scoring |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
