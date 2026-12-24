# Code tour: Referee: RM2027 referee system serial protocol library in C11 (CUBOT, season 2027)

<!-- source: https://github.com/CUBOT-robomaster/Referee -->
<!-- section: embedded/referee-ui -->
<!-- about: C11 library that parses and sends RoboMaster 2027 referee system serial frames and draws the operator client UI, with no HAL, RTOS or heap needed. -->

A C11 library that decodes and sends referee system serial frames per the 2027 protocol V1.0.0 and draws the operator client UI. It runs on any little-endian controller; you supply UART bytes, a send function and a millisecond clock. It looks complete for the serial chapter and includes host unit tests.

[Repository](https://github.com/CUBOT-robomaster/Referee) · CUBOT (China University of Mining and Technology) · 2027 · license: not stated · commit `0fc9bcc` of 2026-11-29 · [README notes](../repos/cubot-robomaster-referee.md)

## How it runs

1. Start-up: your code fills `referee_config_t` (`write`, `on_frame`, `lock`, `unlock`, `user`, `offline_ms`) and calls `referee_init()` in `src/referee.c`. Start UART reception only after this call, because it clears the whole `referee_t`.
2. Receive: the UART interrupt passes bytes to `referee_rx_push()` in `src/referee.c`, a lock-free ring buffer for one producer (1024 bytes by default). A task that already has buffered bytes can call `referee_parse()` directly.
3. Update: the main loop or one task calls `referee_update(ref, now_ms)` in `src/referee.c`. It empties the ring into `referee_parse()`, which accepts bytes split at any point.
4. Framing: `process()` in `src/referee.c` looks for SOF `0xA5`, checks the header CRC8, the length limit, then the CRC16 of the full frame. On failure it drops one byte and realigns on the next SOF, so later good frames survive.
5. Checksums: `src/referee_crc.c` does table lookups. CRC8 starts at `0xFF`; CRC16 starts at `0xFFFF` and is stored low byte first.
6. Store: `handle_frame()` in `src/referee.c` finds the command in `k_cmds` (28 entries), copies the data into `referee_data_t` under the lock, and saves time, length and a new-data flag. It then calls `on_frame` for every valid frame.
7. Read: use `referee_data()` in the same task, or `referee_read()` for a locked copy from another task. `referee_is_online()`, `referee_cmd_age_ms()` and `referee_has_new()` report freshness. All are in `src/referee.c`.
8. Send: `referee_send()` and helpers such as `referee_send_sentry_cmd()`, `referee_send_radar_cmd()` and `referee_send_map_path()` in `src/referee.c` build a frame with `referee_pack()` and pass it to your `write` callback.
9. UI: `src/referee_ui.c` builds shapes (`referee_ui_line()`, `referee_ui_arc()`, `referee_ui_float()`), packs each into 15 bytes, and sends them in `0x0301` to the client matching the robot ID from `0x0201`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/README.md) | Chinese setup guide: git submodule or copy, CMake, Keil AC6, STM32CubeIDE, configuration macros, bare-metal HAL and FreeRTOS examples |
| [`include/referee/referee.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/include/referee/referee.h) | Main API. The top comment covers wiring, threading rules and send rate limits. Defines `referee_config_t`, `referee_data_t`, `referee_stats_t`, `referee_t` |
| [`include/referee/referee_protocol.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/include/referee/referee_protocol.h) | Command codes with rates, robot and client IDs, packed structs with size checks, bit field descriptors for `REFEREE_GET` and `REFEREE_SET` |
| [`include/referee/referee_conf.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/include/referee/referee_conf.h) | Compile-time defaults: ring 1024 bytes, receive and transmit data 300 bytes each, offline time 1000 ms |
| [`src/referee.c`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/src/referee.c) | Core: command table `k_cmds`, ring buffer, frame parser `process()`, storage, queries, all non-UI send functions |
| [`include/referee/referee_ui.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/include/referee/referee_ui.h) | UI API: `referee_figure_t`, shape builders, send functions. Origin is bottom left, top right is (1920, 1080), 0 degrees is 12 o'clock, clockwise |
| [`src/referee_ui.c`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/src/referee_ui.c) | UI encoding by bit shifts, decoding, and sending of 1 to 7 figures, text and layer deletion |
| [`include/referee/referee_crc.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/include/referee/referee_crc.h) | CRC8 and CRC16 calculate, verify and append functions |
| [`src/referee_crc.c`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/src/referee_crc.c) | CRC lookup tables and code |
| [`src/referee_internal.h`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/src/referee_internal.h) | Private helpers: little-endian read and write, and direct access to the `0x0301` payload in the transmit buffer |
| [`tests/test_referee.c`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/tests/test_referee.c) | Host tests with no framework: CRC, split and noisy streams, resync, ring, sending, UI, IDs. Also useful as usage examples |
| [`CMakeLists.txt`](https://github.com/CUBOT-robomaster/Referee/blob/0fc9bcc52cc47980b97c98968e52ca8ee0facc14/CMakeLists.txt) | Creates the `referee` target, according to the README. Its contents were not in the source provided for this tour |

## To run it on your robot

- UART: the README example uses `huart6`. Change it to your port in your own code. Settings are 8N1 with no flow control: 115200 baud for the power management module User port, 921600 baud for the video link transmitter.
- UART errors: HAL stops reception after an overrun or similar error. Restart it in `HAL_UART_ErrorCallback()` as the README example does, or no more data arrives. With DMA on F7 or H7, also handle the data cache.
- Send callback: write your own `referee_config_t::write`. It must block until sent or copy the data first, because the library reuses the buffer as soon as the callback returns.
- Clock: pass any increasing millisecond counter as `now_ms`, for example `HAL_GetTick()`. 32-bit wraparound is handled.
- Threads: call parse, update and all send functions from one task, as they share buffers. If an interrupt or another task reads data, set both `lock` and `unlock` and use `referee_read()`. If only one is set, `referee_init()` disables both.
- Memory: set `REFEREE_RX_RING_SIZE` (power of 2, or 0 with `referee_parse()` only), `REFEREE_RX_DATA_MAX` and `REFEREE_TX_DATA_MAX` (118 or more) as project-wide defines. Size is about 2.4 KB by default, 1.0 KB with ring 0 and both limits 118.
- Video link: create a second `referee_t` for that UART. It uses the same frame format and carries `0x0310` (300 bytes out) and `0x0311` (60 bytes in). At full line rate the default ring fills in about 11 ms, so call `referee_update()` often.
- Protocol version: structs follow the 2027 V1.0.0 document dated 2026-10-29. If your event uses another version, compare every struct, ID and size check in `include/referee/referee_protocol.h`.

## Worth reusing

- `src/referee_crc.c` with `referee_crc.h`: referee CRC8 and CRC16. Needs only standard C headers.
- `include/referee/referee_protocol.h`: an English-named list of 2027 commands, IDs and packed structs. Needs only `stdint.h`, a GCC-style compiler and a little-endian CPU.
- `referee_pack()` in `src/referee.c`: builds a full frame without a `referee_t` instance. Depends on the CRC code and `src/referee_internal.h`.
- `referee_figure_encode()` and `referee_figure_decode()` in `src/referee_ui.c`: 15-byte UI figure packing that does not rely on compiler bit field layout.
- `process()` and `drop_front()` in `src/referee.c`: a resync method that suits other SOF plus CRC serial protocols. Tied to `referee_t` buffers.
- `tests/test_referee.c`: noise, truncation and split-stream cases that can be adapted to test another referee parser.

## Watch out

- No license is stated. Ask CUBOT before you publish code that includes it.
- Stored data is all zeros until the first frame. The README loop reads `chassis_power_limit` without a check, so it reads 0 W at start-up. Check `referee_cmd_received()` first.
- `referee_is_online()` is true if any valid frame arrived within `offline_ms` (1000 ms by default). One command can still be stale, so check `referee_cmd_age_ms()` for power and heat data.
- The library does not limit send rate. Limits in `referee.h`: `0x0301` 30 Hz in total, shared by UI and robot messages; `0x0305` 5 Hz; `0x0307` 1 Hz; `0x0308` 3 Hz; `0x0310` 50 Hz.
- The interaction, UI, map path and custom info helpers return `REFEREE_ERR_NOT_READY` until `0x0201` gives the robot ID. UI sends also return it on robots with no operator client, such as the sentry.
- All source files must see the same size macros. Different values give `referee_t` different sizes and corrupt memory, as the README warns.
- The README reports checks with arm-none-eabi-gcc (Cortex-M7) and host GCC only. Keil AC6 has setup steps but no reported test. AC5 is not supported.
- A fixed-length command with the wrong length is still stored: short data is padded with zeros, long data is cut. `size_mismatch` in `referee_stats_t` counts these, so watch it after a protocol update.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
