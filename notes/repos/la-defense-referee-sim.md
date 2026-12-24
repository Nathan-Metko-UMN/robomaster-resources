# Referee_sim: PC simulator of the RoboMaster referee system serial link (2026 protocol V2.0.0)

<!-- source: https://github.com/la-defense/Referee_sim -->
<!-- section: tools/referee-sim -->
<!-- about: Python GUI that simulates the RoboMaster 2026 referee system over USB-TTL, with mock matches, fault injection, UI decoding, log replay and an MQTT custom client. -->

Python desktop tool that feeds simulated referee system frames to a robot main controller over a USB-TTL adapter, so referee code can be tested without official hardware. It also decodes what the robot sends back. Working GUI plus an older command-line script; team not stated.

[Repository](https://github.com/la-defense/Referee_sim) · Python · 2026 · license: not stated · last change 2026-08-09 · **[Code tour](../code-tours/la-defense-referee-sim.md)**

## What you need

- PC with Python (version not stated); the run and build scripts are Windows `.bat` files
- CH340 USB-TTL adapter using 3.3 V logic levels
- Main controller with a referee UART; tested on an MC-02 board, USART1 on PA9/PA10
- `pyserial`; other packages are listed in `requirements.txt`
- `requirements-dev.txt` packages and PyInstaller to build the exe
- Optional: OpenOCD, a CMSIS-DAP probe and `arm-none-eabi-gdb` to inspect parsed values on the STM32H7

## Build and run

1. Wire adapter TX to MCU PA10 (USART1_RX), adapter RX to PA9 (USART1_TX), and GND to GND. RX is only needed to read data back from the robot.
2. From the repository root, run `pip install -r requirements.txt`. The README uses the path `tools/referee_sim/`, which is not in this repository's file list.
3. Start the GUI with `python -m referee_sim_app` or double-click `run_gui.bat`.
4. Select serial mode (default COM4, 115200 baud, 8N1), or loopback mode to try it without hardware.
5. Command-line alternative: set `PORT` and `BAUD` at the top of `referee_sim.py`, then run `python referee_sim.py valid`. Other modes: `large`, `short`, `burst`, `multi`.
6. Run the tests with `python -m pytest tests -q` (path adapted to this repository's layout).
7. Build the Windows exe: `pip install -r requirements-dev.txt`, then `build_exe.bat`. Output is `dist\RefereeSim.exe`; its `--smoke` option starts it and closes it after 2 seconds as a check.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/la-defense/Referee_sim/blob/main/README.md) | Wiring, frame format, GUI features, protocol discrepancies and test results (Chinese) |
| [`referee_sim_app/`](https://github.com/la-defense/Referee_sim/tree/main/referee_sim_app) | The GUI simulator package |
| [`referee_sim.py`](https://github.com/la-defense/Referee_sim/blob/main/referee_sim.py) | Original command-line script with five test modes and the CRC code |
| [`tests/`](https://github.com/la-defense/Referee_sim/tree/main/tests) | Test suite; README reports 76 tests |
| [`TODO.md`](https://github.com/la-defense/Referee_sim/blob/main/TODO.md) | Plan for further development |
| [`RefereeSim.spec`](https://github.com/la-defense/Referee_sim/blob/main/RefereeSim.spec) | PyInstaller configuration for the exe |
| [`build_exe.bat`](https://github.com/la-defense/Referee_sim/blob/main/build_exe.bat) | Builds the single-file Windows exe |
| [`run_gui.bat`](https://github.com/la-defense/Referee_sim/blob/main/run_gui.bat) | Starts the GUI |

## Good to know

- Periodic sending follows official rates: 1 Hz for 0x0001, 3 Hz for 0x0204, 10 Hz for 0x0201, 0x0202 and 0x0208. A mock match runs from pre-start to results with changing health, barrel heat, chassis power, ammo and gold.
- Fault injection covers bad CRC8 or CRC16, data length 0 or 0xFFFF, a flood of 0xA5 bytes, truncated frames, rewritten sequence numbers and joined frames.
- Robot UI drawings (0x0301) appear on a 1920x1080 canvas; robot positions and paths appear on a 28 m x 15 m minimap. All traffic can be logged to JSONL and replayed at a chosen speed.
- Custom client mode uses MQTT and Protobuf with 36 built-in message definitions. The default server is 192.168.12.1:3333 and the client ID is the robot ID.
- The author reports contradictions in the official protocol document. The tool uses 16 bytes for 0x0203, 12 for 0x0303 and 105 for 0x0307; check these if your parser disagrees.
- Hardware test, August 2026: the MC-02 firmware parsed valid frames and did not crash on oversized, empty, flooded or joined frames. About 3 s of feeding returned 2048 bytes, decoded as 41 UI frames.
- The tested firmware marked the referee link offline about 300 ms after frames stopped and recovered when they resumed. That firmware is not in this repository.
- For another robot, change the port, UART pins and robot ID. The default baud rate is 115200; the README gives 921600 for the video link. The GDB commands use that firmware's own symbol names.
- No license is stated, so reuse terms are unknown. The repository was created and last changed on 2026-08-09, and the README lists no prebuilt exe download.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
