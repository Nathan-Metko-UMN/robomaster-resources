# PID-balance-robot: two-wheel balancing robot firmware for the RoboMaster A board

<!-- source: https://github.com/yixiaosz/PID-balance-robot -->
<!-- section: embedded/balance-control -->
<!-- about: PlatformIO firmware for a small two-wheel balancing robot on the RoboMaster A board with C610 ESCs and M2006 motors, with a wiring, flashing and LED fault code guide. -->

PlatformIO firmware by GitHub user yixiaosz for a small two-wheel self-balancing robot with an STM32F427 A board and two M2006 motors on C610 ESCs. The README covers wiring, flashing and fault finding in milestones; it does not say whether the robot balances yet.

[Repository](https://github.com/yixiaosz/PID-balance-robot) · C · license: not stated · last change 2026-09-07

## What you need

- RoboMaster Development Board Type A (STM32F427IIH6)
- 12 V DC supply on the 5.5x2.1 jack, center positive, or a DC-DC converter from a 6S battery
- ST-Link V2 (recommended), or a USB data cable for DFU flashing
- USB-TTL serial module for plots
- 2 M2006 motors with 2 C610 ESCs (from milestone 2)
- 6S battery and ESC center board (from milestone 2)
- 120 ohm termination resistor at each end of the CAN bus
- PlatformIO Core (installed with Python 3 and pip), stm32cube framework
- VOFA+ on a PC for live plots

## Build and run

1. Install PlatformIO: `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install platformio`. Check with `pio --version`.
2. Build with `pio run`. The output is `.pio/build/robomaster_a/firmware.bin`.
3. Wire the ST-Link to the white 4-pin SWD socket: 3.3V, GND, SWDIO (PA13), SWCLK (PA14). ST-Link 3.3 V is enough for LED and main loop tests; motors need the 12 V supply.
4. Flash with `pio run --target upload`. ST-Link is the default in `platformio.ini`.
5. Without an ST-Link: BOOT0 to 3.3 V, BOOT1/PB2 to GND, connect USB, reset. In `platformio.ini` set `upload_protocol = dfu` and remove `debug_tool`, then upload. Afterwards return BOOT0 to low and reset.
6. Check the PE11 LED: two quick flashes, then about 0.6 s off, means normal. Even toggling at about 100 ms means CAN init failed; about 200 ms means IMU init failed.
7. For plots, connect USB-TTL RX to PG14 (USART6 TX) and join the grounds. In VOFA+ choose FireWater at 115200 baud.
8. For motors, use CAN1 (PD1/PD0) and set the C610 IDs: left 1, right 2. Lift the wheels off the ground, then check `WHEEL_DIR_LEFT` and `WHEEL_DIR_RIGHT` in `src/board_pins.h`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/yixiaosz/PID-balance-robot/blob/main/README.md) | Wiring, build, flashing, LED codes and troubleshooting guide (Chinese) |
| [`platformio.ini`](https://github.com/yixiaosz/PID-balance-robot/blob/main/platformio.ini) | Build environment and upload protocol (ST-Link by default) |
| [`src/`](https://github.com/yixiaosz/PID-balance-robot/tree/main/src) | Firmware source |
| `src/board_pins.h` | Wheel direction signs; by its name, also pin definitions |
| `src/stm32f4xx_it.cpp` | Interrupt handlers, including the SysTick handler the HAL needs |
| [`boards/`](https://github.com/yixiaosz/PID-balance-robot/tree/main/boards) | Board folder, probably the PlatformIO definition for the A board; the README does not describe it |
| [`robomaster-devboard-examples/`](https://github.com/yixiaosz/PID-balance-robot/tree/main/robomaster-devboard-examples) | Development board examples, judging by the name; the README does not describe it |
| [`AGENTS.md`](https://github.com/yixiaosz/PID-balance-robot/blob/main/AGENTS.md) | Not described in the README; by its name, instructions for AI coding agents |

## Good to know

- Do not connect a 24 V battery directly to the A board; the README warns that this destroys it. Step it down to 12 V first.
- The control frame rate is fixed at 1 kHz; the README asks for at least 100 Hz for the C610.
- Current is soft-limited to +/-3000 (no unit given) while tuning the upright loop; do not raise it without checking. The M2006 can thrash if control is lost: keep your distance and unplug the battery in an emergency.
- The A board USB port is not a serial port because the firmware has no USB CDC. It only serves DFU flashing, without breakpoints or stepping. If the PlatformIO DFU upload fails, the README gives a `dfu-util` command.
- Serial output has six values per line: pitch, gyro_y, target current, actual current, left rpm and right rpm.
- An LED that stays on or off means a clock or startup fault. Check that BOOT0 is low after DFU flashing, that `HSE_VALUE=12000000U` matches the crystal, and that `SysTick_Handler` calls `HAL_IncTick()`.
- The README gives no PID gains, controller structure, mechanical design, robot dimensions or test results. Look in `src/` for the control code.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- Team and season are not stated. The repository was created 2026-08-15 and last changed 2026-09-07. The top level also holds a PDF manual for the A board, with a Chinese file name.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
