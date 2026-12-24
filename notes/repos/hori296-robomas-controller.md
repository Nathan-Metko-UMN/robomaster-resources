# RoboMas-Controller: STM32F446RE controller board for M2006 and M3508 motors

<!-- source: https://github.com/Hori296/RoboMas-Controller -->
<!-- section: electrical/main-boards -->
<!-- about: STM32F446RE board and firmware that control up to four M2006 or M3508 motors in speed or position mode over CAN, with PCB production files. -->

Custom board and firmware that drive up to four DJI M2006 or M3508 motors through their ESCs over CAN, with speed or position control. Made by GitHub user Hori296 as a reusable general robot part, not for a named robot type or team. Schematic, PCB, STEP, production files and firmware are published.

[Repository](https://github.com/Hori296/RoboMas-Controller) · C++ · license: MIT · last change 2026-07-27

## What you need

- The custom PCB, with STM32F446RE microcontroller
- Up to four DJI M2006 and/or M3508 motors with their RoboMaster ESCs
- A host PC or microcontroller with a CAN interface to send commands

## Build and run

1. Order the board using the JLCPCB files in the `production` folder under `PCB/`.
2. Build the code in `Firmware/` and flash it to the STM32F446RE. The main README gives no steps for this.
3. Connect the host PC or microcontroller to CAN1 and the RoboMaster ESCs to CAN2.
4. Send one command frame per motor on CAN1: ID `0x221` for motor 1, `0x222` for motor 2, `0x223` for motor 3, `0x224` for motor 4.
5. Fill the frame: byte 0 motor type (1 = M2006, 2 = M3508), byte 1 mode (1 = speed, 2 = position), bytes 2-3 target (int16, scale 1/1000), byte 4 enable, byte 5 angle reset, bytes 6-7 reserved.
6. Keep sending commands at intervals shorter than 500 ms, or the board stops the motors.
7. Read debug frame `0x220` to check speed or position error: two bytes per motor, motors 1 to 4 in order.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Hori296/RoboMas-Controller/blob/main/README.md) | Japanese overview: features, CAN frame layout, timeout behavior, photos |
| [`Firmware/`](https://github.com/Hori296/RoboMas-Controller/tree/main/Firmware) | Firmware; the README lists `inc`, `src` and its own README |
| [`PCB/`](https://github.com/Hori296/RoboMas-Controller/tree/main/PCB) | Board design; the README lists `pcb`, `sch`, `step`, `production` (JLCPCB order files) and its own README |
| [`Images/`](https://github.com/Hori296/RoboMas-Controller/tree/main/Images) | Image folder; contents not listed |
| [`LICENSE`](https://github.com/Hori296/RoboMas-Controller/blob/main/LICENSE) | MIT license text |

## Good to know

- The main README is in Japanese, not Chinese.
- It gives no build or flash steps, toolchain, supply voltage, connector pinout or CAN bit rate. `Firmware/` and `PCB/` are said to have their own READMEs, which were not read for this note.
- Control runs in a 1 ms timer interrupt and CAN reception uses interrupts. Speed mode is PID; position mode is cascaded PID with multi-turn angle estimation and a software zero reset.
- After 500 ms without a command, the board stops the motors, resets the PID and sets output to 0.
- The README does not state target units, byte order or PID gains. Check the firmware before sending a first command. An int16 scaled by 1/1000 only spans about -32.8 to 32.8, which limits the position range per command.
- An RGB LED shows board status, but the README does not explain the colors. The author says the LED colors look wrong in the README animations.
- No measured results are given for tracking error, current or temperature. The README has only photos and animations, and says the pictured board was soldered by hand.
- The README mentions no referee system link or power limit. A team using it on a competition robot should check for these and add them if needed.
- MIT license. Created 2026-07-23 and last changed 2026-07-27, with 0 stars, so there is little sign of outside use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
