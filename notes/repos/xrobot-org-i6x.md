# I6X: Flysky receiver driver for iBus and SBUS (XRobot module, C++)

<!-- source: https://github.com/xrobot-org/I6X -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR module that reads Flysky receivers over UART using iBus or SBUS and publishes up to 16 channels scaled to -1..1, with a bilingual setup guide. -->

A single-header C++ module by xrobot-org that reads a Flysky receiver over a dedicated UART, validates iBus or SBUS frames, and publishes channels scaled to -1..1 on a LibXR Topic. It is not tied to a robot type and does not give channels any meaning.

[Repository](https://github.com/xrobot-org/I6X) · C++ · license: not stated · last change 2026-11-19

## What you need

- LibXR library, with timebase, threading and UART initialized by the board support package (BSP)
- One UART whose RX is used by nothing else; receive queue of at least 32 bytes
- SBUS receiver: 6-channel I6X, 6-channel IA6B, or IA10B (10 channels)
- iBus receiver: any of the above, or IA6 (6 channels, iBus only)
- Flysky i6 or i6X transmitter; the README lists the i6 transmitter as iBus only
- For SBUS: hardware inverter, UART RX inversion, or a non-inverted receiver output
- DMA receive buffers in DMA-accessible memory that meet the BSP's cache and alignment rules

## Build and run

1. On the transmitter, hold `OK` for the system menu, open receiver settings, then output mode, and pick `IBUS` or `SBUS` under serial bus. Hold `CANCEL` to save.
2. Wire the receiver output to the UART RX with a common ground, and check receiver power and pin multiplexing. SBUS needs inversion handled; iBus goes to a non-inverted RX.
3. Initialize the LibXR timebase, threading and UART in the BSP before creating the module.
4. Include `I6X.hpp` and create a long-lived instance, for example `static I6X i6x_0(uart5, {...});`. The README section 7 has a full example.
5. Set `.protocol` to match the transmitter: `I6X::Protocol::SBUS` (default) or `I6X::Protocol::IBUS`. The constructor sets the UART to 100000 baud 8E2 for SBUS or 115200 baud 8N1 for iBus.
6. Subscribe to the Topic (default name `i6x`, must be unique per instance) and read `I6X::Data::normalized[16]`. Map channels to functions in your own code.
7. If no data arrives, check in order: transmitter protocol, receiver support, UART parameters, SBUS inversion, sole use of RX, DMA buffer placement.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/I6X/blob/master/README.md) | Bilingual Chinese and English guide: receiver support table, transmitter setup, calibration, constructor, example, hardware checks |
| [`I6X.hpp`](https://github.com/xrobot-org/I6X/blob/master/I6X.hpp) | The module header; the only C++ file listed at the top level |
| [`CMakeLists.txt`](https://github.com/xrobot-org/I6X/blob/master/CMakeLists.txt) | CMake file for the module; its contents were not reviewed |

## Good to know

- Signal loss: if no valid frame arrives within `offline_timeout_ms` (default 20 ms), the module publishes one all-zero message, then resumes on the next valid frame.
- All-zero output is also what centered sticks give. The Topic carries only normalized values and link state stays internal, so subscribers get no explicit offline flag.
- SBUS has no checksum, so only the header, footer and frame-lost/failsafe flags are checked. A frame-lost or failsafe frame returns `OK` with all outputs at zero.
- iBus frames are checksummed. A bad checksum returns `CHECK_ERR`, and a channel outside 1000..2000 returns `OUT_OF_RANGE`.
- SBUS calibration defaults to 240 / 1024 / 1807 (min / center / max), adjustable per channel through `Param::calibration`; values must satisfy min < center < max <= 2047. iBus is fixed at 1000 / 1500 / 2000.
- It decodes 16 SBUS channels or the first 14 iBus channels. Entries the receiver does not supply stay at zero.
- Topic callbacks run in the UART receiver thread (default priority HIGH, stack setting 2048), so keep them short.
- `I6X::ParseFrame` decodes a frame without hardware, which helps when testing the decoder. It defaults to SBUS and leaves the output unchanged on a parse failure.
- No license is stated. The README gives no build or flash commands, LibXR version, tested boards or test results. The repository was created 2026-11-14 and last changed 2026-11-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
