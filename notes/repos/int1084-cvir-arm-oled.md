# cvir-arm-oled: four-servo arm firmware, CVIR control-group assessment, 2026

<!-- source: https://github.com/int1084/cvir-arm-oled -->
<!-- section: embedded/tutorials -->
<!-- about: STM32F103C8T6 firmware for a four-servo SG90 arm with OLED, buttons and serial commands, from a CVIR 2026 control-group assessment. -->

STM32F103C8T6 firmware for a small four-axis hobby-servo arm (base, shoulder, elbow, gripper) with buttons, an OLED and serial control. It was made for CVIR's second-round embedded control assessment, not for a competition robot. Basic motion works; IMU, USB and a 1 ms control tick are not done.

[Repository](https://github.com/int1084/cvir-arm-oled) · C · 2026 · license: not stated · last change 2026-11-30

## What you need

- STM32F103C8T6 board (LQFP48, 72 MHz) with 8 MHz external crystal
- 4 x SG90 servos
- I2C OLED display (model not stated in the README)
- 4 push buttons, active low, using internal pull-ups
- ST-Link and STM32CubeProgrammer
- Serial adapter for USART2, 115200 8N1
- STM32CubeMX 6.18.1
- CMake 4.4.0 and Ninja 1.13.2
- arm-none-eabi-gcc 14.3.1 (ST gnu-tools-for-stm32)

## Build and run

1. Wire servos 1 to 4 (base, shoulder, elbow, gripper) to PA8, PA0, PA6, PB6. OLED: SCL to PB8, SDA to PB9.
2. Wire buttons: plus PA9, minus PA10, change PA11, confirm PA12. Serial is on PA2/PA3 and SWD on PA13/PA14.
3. Configure with `cmake --preset Debug` (or `Release`).
4. Build with `cmake --build build/Debug`. The output is `build/Debug/oled.elf`.
5. Flash over ST-Link: `STM32_Programmer_CLI -c port=SWD -w build/Debug/oled.elf -v -rst`. VS Code tasks for this are in `.vscode/tasks.json`.
6. Open USART2 at 115200 8N1. Send `1` plus one digit to select servo 1 to 4, then `0` plus three digits for an angle from 000 to 180, e.g. `0090` for 90 degrees.
7. Check servo selection in the code first: the README table says `1` plus one digit, but its example uses `1090` to select servo 1.
8. To move all four axes together, send `2`, then 12 digits (four 3-digit angles).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/int1084/cvir-arm-oled/blob/main/README.md) | Pin table, build and flash commands, serial protocol, to-do list (Chinese) |
| [`Core/`](https://github.com/int1084/cvir-arm-oled/tree/main/Core) | Application code, including main.c and the HAL configuration |
| [`oled.ioc`](https://github.com/int1084/cvir-arm-oled/blob/main/oled.ioc) | CubeMX project file with pin, clock and timer setup |
| [`docs/`](https://github.com/int1084/cvir-arm-oled/tree/main/docs) | Design notes (part choice, cost, servo calibration, tests), power and interface safety checklist, schematics |
| `docs/schematic-annotated.pdf` | Core board schematic with numbered callouts and a legend |
| `docs/schematic.pdf` | Original core board schematic |
| [`.vscode/`](https://github.com/int1084/cvir-arm-oled/tree/main/.vscode) | Build, flash and debug tasks, plus clangd settings |
| [`cmake/`](https://github.com/int1084/cvir-arm-oled/tree/main/cmake) | CubeMX-generated toolchain files, not meant for hand editing |
| [`Drivers/`](https://github.com/int1084/cvir-arm-oled/tree/main/Drivers) | STM32 HAL drivers and CMSIS |
| [`AI.MD`](https://github.com/int1084/cvir-arm-oled/blob/main/AI.MD) | Statement of how AI tools were used |

## Good to know

- Each servo uses channel 1 of its own timer (TIM1 to TIM4), with PSC 71 and ARR 19999: 50 Hz at 1 us resolution.
- Pulse width is 500 + 11 x angle in us, so 180 degrees gives 2480 us within the stated 500 to 2500 us range.
- Single-axis moves are interpolated in 15 us steps to avoid jumps. Four-axis moves share one time base so all joints arrive together.
- Still on the to-do list: MPU6050 reading over 400 kHz hardware I2C, USB CDC or custom HID link, 1 ms control timer, and a servo zero and travel calibration table.
- The OLED uses software I2C on PB8/PB9.
- The README describes no inverse kinematics, CAN bus, or referee system link. Commands are joint angles only.
- For another arm, recheck the pulse formula, angle limits and pin map, since the servo calibration table is not finished.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- The README gives no measured accuracy, speed or load figures. It says test records are in the design notes, which were not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
