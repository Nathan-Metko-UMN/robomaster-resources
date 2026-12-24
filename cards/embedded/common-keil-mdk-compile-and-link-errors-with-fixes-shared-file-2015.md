# Common Keil MDK compile and link errors, with fixes (shared file, 2015)

<!-- source: https://bbs.robomaster.com/article/1564 -->
<!-- section: embedded/tutorials -->
<!-- about: Lookup list of about 20 common Keil MDK compiler and linker messages with likely causes and fixes, shared in 2015. -->

An 11-page collection of Keil MDK (ARM compiler) warnings and errors with causes and fixes, apparently pasted together from forum answers and a blog. Shared in a post dated 2015-12-06; author and team are not stated. Examples come from STM32 and other ARM projects. Nothing in it is specific to RoboMaster.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/06/195849knamfmcjv3qfschs.attach/Keil%E7%BC%96%E8%AF%91%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98.pdf) · [Forum post](https://bbs.robomaster.com/article/1564) · 11 pages

## Key points

- L6200E (symbol multiply defined): a global is defined in two .c files. Writing extern with an initial value, such as extern uint8 flagu=0, still counts as a definition. Define it once and drop the value from the extern line.
- L6218E (undefined symbol, e.g. FSMC_NORSRAMInit): the text suggests adding the missing header. Our note: this is a linker error, so also check that the library .c file is in the project.
- Error #20 on a library name such as TIM2_IRQChannel: the firmware library files that define it were not added to the project.
- A burst of #65 and #20 errors on lines that look correct usually comes from a missing semicolon in a header, after a declaration or struct. Check every included .h file, not just the flagged line.
- Error #159: a function is called before the compiler has seen its declaration. Put a prototype above the first call.
- Error #109 (expression must have function type): one author traced most of 19 errors to macros that had the same names as functions.
- Error #1113: inline assembly is rejected when generating Thumb code. The workaround is a separate __asm function holding the NOP, called from C.
- Warnings #61-D and #68-D on 1<<31: the constant is a signed 32-bit int, so the shift reaches the sign bit. Cast first: (unsigned int)1<<31.
- Warning C3017W (data may be used before being set) deserves attention: a wrong starting value can cause serious faults. The text says MDK zeroes data first; our note: C does not guarantee that for local variables, so initialize them.
- Warning #550-D (set but never used) can mean the compiler optimized the variable away. Delete it if it is useless, or mark it volatile if the access matters.
- Warning #1295-D: an empty parameter list is a deprecated declaration. Write void f(void) instead of void f().

## Where to look

| Pages | Topic |
|---|---|
| 1 | L6200E, #20, #1-D, #65 |
| 2 | #1113 inline assembly and NOP |
| 3 | #223-D, #1295-D, L6218E |
| 4 | #101, #247, #109 name clashes |
| 5-6 | Shift warnings, #550-D, #159, #70 |
| 7-9 | Explained warnings: #550-D, #1-D, #111-D, C3017W, #177-D, #940-D, #1295-D |
| 9-11 | Explained errors: #65, #20, L6200E, #159, #137, #18 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
