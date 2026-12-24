# STM32 C Language Notes: volatile, const, static, extern and Macros (2015 forum compilation)

<!-- source: https://bbs.robomaster.com/article/1596 -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner C notes for STM32 from 2015: volatile, const, static, extern, macro operators, about 20 utility macros and sizeof. -->

A 19-page set of C notes for STM32 beginners, dated December 2015 and shared on a forum by an unnamed author. It is mostly collected from other web posts. It covers general C, not a robot or a RoboMaster season, so no rule changes affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/10/133554jyyxd8qxhq82dwng.attach/STM32-C%E8%AF%AD%E8%A8%80%E7%9F%A5%E8%AF%86%E7%82%B9.pdf) · [Forum post](https://bbs.robomaster.com/article/1596) · 19 pages

## Key points

- Explains the ST library prefixes: __I is volatile const (read only), __O and __IO are both volatile. Without volatile, the compiler could drop a second write of the same value to an output register.
- Lists three places that need volatile: variables changed in an interrupt and read elsewhere, flags shared between RTOS tasks, and memory-mapped hardware registers.
- Shows a classic bug: squaring a volatile value by reading the pointer twice can multiply two different readings. The fix is to copy it to a local variable once, then square the copy.
- Header rule: only declare globals (extern) in the .h file and define them once in a source file. Defining a global in a header included by two files gives a duplicate-definition link error.
- A static global is private to its source file. If it sits in a header, every file that includes it gets its own copy, so a change in one file is not seen in another. Keep static globals in source files.
- A static local variable is kept in static storage instead of on the stack. It starts at 0 if you give no initial value, and it keeps its value between calls. The example uses one to count how often a function is called.
- Arguments used with the # and ## macro operators are not expanded, even if they are macros themselves. The fix is one extra wrapper macro. Other examples build variable names from line numbers and turn enum names into strings.
- Multi-line macros: nothing, not even a space, may follow the backslash. Wrap multi-statement macros in do{}while(0) so they work inside if/else, and put parentheses around expressions.
- Pages 16-18 list about 20 utility macros: include guards, min/max, struct field offset and size, byte/word conversion, array length, saturating increment, port access and debug prints.
- Check code before copying it. The samples contain typos (such as a misspelled #define), print /n instead of \n, and the max macro on page 16 has a space before its parameter list, which breaks it. The byte/word macros are labeled LSB but put the high byte first.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | volatile, const, and the __I / __O / __IO macros |
| 4-7 | extern, static and const globals across files |
| 7-8 | C program memory layout |
| 8-10 | static globals, locals and functions |
| 11-14 | # and ## macro operators with uses |
| 15-16 | Macro basics and line continuation, with an LED example |
| 16-18 | List of about 20 utility macros and macro safety |
| 19 | sizeof with memset, memcpy and strncpy |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
