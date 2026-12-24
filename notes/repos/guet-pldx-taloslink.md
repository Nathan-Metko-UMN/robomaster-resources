# TalosLink: vision-to-MCU serial protocol for STM32 and LibXR (GUET PLDX)

<!-- source: https://github.com/GUET-PLDX/TalosLink -->
<!-- section: embedded/drivers -->
<!-- about: Single-header C++20 serial link between an STM32 running LibXR and the Talos vision program, with host tests and a 150 ms timeout in its firmware module, but no CRC. -->

Single-header C++20 component for the MCU end of the link to the Talos vision program, over UART or USB CDC. By team PLDX of Guilin University of Electronic Technology. It includes the protocol core, host tests and a firmware module used in their sentry gimbal configuration.

[Repository](https://github.com/GUET-PLDX/TalosLink) · C++ · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-11-27

## What you need

- MCU: usable on STM32F407 according to the README
- LibXR source tree (the static assembly section targets LibXR 2.0)
- xrobot 1.0.1 for the firmware module setup
- C++20 compiler and CMake
- A UART or USB CDC port; the firmware module needs `usb_talos_cdc` for itself
- Transmit queue that holds a full feedback frame, up to 37 bytes
- Onboard computer program that speaks the same Talos frames

## Build and run

1. Configure the host test build: `cmake -S . -B build -DLIBXR_SOURCE_DIR=/path/to/LibXR -DLIBXR_NO_EIGEN=ON`
2. Build it: `cmake --build build`
3. Run the tests: `ctest --test-dir build --output-on-failure`
4. For your own firmware, include `TalosLink.hpp`, create a `VisionCallback` at startup, and construct `Pldx::Talos::TalosLink` with the LibXR read port, write port and callback.
5. Call `Poll()` regularly to parse queued bytes and `Send()` to transmit; check both results. To parse only, construct the link with callbacks and call `Feed()` with an explicit address and byte count. Use one thread per link.
6. For xrobot firmware, use the folder as a module; CMake adds the header path to the existing `xr` target. Configure `module` and ordered `args` to match the constructor in `TalosLink.hpp`.
7. Reserve `usb_talos_cdc` for this module and have the onboard computer send ID 02 (len 29) or ID 04 (len 4) and accept ID 01 (len 29) and ID 03 (len 3).

## Where things are

| Path | What is there |
|---|---|
| [`TalosLink.hpp`](https://github.com/GUET-PLDX/TalosLink/blob/main/TalosLink.hpp) | Everything in one header: frame structs, encoder, stream parser, LibXR port adapter and the firmware application module |
| [`README.md`](https://github.com/GUET-PLDX/TalosLink/blob/main/README.md) | Usage, frame table, build commands and firmware integration notes, in Chinese |
| `tests/talos_link_test.cpp` | Host-side tests for parsing and for sending and receiving through port queues |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/TalosLink/blob/main/CMakeLists.txt) | Adds the header path to an xrobot build, or builds the tests standalone |

## Good to know

- Frames are little-endian and packed with 32-bit floats: header `5A len id`, tail `A5`. `len` counts payload only, not header, timestamp or tail. Units are rad, rad/s, m and ms; red is 0, blue is 1.
- MCU sends ID 01 (37 bytes: time, color, muzzle speed, attitude, angular rate) and ID 03 (11-byte status or 21-byte simplified attitude). It receives ID 02 (33 bytes: fire advice, target angles, feedforward, distance) and ID 04 (8 bytes: target yaw).
- There is no CRC, so some corrupted frames can pass. The parser handles split, joined and noisy data and rejects invalid booleans, non-finite floats and negative distances.
- The firmware module polls and tries to send attitude every 1 ms, and sends the status frame every 100 ms. If the USB queue is full, that attitude sample is dropped. ID 04 controls yaw only, holds the latest pitch, and clears feedforward and fire advice.
- After 150 ms without a valid vision frame, the firmware module marks auto-aim offline and clears fire advice. With the protocol core alone, your code must handle timeout, control mode and firing safety.
- Without referee system data, the module reports muzzle speed 0 and color red. The power rune and quanta fields are always sent as 0, so the onboard computer should not rely on them.
- The 300-byte Quanta struct is defined but not parsed, because its size does not fit the one-byte length field. Using it needs packet splitting or a wider length field on both ends.
- The firmware module depends on PLDX data sources such as `gimbal_euler`, `gimbal_gyro`, `launcher_ref` and `sentry_ref`. The example in `User/RobotConfig/` is not in this repository's file list, so other robots need their own wiring.
- No license is stated. The README does not link the Talos vision program or LibXR, and gives no latency or on-robot test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
