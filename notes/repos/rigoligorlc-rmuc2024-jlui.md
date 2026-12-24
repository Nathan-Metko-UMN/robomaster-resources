# JLUI: player client UI drawing library, TARS_Go (Jilin University), RMUC 2024

<!-- source: https://github.com/RigoLigoRLC/rmuc2024_jlui -->
<!-- section: embedded/referee-ui -->
<!-- about: Embedded C++ library by TARS_Go (Jilin University) for drawing custom operator client graphics over the referee system serial port, used at RMUC 2024. -->

Small embedded library from Jilin University's TARS_Go team that draws custom graphics on the operator's client through the referee system serial port. It is not tied to one robot type. The team and some nearby universities used it at RMUC 2024. Two functions are listed as unfinished.

[Repository](https://github.com/RigoLigoRLC/rmuc2024_jlui) · C++ · TARS Go (Jilin University) · 2024 · license: MIT · last change 2025-04-19

## What you need

- Embedded controller with a serial port wired to the referee system
- C++ compiler for `jlui.cpp`
- A periodic task to call the tick function (not an interrupt handler)
- A mutex if several threads update the UI (optional otherwise)
- FreeRTOS only if you use the supplied port file
- RAM: 16 bytes per UI element, 30 elements by default

## Build and run

1. Add `jlui.cpp` and `jlui.h` to your firmware project. `jlui_port_freertos.c` is the port file for FreeRTOS.
2. Implement `JLUI_MutexLock`, `JLUI_MutexUnlock` and `JLUI_SendData`. The send function must write the given bytes to the referee system serial port and block until done.
3. If needed, change `JLUI_TOTAL_COUNT` (default 30) in `jlui.h`, or comment out `JLUI_ENABLE_ASSERT` to turn off the debug checks and save CPU time.
4. At startup, before any other JLUI call, run `JLUI_SetSenderReceiverId(senderId, receiverId)` with your robot ID and player client ID. This also clears the internal buffer.
5. Call `JLUI_SetMutexObject(mutex)`. Without a mutex, pass any non-zero pointer.
6. Start a task that calls `JLUI_10HzTick()` periodically. Despite the name, you choose the rate; the README cites 30 Hz for protocol appendix V1.6.3.
7. Create elements with the `JLUI_Create*` functions, keep the returned `Uiid` handle to change them, and remove them with `JLUI_Delete`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/README.md) | English porting guide, usage, internals and known gaps |
| [`jlui.h`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/jlui.h) | Public API and configuration macros |
| [`jlui.cpp`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/jlui.cpp) | Library implementation |
| [`jlui_port_freertos.c`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/jlui_port_freertos.c) | Port file for FreeRTOS |
| [`README_CN.md`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/README_CN.md) | Chinese README, translated from the English one |
| [`LICENSE`](https://github.com/RigoLigoRLC/rmuc2024_jlui/blob/master/LICENSE) | MIT license text |

## Good to know

- Only changed elements are sent, up to 7 per packet, scanned round-robin. Keep the number of elements that change per tick at 7 or fewer for the fastest refresh.
- Each text string takes a whole packet, and string packets alternate with regular ones. The authors strongly advise against changing strings often; cover them with other shapes instead.
- If a creation packet is lost on an unstable link, that element may never appear. A `JLUI_RecreateAllObjects` function is suggested as a fix but is not implemented.
- The protocol's clear-all packet is not implemented, so deleting everything removes elements one by one.
- Do not call JLUI functions from an interrupt handler: the mutex could hang the system.
- The data pointer given to `JLUI_SendData` is invalid after the function returns. Copy the buffer first if you transmit asynchronously, for example with DMA.
- The README refers to serial protocol appendix V1.6.3. Check packet formats, IDs and rate limits against the current season's protocol before use.
- The README names no tested board, compiler or build system, and the file list shows no example project.
- MIT license, provided without warranty. The main README is already in English.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
