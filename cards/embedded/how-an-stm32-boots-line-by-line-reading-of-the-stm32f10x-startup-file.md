# How an STM32 Boots: Line-by-Line Reading of the STM32F10x Startup File (repost, 2015)

<!-- source: https://bbs.robomaster.com/article/205 -->
<!-- section: embedded/tutorials -->
<!-- about: Short tutorial on what an STM32F10x does from reset to main(), with a line-by-line reading of ST's assembly startup file. -->

An 8-page general STM32 tutorial, reposted in 2015, with no author or team stated. It explains what a Cortex-M3 chip does between reset and main(), using stm32f10x_vector.s from ST's old firmware library 2.02. It is not specific to RoboMaster, and newer startup files differ in detail.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/07/192316zw5wrgzyybwgz539.attach/%E8%A7%A3%E6%9E%90%20STM32%20%E7%9A%84%E5%90%AF%E5%8A%A8%E8%BF%87%E7%A8%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/205) · 8 pages

## Key points

- Boot order: on reset the chip takes the stack top from the first word of the vector table and the reset handler address from the second. The handler jumps to the C library's __main, which sets up memory and then calls your main().
- When booting from internal flash, the table starts at 0x8000000: the initial stack pointer is stored there and the Reset_Handler address at 0x8000004. The boot pins can instead select SRAM or the built-in bootloader; the bootloader case is not covered.
- Contrast with ARM7/ARM9: those cores start by executing the instruction at address 0. A Cortex-M3 reads an address from the vector table and jumps to it.
- __main is not your main(). It is a library routine that initializes the stack, heap and program image first, which is why the library expects a function named main.
- Default stack and heap are only 0x400 bytes (1 KB) each, set by Stack_Size and Heap_Size at the top of the file. These are the values to find if you need more of either.
- The vector table is built with DCD entries. The author compares it to a C array of function pointers, one per interrupt service routine.
- DATA_IN_ExtSRAM is 0 by default. Setting it to 1 compiles in a block that configures the FSMC bus for external SRAM before __main runs.
- Beware of typos: SRAM is given as 0x2000000 (the real STM32 base is 0x20000000), the reset vector appears once as 0x80000004, and the read-write section attribute is once misprinted as READONLY.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why a startup file is needed; ARM7/ARM9 versus Cortex-M3 reset; boot pin options |
| 1-6 | Full 224-line assembly listing with numbered lines |
| 3-5 | Vector table entries in the listing |
| 5-6 | Reset handler, external SRAM setup, jump to __main, stack and heap setup |
| 6-7 | Line-by-line explanation of the listing |
| 7-8 | Notes on AREA, DCD, labels and __main |
| 8 | Summary of the whole boot sequence |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
