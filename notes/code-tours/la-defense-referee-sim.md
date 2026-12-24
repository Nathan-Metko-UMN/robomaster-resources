# Code tour: Referee_sim: Python GUI that simulates the RoboMaster 2026 referee system serial link

<!-- source: https://github.com/la-defense/Referee_sim -->
<!-- section: tools/referee-sim -->
<!-- about: Python GUI that sends simulated 2026 referee system frames to a robot over USB-TTL, runs a mock match, injects bad frames, decodes robot UI drawings and includes an MQTT custom client. -->

PC program (Python, PySide6) that sends RoboMaster 2026 protocol V2.0.0 referee frames to a robot's main controller over a USB-TTL adapter and decodes the replies. It also has an MQTT custom client tab. Version 0.1.0 with unit tests; the README reports a bench test on an MC-02 board.

[Repository](https://github.com/la-defense/Referee_sim) · 2026 · license: not stated · commit `392a0ba` of 2026-08-09 · [README notes](../repos/la-defense-referee-sim.md)

## How it runs

1. Start: `python -m referee_sim_app` or `main.py` calls `main()` in `referee_sim_app/gui/app.py`, which opens `MainWindow`. The `--smoke` flag closes it after 2 s to check a packaged exe.
2. `gui/main_window.py` loads saved settings through `core/settings.py`, then builds six tabs in this order: send, periodic send, match flow, receive/parse, record/replay, custom client.
3. Connect: `_toggle_connect()` opens `SerialTransport` or `LoopbackTransport` from `core/transport.py`. Serial reads run in a background thread; `RxBridge` passes the bytes to the Qt main thread.
4. Single frames: `SendTab` in `gui/tabs.py` builds a form from a `CommandSpec`, then calls `encode_command()` (`protocol/commands.py`) and `build_frame()` (`protocol/frame.py`). `core/injector.py` can then damage the frame.
5. Periodic frames: `Scheduler.tick()` in `core/scheduler.py` returns every frame that is due, one entry per command ID. The tabs supply the builder functions and send the result.
6. Mock match: `MatchTab` in `gui/tabs.py` steps `MatchFlow.update(dt)` from `core/match_flow.py` through its phases. `values()` fills the periodic frames; events send 0x0207, 0x0206, 0x0104 and 0x0002.
7. Output: the send, periodic send, match flow and replay tabs all use `MainWindow.send_bytes()` in `gui/main_window.py`. It writes to the transport, logs to `core/recorder.py` (JSONL) if recording is on, and adds a TX row to the receive tab.
8. Input: `MainWindow._on_rx()` feeds bytes to `FrameParser` (`protocol/frame.py`), which checks CRC8, length and CRC16, and moves on one byte after a failure. Valid frames go to the recorder and `ReceiveTab`.
9. Display: `protocol/ui_graphics.py` decodes 0x0301 drawings for `gui/canvas.py` (1920x1080). `core/visual.py` converts 0x0305 positions and 0x0307 paths for `gui/map_canvas.py` (28 m x 15 m field).
10. Custom client, separate from serial: `gui/client_tab.py` uses `client/mqtt_client.py` to publish 11 command topics and subscribe to 25 server topics, encoded by `client/proto.py`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/README.md) | Wiring, frame format, GDB check commands, bench results, feature list and known contradictions in the official protocol document |
| [`referee_sim.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim.py) | Older standalone command-line script with five modes: `valid`, `large`, `short`, `burst`, `multi`. Smallest example of building a frame |
| [`referee_sim_app/protocol/frame.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/protocol/frame.py) | `build_frame()`, `ParsedFrame` and the streaming `FrameParser` |
| [`referee_sim_app/protocol/crc.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/protocol/crc.py) | CRC8 and CRC16 tables and functions |
| [`referee_sim_app/protocol/commands.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/protocol/commands.py) | `COMMANDS` table: ID, length, direction, rate and fields for each command, plus `encode_command()` and `decode_command()` |
| [`referee_sim_app/protocol/ui_graphics.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/protocol/ui_graphics.py) | `Figure` (15-byte drawing with bit fields) and the 0x0301 content builder and decoder |
| [`referee_sim_app/core/match_flow.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/core/match_flow.py) | `MatchConfig` and `MatchFlow`: match phases, invented robot values and events, with no GUI code |
| [`referee_sim_app/core/scheduler.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/core/scheduler.py) | `SchedEntry` and `Scheduler` for periodic frames |
| [`referee_sim_app/core/injector.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/core/injector.py) | Fault functions: bad CRC, zero or oversize length, 0xA5 flood, cut frame, changed sequence number, joined frames |
| [`referee_sim_app/core/transport.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/core/transport.py) | Serial port and loopback behind one `Transport` interface |
| [`referee_sim_app/core/recorder.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/core/recorder.py) | JSONL recording and `iter_replay()` |
| [`referee_sim_app/gui/main_window.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/gui/main_window.py) | Connection bar, shared send and receive functions, settings load and save |
| [`referee_sim_app/gui/tabs.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/gui/tabs.py) | `SendTab`, `FigureComposer`, `SchedulerTab`, `MatchTab`, `ReceiveTab`, `ReplayTab` |
| [`referee_sim_app/gui/canvas.py`](https://github.com/la-defense/Referee_sim/blob/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/gui/canvas.py) | `RefereeCanvas`, which draws the robot's 0x0301 operator UI |
| [`referee_sim_app/client/`](https://github.com/la-defense/Referee_sim/tree/392a0ba81f9950784a78d419226e8c47b07a8998/referee_sim_app/client) | Custom client: 36 message definitions in `messages.py`, a small Protobuf codec in `proto.py`, a paho-mqtt wrapper in `mqtt_client.py` |
| [`tests/`](https://github.com/la-defense/Referee_sim/tree/392a0ba81f9950784a78d419226e8c47b07a8998/tests) | Pytest files for the protocol, match flow, settings, map conversion and MQTT client code, plus `mqtt_broker.py`, a minimal local MQTT broker. None for the scheduler, recorder, serial transport or GUI |

## To run it on your robot

- Install: from the repository root run `pip install -r requirements.txt`, then `python -m referee_sim_app`. For a Windows exe, install `requirements-dev.txt` and run `build_exe.bat`, which creates `RefereeSim.exe` in `dist`.
- Wiring (README.md): adapter TX to the referee UART RX, adapter RX to its TX, and common GND, at 3.3 V. The tested MC-02 uses USART1: PA10 is RX, PA9 is TX. Use your own board's referee UART pins.
- Serial port: choose port and baud rate in the GUI. Defaults are COM4 and 115200, 8N1. For the old script, edit `PORT` and `BAUD` at the top of `referee_sim.py`. The README gives 921600 for the video link.
- Robot ID: default is 7 (red sentry). Choose yours in the periodic send and match flow tabs. Red IDs are 1 to 7 and 9; blue IDs are 101 to 107 and 109, listed under 0x0201 in `protocol/commands.py`.
- Robot limits: edit `MatchConfig` in `core/match_flow.py`. Defaults are 100 HP, heat limit 240, cooling 30/s, 45 W and 30 m/s. `MatchTab` only passes in robot ID, match length and shot interval.
- Protocol version: if your firmware uses another season's layout, change the lengths and fields in `protocol/commands.py`, then the expected lengths in `tests/test_commands.py`.
- MQTT: host, port and client ID are set in the custom client tab. Defaults are 192.168.12.1, 3333 and 7; the client ID must be the robot ID. Message layouts are in `client/messages.py`.
- Firmware checks: the README GDB commands use an STM32H7 target, `Basic_Framework_MC02.elf`, and symbols `referee_info` and `referee_daemon`. Replace them with your chip, file and symbol names.

## Worth reusing

- `protocol/frame.py` with `protocol/crc.py`: build and stream-parse referee frames. Standard library only.
- `protocol/commands.py`: 2026 V2.0.0 command table with a generic encoder and decoder. Standard library only; labels are in Chinese.
- `protocol/ui_graphics.py`: encode and decode 0x0301 drawings, useful for checking a robot's operator UI code. Standard library only.
- `core/injector.py`: bad-frame generators for testing firmware parsers. Needs only `protocol/crc.py` and `protocol/frame.py`.
- `client/messages.py` with `client/proto.py`: 36 custom client messages without a Protobuf compiler. Standard library only; `client/mqtt_client.py` adds paho-mqtt.
- `tests/mqtt_broker.py`: `MiniBroker`, a small local MQTT 3.1.1 broker for testing a custom client without the real server. No login or retained messages.

## Watch out

- Safety: default frames report a match in progress with gimbal, chassis and shooter power on. Firmware that acts on these may move or fire. No confirmation step is visible, so lift the robot and unload it first.
- `referee_sim.py` sends older layouts: 0x0201 is 13 B and 0x0202 is 16 B. The GUI app sends 17 B and 14 B. Firmware with old structs or strict length checks can behave differently with each tool.
- The mock match is not a rules engine. At default settings heat drops to 0 between shots, each 5 HP hit is overwritten on the next update, red always wins, and shot speed can reach 32 m/s against a 30 m/s limit.
- Use one fault option at a time in `SendTab`. Zero or oversize length recalculates the CRCs and undoes the bad CRC options. Flood plus cut frame sends only 10 bytes of 0xA5.
- In `gui/client_tab.py`, a hex value made only of digits is read as a number: `1234` in a bytes field becomes 1234 zero bytes. Connect callbacks also change Qt widgets from the MQTT thread, which is unsafe.
- `gui/canvas.py` draws every operation except delete, so modifying a figure that was never added still shows up. The recorder saves only valid received frames, so corrupt bytes from the robot are lost.
- The official document contradicts itself on some lengths. This code uses 16 B for 0x0203, 12 B for 0x0303 and 105 B for 0x0307. Check them against your firmware.
- GUI text and comments are in Chinese. README commands use `tools/referee_sim/`, which is not in this repository; run from the root. No license file is listed. Parts of `commands.py` and `tabs.py` were not seen for this tour.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
