# Infantry-2022: HLL team 2022 infantry firmware for the RoboMaster Type A board

<!-- source: https://github.com/Boo0x11/Infantry-2022 -->
<!-- section: embedded/robot-code -->
<!-- about: HLL team 2022 infantry firmware for the RoboMaster Type A board, built with Keil MDK5 and FreeRTOS, with a serial shell for PID tuning, module status LEDs, a NUC auto-aim link and client UI. -->

Embedded control firmware for the 2022 infantry robot of team HLL, covering chassis, gimbal, shooter, operator controls, referee system link and client UI. The README lists four items to improve or add: client UI (first version done), fuzzy PID, a display screen and use of the onboard gyroscope.

[Repository](https://github.com/Boo0x11/Infantry-2022) · C · 2022 · license: not stated · last change 2023-04-19

## What you need

- RoboMaster Development Board Type A (STM32)
- 4x 3508 chassis motors with C620 ESCs on CAN1
- 2x GM6020 gimbal motors on CAN2
- Feeder wheel motor with C610 ESC on CAN2 (README calls it a 6002)
- 2 friction wheel motors with C615 ESCs, plus an ammo cover servo, on timer 2
- WT61C external gyroscope on serial port 7
- RoboMaster remote controller and receiver, with a signal inverter on serial port 1
- NUC onboard computer for auto-aim on serial port 6
- Keil MDK5 on a PC; FreeRTOS and the STM32 firmware library are in the repository

## Build and run

1. Wire the CAN devices: chassis ESCs to CAN1, gimbal motors and feeder wheel ESC to CAN2.
2. Connect the ammo cover servo and the two friction wheel ESCs to timer 2 channels 1, 3 and 4. Check the code for which device uses which channel.
3. Connect serial ports: 1 remote receiver through the inverter, 3 debug, 6 NUC, 7 WT61C gyroscope, 8 referee system.
4. Open the Keil MDK5 project, probably under `PROJECT/`, then build and flash it. The README gives no build or flash steps.
5. Check the LEDs: green blinks twice per second when the system runs. The 8-LED array shows which modules are online (lit means online).
6. Open a serial terminal on port 3 and send `?` to list the shell commands. Commands need no line ending. Use them to adjust PID values.
7. On the remote, the left stick drives the chassis and the right stick aims the gimbal. Upper-left switch, from middle: up changes between remote and keyboard/mouse control, down changes robot mode.
8. Upper-right switch, from middle: up changes fire mode (single, 3-round burst, continuous), down controls the friction wheels and ammo cover. The dial at the upper left fires.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Boo0x11/Infantry-2022/blob/master/README.md) | Wiring list, LED meanings, remote and keyboard controls, folder guide (Chinese) |
| [`TASK/`](https://github.com/Boo0x11/Infantry-2022/tree/master/TASK) | All FreeRTOS tasks; start here for robot behavior |
| [`USER/`](https://github.com/Boo0x11/Infantry-2022/tree/master/USER) | Main function and basic user functions |
| [`DEVICE/`](https://github.com/Boo0x11/Infantry-2022/tree/master/DEVICE) | Driver code |
| [`HARDWARE/`](https://github.com/Boo0x11/Infantry-2022/tree/master/HARDWARE) | Hardware-related code |
| [`USERLIB/`](https://github.com/Boo0x11/Infantry-2022/tree/master/USERLIB) | User library |
| [`PROJECT/`](https://github.com/Boo0x11/Infantry-2022/tree/master/PROJECT) | Not described in the README; by its name, the Keil project files |
| [`FreeRTOS/`](https://github.com/Boo0x11/Infantry-2022/tree/master/FreeRTOS) | FreeRTOS source |
| [`FWLIB/`](https://github.com/Boo0x11/Infantry-2022/tree/master/FWLIB) | STM32 firmware library |
| [`CMISS/`](https://github.com/Boo0x11/Infantry-2022/tree/master/CMISS) | ARM and STM32 core files, plus the ARM DSP math library |

## Good to know

- The 8 status LEDs stand for, in order: remote receiver, chassis motors, gimbal motors, feeder wheel motor, auto-aim NUC, referee system, supercapacitor, gyroscope.
- Keyboard and mouse: WASD move, left button continuous fire, right button 3-round burst, Shift speed boost, Ctrl follow or spinning chassis mode, R ammo cover, E friction wheels, G auto-aim, Z a special mode that is not explained.
- The Type A board's own gyroscope is not used. Attitude data comes from the external WT61C, so a robot without one needs a new gyroscope driver or changes to the code.
- Only the embedded side is described. The README does not give the auto-aim program for the NUC or the serial protocol between the two.
- The README does not state the chassis wheel type, PID values, muzzle speed, power limit handling or any test results.
- Open items in the README: client UI (first version done), fuzzy PID, a display screen (may not be needed) and the onboard gyroscope (low priority).
- The shell is based on the atomlib project on Gitee, and the client UI code is adapted from a RoboMaster forum post. The README warns against refreshing the UI too fast and refers to the official referee system manual.
- The README's folder guide lists a `SHELL` folder, but the top level has none. The shell code must be in another folder.
- No license is stated, so terms for reuse are unknown. The last change was on 2023-04-19. Check the referee system protocol against the current season before use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
