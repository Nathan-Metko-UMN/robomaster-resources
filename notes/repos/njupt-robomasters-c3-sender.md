# C3-sender-IDF5: ESP32-C3 UART to ESP-NOW wireless bridge, NJUPT RoboMasters, 2026

<!-- source: https://github.com/njupt-robomasters/c3-sender -->
<!-- section: electrical/communication -->
<!-- about: PlatformIO firmware that turns two ESP32-C3 boards into a two-way ESP-NOW radio bridge for RoboMaster 2026 serial protocol frames of up to 1470 bytes. -->

Firmware for a pair of ESP32-C3 boards that carries whole RoboMaster 2026 V2.0.0 protocol frames by radio, in both directions, between two serial ports. Published by the NJUPT RoboMasters team. The README ties it to no specific robot and gives no test results.

[Repository](https://github.com/njupt-robomasters/c3-sender) · C++ · PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · license: not stated · last change 2026-09-10

## What you need

- Two ESP32-C3 boards (build target `esp32-c3-devkitm-1`)
- A device with a 921600 baud 8N1 serial port at each end, such as a main controller
- PlatformIO
- Arduino framework, core 3 / ESP-IDF 5
- ESP-NOW v2
- USB connection for flashing and logs

## Build and run

1. Find the MAC address of each board. By default the firmware prints it once over USB at 115200 baud, 5 seconds after power-up.
2. In `src/main.cpp`, set `PEER_MAC` to the address of the other board, never its own. The rest of the code is the same on both boards.
3. Keep `CHANNEL` the same on both boards (default 1).
4. Build from the project folder: `platformio run -e esp32-c3-devkitm-1`. The README calls PlatformIO by its full path, `~/.platformio/penv/bin/platformio`.
5. Flash each board: `platformio run -e esp32-c3-devkitm-1 -t upload`
6. Wire GPIO20 (RX) to the main controller's TX and GPIO21 (TX) to its RX. USB carries logs only, not protocol data.
7. Check the LED on GPIO8 (active low): it blinks at 1 Hz for 5 seconds after a frame in either direction, and flashes briefly every 5 seconds when idle.
8. For startup logs, per-second statistics and hex dumps of frames, set `ENABLE_DEBUG_PRINTS` to 1 and rebuild. It is 0 by default.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/njupt-robomasters/c3-sender/blob/main/README.md) | Wiring, settings, build commands and fault notes, in Chinese |
| `src/main.cpp` | All of the application code, with the main constants at the top |
| [`platformio.ini`](https://github.com/njupt-robomasters/c3-sender/blob/main/platformio.ini) | PlatformIO platform and environment settings |
| `lib/EspNowBus/` | Older vendored ESP-NOW library, kept for history and not used by the current code |
| [`Docs/`](https://github.com/njupt-robomasters/c3-sender/tree/main/Docs) | Not described in the README. The README lists a requirements document and the RoboMaster protocol text at the top level, but they are not there, so they may be in this folder |

## Good to know

- Frames are found by the start byte 0xA5 and the length field. Frame size is 9 bytes plus the data length, up to 1470 bytes. Bad bytes or lengths are dropped and the parser resynchronizes, so partial frames are not output.
- CRC8 and CRC16 are not checked. The receiving application must reject corrupted frames.
- The bridge does not cache or retransmit frames itself. If the send buffer lacks space, the whole frame is dropped and counted.
- The link is point to point with a fixed peer address. The addresses in the README belong to the team's own two boards and must be replaced.
- If `RE-SEND_MAX[5]` or `drop` keeps rising while `RX frames` stays 0, the usual causes are an unpowered peer, a wrong MAC address or different channels.
- A rising `TX frames` count only shows that data entered the ESP-NOW serial buffer, not that it was sent successfully by radio.
- Radio code uses the official `ESP32_NOW_Serial` class. Error messages are always printed, and failed initialization is retried every 2 seconds.
- The README gives no range, latency, throughput or packet loss figures, and does not discuss whether the radio link is allowed in matches.
- No license is stated. The repository was created and last changed on 2026-09-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
