# SuperCapControl: two-board RoboMaster supercapacitor controller (team not stated, 2022)

<!-- source: https://github.com/Rodeson/SuperCapControl -->
<!-- section: electrical/supercapacitors -->
<!-- about: Two-board STM32 supercapacitor controller from 2022 with a four-switch buck-boost stage, cascaded PID power control, CAN link and on-board OLED tuning. -->

Hardware and STM32 HAL firmware for a supercapacitor module that charges from, and feeds power back to, a robot's 24 V chassis supply. Published by GitHub user Rodeson. The board is at V2.0 and a bug log entry shows it was used on a swerve robot.

[Repository](https://github.com/Rodeson/SuperCapControl) · C · 2022 · license: GPL-3.0 · last change 2022-09-11

## What you need

- Control board and separate power board from this repository, joined by an FPC ribbon cable for the PWM lines
- XT30 connectors for power
- Supercapacitor bank (capacity and voltage rating not given in the README text)
- INA240A1 current sensing and OPA2350UA op amps, read by ADC
- MCP9700AT-E_TT temperature sensor
- OLED display, five-way key, RGB LED and buzzer
- STM32 with HAL library (exact chip not stated in the README)
- Robot main controller on CAN that forwards referee system chassis data

## Build and run

1. Before power-up, make sure the capacitor bank is above 12 V. A lower voltage can trip the power management module.
2. Have the robot main controller send CAN standard ID `0x210`: byte 0 is the chassis power limit for the current level, byte 1 is the live buffer energy.
3. Read capacitor voltage from CAN standard ID `0x211`: an unsigned 16-bit value equal to volts times 1000.
4. Use the five-way key and OLED screen on the board to tune parameters at the field.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Rodeson/SuperCapControl/blob/main/readme.md) | Design overview, circuit pictures, control loops, main C struct, CAN examples and bug log (Chinese) |
| [`Hardware/`](https://github.com/Rodeson/SuperCapControl/tree/main/Hardware) | Hardware design files for the module; contents not listed |
| [`Software/`](https://github.com/Rodeson/SuperCapControl/tree/main/Software) | Firmware; contents not listed |
| [`Docs/`](https://github.com/Rodeson/SuperCapControl/tree/main/Docs) | Supporting documents; contents not listed |
| [`Images/`](https://github.com/Rodeson/SuperCapControl/tree/main/Images) | Image folder; contents not listed |
| [`LICENSE`](https://github.com/Rodeson/SuperCapControl/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Known fault (2022-07-31): after long storage the bank fell below 12 V, and the high charging current at power-up made the power management module cut all power. It worked after a restart.
- The author's planned fix is a low-voltage charging mode in firmware. The README does not say it was added, so check the code before relying on it.
- The power stage is a four-switch buck-boost converter. Its four NMOS gates are driven by TIM1 channels 1 to 4, with Q1/Q2 on the 24 V side and Q3/Q4 on the capacitor side.
- Control is cascaded PID: a buffer energy loop, a power loop, then voltage and current loops. A mode flag selects whether the capacitors are used.
- Current is sensed with INA240A1 and ADC because the previous version's INA226 sensors tended to drop off the I2C bus.
- V2.0 has a smaller footprint than the earlier design, which makes it easier to mount on a swerve chassis.
- The sample CAN send function declares a 2-byte buffer but sets the data length to 8, so it reads past the buffer. Correct this before reusing it.
- The README gives no build or flashing steps, IDE, exact STM32 model, bank size, maximum power or measured efficiency.
- Licensed GPL-3.0. Last change was 2022-09-11, so check power and capacitor limits against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
