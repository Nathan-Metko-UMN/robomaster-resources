# BoardLink: CAN heartbeat module for gimbal and chassis boards (CZU-Robomaster, XRobot)

<!-- source: https://github.com/CDC666-666/BoardLink -->
<!-- section: embedded/drivers -->
<!-- about: XRobot/LibXR C++ module that checks the two-way CAN link between gimbal and chassis boards with 2 ms heartbeats and a 20 ms timeout; diagnostics only. -->

A small C++ module for the XRobot framework (built on LibXR) by CZU-Robomaster. It runs on both the gimbal board and the chassis board of a two-board robot and reports whether the CAN link works in both directions. It covers diagnostics only: no motion commands and no motor stop on link loss.

[Repository](https://github.com/CDC666-666/BoardLink) · C++ · CZU-Robomaster · license: not stated · last change 2026-12-17

## What you need

- Two controller boards (gimbal and chassis) joined by CAN; board model not stated
- Classic CAN at 1 Mbit/s on both ends; the example uses the bus registered as `can3`
- An XRobot BSP project and the `xrobot` command-line tool (Manifest V2)
- LibXR with threads, CAN callbacks and LatestSnapshot; version not stated
- No other XRobot modules

## Build and run

1. In the BSP root, add the team's module source (skip if already added): `xrobot source add-source https://raw.githubusercontent.com/CDC666-666/czu-robomaster-modules/main/index.yaml --priority 0`
2. Add the module: `xrobot module add CZU-Robomaster/BoardLink@main`
3. Run `xrobot setup`.
4. In the gimbal board's application YAML, add module `CZU-Robomaster/BoardLink` with args `can_bus: can3`, `role: BoardLinkProtocol::Role::GIMBAL`, `task_stack_depth: 2048`. The example also sets `monitor_sleep_ms: 100`.
5. For the chassis board, use the same entry with `role: BoardLinkProtocol::Role::CHASSIS`. Generate a separate firmware for each board.
6. Check the bus: the gimbal board sends ID `0x110`, the chassis board `0x111`. In normal two-way operation, byte 3 (counting from 0) is `0x03` in both frames, and sequence and echo values keep advancing.
7. Disconnect one end, check the online state on the other board, then reconnect and confirm that both echoes resume. In code, read the state with `Online()`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CDC666-666/BoardLink/blob/main/README.md) | Setup commands, YAML example, constructor arguments, frame layout and timeout rules (Chinese) |
| [`BoardLink.hpp`](https://github.com/CDC666-666/BoardLink/blob/main/BoardLink.hpp) | Main module header, by its name; the README describes a class with `Online()` and `OnMonitor()` |
| [`BoardLinkProtocol.hpp`](https://github.com/CDC666-666/BoardLink/blob/main/BoardLinkProtocol.hpp) | Protocol header, by its name; the `BoardLinkProtocol` namespace or type holds the GIMBAL and CHASSIS roles |
| [`CMakeLists.txt`](https://github.com/CDC666-666/BoardLink/blob/main/CMakeLists.txt) | CMake build file for the module |

## Good to know

- Losing the link does not stop the robot. The README says any later actuator use needs its own command age check and re-enable logic.
- Frame: 11-bit ID, 8 bytes. Byte 0 is `0x42`, 1 is version `0x01`, 2 is sender (gimbal `0x01`, chassis `0x02`), 3 is flags, 4-5 own sequence, 6-7 last peer sequence. Both sequences are little-endian uint16.
- Flags in byte 3: bit 0 means the echo field is valid, bit 1 means the sender has confirmed a two-way link. Before hearing the peer, the gimbal board's first frame is `42 01 01 00 00 00 00 00`.
- Online requires an advancing peer sequence and two increasing echoes that match own frames queued under 20 ms ago. Each board stores its last 16 sends. The link goes offline 20 ms after the send time of the last echoed frame.
- Each board targets one frame every 2 ms, 1000 frames/s in total. The README estimates about 12% bus load at 120 bits per frame; this is a calculation, not a measurement.
- The heartbeat thread reads only the newest received frame, so a gap in sequence numbers does not prove that the bus lost frames.
- After a timeout the sequence baseline is rebuilt, so the peer may reboot. There is no session number that persists across reboots.
- IDs `0x101` to `0x105` are reserved for later data and are not sent yet. The sequence number wraps after 65536 queued frames, about 131 s at 500 Hz.
- No license is stated, and the README gives no test results, supported board list or LibXR version. The repository was created and last changed on 2026-12-17.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
