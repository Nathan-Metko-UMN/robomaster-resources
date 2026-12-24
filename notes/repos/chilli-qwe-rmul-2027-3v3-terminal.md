# RMUL 2027 3V3 Custom Terminal: unofficial operator client with match simulator

<!-- source: https://github.com/Chilli-qwe/RMUL-2027-3V3-Terminal -->
<!-- section: embedded/referee-ui -->
<!-- about: Unofficial Windows operator client for RMUL 2027 3V3 with HEVC video, MQTT match data, a Python match simulator and a serial probe; not yet tested on a robot. -->

Unofficial Windows operator client for the 2027 University League (RMUL) 3V3 match, adapted from the open-source 27RM_Terminal. It shows match data, live video and a minimap, and comes with a Python match simulator and a serial test tool. Software tests pass; it has not been tried on a robot or at a real event.

[Repository](https://github.com/Chilli-qwe/RMUL-2027-3V3-Terminal) · C++ · 2027 · license: MIT · last change 2026-12-21

## What you need

- Windows with PowerShell for the documented build
- MSYS2 UCRT64 with GCC 16.2, C++17
- CMake 4.5 and Ninja
- Qt 6.12 (Widgets, QML, Quick, SerialPort)
- Paho MQTT C and Protobuf 36
- FFmpeg 9 (HEVC decoding)
- ONNX Runtime 1.31
- Python 3.13 for the simulator
- USB-TTL adapter for serial bench tests

## Build and run

1. Build and test from the repository root: `cd .\terminal`, then `powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\windows\build.ps1 -Test`.
2. Check the result: 37/37 tests passed, plus `RoboMasterClient2025.exe` and `rm_serial_probe.exe`.
3. Start the simulator by double-clicking `terminal\start-simulator.cmd`, then open `http://127.0.0.1:8000/` for its web console.
4. Start the client by double-clicking `terminal\start-client.cmd` while the simulator is running.
5. Self-test the serial probe from `terminal`: `powershell -NoProfile -ExecutionPolicy Bypass -File .\team\scripts\run-serial-probe.ps1 --self-test`. Expect `SELF-TEST PASS`.
6. Listen for robot frames: run the same script with `--port COM5 --baud 921600 --listen-ms 10000 --require-cmd 0310` in place of `--self-test`. Set the COM port to match your adapter.

## Where things are

| Path | What is there |
|---|---|
| `terminal/src/` | C++ core, network, video, QML and Qt interface code |
| `terminal/sim/` | Python 3V3 simulator with web page, MQTT and video simulation |
| `terminal/tests/` | Unit tests and QML rendering tests |
| `terminal/tools/serial/` | Serial probe for bench and field checks |
| `terminal/team/` | Startup, build, stage acceptance and project management documents |
| `terminal/team/scripts/` | Launch scripts for the simulator, serial probe and offline checks |
| `terminal/team/integration/07-hil/PLAN.md` | Hardware-in-the-loop test plan |
| `terminal/docs/` | Development and protocol notes from the upstream project |
| `terminal/resources.qrc` | Qt resource list, currently pointing to placeholder assets |
| `knowledge-base/README.md` | Entry page of the Chinese knowledge base: wiring, video decoding, operating procedure, serial tests |
| `knowledge-base/diagrams/` | Wiring and data flow diagrams |
| `knowledge-base/operator_ui_demo/` | Client screenshots and interface prototypes |

## Good to know

- Not yet done, per the README: physical serial loopback, robot exchange of `0x0311` and `0x0310`, and any test with real event MQTT or video link. The authors require serial and raised-robot tests before final delivery.
- Reported software results: 37/37 CTest, 56 Python simulator tests passed with 6 skipped, 3/3 Node map tests.
- Serial link: 921600 baud, 8N1, no hardware flow control. `0x0310` is robot to terminal, up to 300 bytes at 50 Hz. `0x0311` is terminal to robot, up to 60 bytes at 75 Hz.
- In a match, control data goes from PC over MQTT to the video link transmitter, then UART. The PC does not open a COM port; USB-TTL is only for team debugging and bench tests.
- Video arrives over UDP port 3334, is reassembled from fragments and decoded as HEVC. The client shows a stale warning when the stream stops.
- The interface is fixed to RMUL 3V3: IDs 1/101 (a heavy-class robot, likely the hero), 3/103 infantry, 7/107 sentry, a 300 s match and a 12 m x 8 m map. Engineer, drone, dart and power rune views are hidden, so RMUC use needs changes.
- Based on Yang9008-max/27RM_Terminal at commit `9c7aca8e64e97fc9b9f32b5a96fb63ff058af3b1`, with lineage to ClearWei/RM26_Client from Fudan University's EGA team. Compare with upstream before adopting this copy.
- Code and original documents are MIT; the upstream MIT license is in `terminal/LICENSE`. Check `terminal/THIRD_PARTY_NOTICES.md` for third-party parts. Official rule PDFs are not included and Qt assets are placeholders to replace.
- The README does not explain how to install the dependencies or how to set the client up for the event network. The knowledge base is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
