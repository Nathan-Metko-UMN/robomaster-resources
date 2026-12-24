# STM32 DWT high-precision timer library manual, from the SYSU_Infantry repository

<!-- source: https://github.com/kanbudongyeyaokan/SYSU_Infantry -->
<!-- section: embedded/drivers -->
<!-- about: Short guide to an STM32 DWT cycle-counter library for precise PID dt, microsecond delays and code timing. -->

A 3-page usage guide for a small C library (bsp_dwt.h and bsp_dwt.c) that times code with the Cortex-M cycle counter. It comes from the SYSU_Infantry code repository and is dated June 2026; the document itself names no team or robot.

[Chinese PDF](https://raw.githubusercontent.com/kanbudongyeyaokan/SYSU_Infantry/develop/SYSU_Infantry/1-Hardware_Layer/bsp_dwt/DWT%E5%BA%93%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/kanbudongyeyaokan/SYSU_Infantry) · 3 pages · Sun Yat-sen University (SYSU), going by the repository name

## Key points

- Why not HAL_GetTick: it resolves only about 1 ms, too coarse for a motor loop that itself runs every 1 ms. The DWT cycle counter resolves about 5.9 ns at 168 MHz and is read without an interrupt.
- The 32-bit counter wraps about every 25.56 s at 168 MHz. The library counts wraps in software to build a 64-bit timeline, but it only notices a wrap when one of its time functions is called.
- Call DWT_Init right after the system clock setup and before CAN, motors or PID. Pass the CPU clock in MHz: 168 for F405/F407, 180 for F427 (A board).
- For PID, keep one last-count variable per loop and call DWT_GetDeltaT(&last) each cycle to get the real dt in seconds. On the first pass, only store the timestamp and return.
- To time a block of code, call DWT_GetDeltaT before and after it with the same variable; the second call returns the run time in seconds.
- DWT_Delay_us takes microseconds and DWT_Delay takes seconds. Both busy-wait and hold the CPU, so use them for short needs such as software SPI or I2C timing, and osDelay for millisecond waits in RTOS tasks.
- Call DWT_SysTimeUpdate from a periodic task so that no wrap is missed. The text suggests a task at around 100 Hz, while its sample task runs once per second; both are far inside the 25 s limit.
- Safety features: if DWT_Init was forgotten, timing functions return a non-zero safe value to avoid divide-by-zero. Time updates run with interrupts disabled, so the guide says they can be mixed between interrupts and the main loop.
- Reader's note: the wrap-around example has an arithmetic slip. 10 minus 0xFFFFFFF0 in unsigned 32-bit math is 26, not the 20 printed; the method is still correct for gaps shorter than one wrap.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why DWT, counter wrap, 64-bit timeline, delta-time math, file list |
| 2 | Initialization, dt for PID, microsecond delays |
| 3 | Delay warning, timing code, precautions, heartbeat task |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
