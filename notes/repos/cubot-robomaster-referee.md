# CUBOT Referee: portable C11 referee system serial protocol library (2027 season)

<!-- source: https://github.com/CUBOT-robomaster/Referee -->
<!-- section: embedded/referee-ui -->
<!-- about: CUBOT's portable C11 library for the 2027 referee system serial protocol: parses and sends frames and draws client UI, with no HAL, RTOS or heap needed. -->

Embedded C library by team CUBOT that parses, checks, stores and sends referee system serial frames for any robot, and draws operator client UI. It follows chapter 1 of the RoboMaster 2027 protocol V1.0.0 (2026-10-29). Host tests are included; the README reports no on-robot results.

[Repository](https://github.com/CUBOT-robomaster/Referee) · C · CUBOT (China University of Mining and Technology) · 2027 · license: not stated · last change 2026-11-29 · **[Code tour](../code-tours/cubot-robomaster-referee.md)**

## What you need

- C11 compiler: GCC, Clang or Keil ARM Compiler 6 (ARM Compiler 5 is not supported)
- One UART at 115200 baud, 8N1, no flow control, for the power management module User port
- Optional second UART at 921600 baud, 8N1, for the video link transmitter
- A monotonic millisecond counter, for example `HAL_GetTick()`
- RAM per `referee_t` instance: about 2.4 KB by default, about 1.0 KB at minimum settings
- C library functions `memcpy`, `memset`, `memmove` only; no heap, RTOS or HAL
- CMake for the supplied build file and host tests

## Build and run

1. Add it: `git submodule add https://github.com/CUBOT-robomaster/Referee.git <path>`, or copy only `include/` and `src/`. With a submodule, teammates who already cloned run `git submodule update --init`.
2. CMake: add `add_subdirectory(<path>)` and `target_link_libraries(${CMAKE_PROJECT_NAME} referee)`. For CubeMX projects, place them after `add_subdirectory(cmake/stm32cubemx)`.
3. Keil: add `referee.c`, `referee_crc.c` and `referee_ui.c` from `src/`, select compiler version 6 and `c11` or `gnu11`, and add `<path>\include` to Include Paths.
4. Optional: set macros such as `REFEREE_RX_RING_SIZE=0` as project-wide compile definitions (`PUBLIC` in CMake). Do not edit `referee_conf.h`.
5. Include `referee/referee.h`, fill `referee_config_t` with a `write` callback (needed only for sending), and call `referee_init()` before starting UART reception.
6. Call `referee_rx_push()` in the UART receive interrupt and `referee_update(&referee, now_ms)` in the main loop or one RTOS task. Restart reception in the UART error callback.
7. Read with `referee_read()` or `referee_data()`; send with calls such as `referee_send_sentry_cmd()` and `referee_ui_send_figures()`. UI sending works only after frame 0x0201 has arrived.
8. Run host tests: `cmake -S . -B build && cmake --build build && ctest --test-dir build --output-on-failure`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CUBOT-robomaster/Referee/blob/main/README.md) | Chinese integration guide with bare-metal HAL and FreeRTOS example code |
| `include/referee/referee.h` | Main API: the `referee_t` instance, frame parsing, storage, queries and sending |
| `include/referee/referee_protocol.h` | Command codes, IDs, packed data structs with length assertions, bit-field descriptors |
| `include/referee/referee_ui.h` | Encoding and sending of client UI figures (0x0100 to 0x0104, 0x0110) |
| `include/referee/referee_conf.h` | Compile-time defaults: buffer sizes, ring buffer, offline timeout |
| `include/referee/referee_crc.h` | CRC8 and CRC16 from the protocol appendix |
| [`src/`](https://github.com/CUBOT-robomaster/Referee/tree/main/src) | The three source files to compile: `referee.c`, `referee_crc.c`, `referee_ui.c` |
| [`tests/`](https://github.com/CUBOT-robomaster/Referee/tree/main/tests) | Host-side tests; keep them out of firmware builds because they contain a `main()` |
| [`CMakeLists.txt`](https://github.com/CUBOT-robomaster/Referee/blob/main/CMakeLists.txt) | Defines the `referee` library target |

## Good to know

- Verified only with arm-none-eabi-gcc for Cortex-M7 (no warnings with `-Wall -Wextra`) and host GCC. Keil ARM Compiler 6 setup is described but not listed as verified.
- Chapter 2 of the protocol, the MQTT and Protobuf custom client link, is not covered. Video link frames 0x0310 and 0x0311 are supported through a second instance.
- The transmit buffer is reused as soon as `write` returns true: block until sent or copy first, never pass the pointer straight to `HAL_UART_Transmit_DMA`. On F7/H7, keep DMA receive buffers out of D-Cache or invalidate it.
- Parse, update and send calls share buffers and must run in one task or loop. Other tasks or interrupts should use `referee_read()` with the lock and unlock callbacks configured.
- Configuration macros must match in every file. Different values change the size of `referee_t` between files and cause memory corruption.
- No rate limiting is built in. Respect 30 Hz total for 0x0301, 5 Hz for 0x0305, 1 Hz for 0x0307, 3 Hz for 0x0308 and 50 Hz for 0x0310. Frame 0x0303 arrives 5 times per trigger, then repeats at 1 Hz, so filter duplicates.
- In the 2027 protocol, chassis voltage, current and power in 0x0202 are reserved fields. The referee system reports only buffer energy.
- After a failed check the parser drops one byte and realigns at the next frame start. For known commands, length differences from the protocol are counted in `size_mismatch`, which helps reveal a protocol revision.
- No license is stated. The repository was created and last changed on 2026-11-29, so check for later protocol versions before use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
