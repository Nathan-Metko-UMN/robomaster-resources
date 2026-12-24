# Mecanum spin-while-driving firmware for the Type C board, with Windows keyboard panel

<!-- source: https://github.com/linxiaosu/robomaster-mecanum-spin-drive -->
<!-- section: embedded/chassis-control -->
<!-- about: Type C board firmware and Windows keyboard panel that keep a four-M3508 mecanum chassis moving in a fixed direction while it spins, using IMU heading. -->

STM32F407 firmware by GitHub user linxiaosu (team not stated) that drives a four-wheel mecanum chassis in a fixed direction while it spins, using IMU heading. A Windows Python panel sends keyboard commands over Bluetooth and shows wheel targets and feedback. Version 1055 / 105501.

[Repository](https://github.com/linxiaosu/robomaster-mecanum-spin-drive) · C · license: not stated · last change 2026-11-30

## What you need

- RoboMaster Development Board Type C (STM32F407)
- 4x M3508 motors with 4x C620 ESCs on CAN1
- Serial Bluetooth module set to 9600 baud, 8N1 (pictured module takes 3.2-6 V)
- ST-LINK programmer (SWD)
- Windows PC with Bluetooth
- Python 3.10 or newer with Tcl/Tk; pySerial is bundled
- Optional: matplotlib, to plot the IMU data the panel exports
- To rebuild: Keil with ARM Compiler 5.06 update 7 and Keil.STM32F4xx_DFP.2.17.1

## Build and run

1. Wire the Bluetooth module to the 4-pin port labeled UART2: Pin 1 RXD to TXD, Pin 2 TXD to RXD, Pin 3 GND to GND, Pin 4 5V to VCC. Leave STATE and KEY open.
2. Set the module to 9600 / 8N1, pair it in Windows and note its COM port.
3. Flash `firmware/Follow_Chassis.hex` with ST-LINK over SWD, or open `MDK-ARM/DBUS.uvprojx` in Keil, select target `Follow_Chassis`, build and flash.
4. Double-click the `.bat` file in the top folder to start the panel, choose the COM port and connect.
5. Point the chassis at the desired forward direction, keep it still, tick DRY (no motor output) and click the button that prepares and captures the fixed forward direction.
6. Check that the panel reads back `1055 / 105501`. Still in DRY, turn the chassis by hand to check the heading sign. Release all direction keys, enable control, then watch wheel targets as you press keys.
7. Stop, raise the chassis securely off the ground, and check each wheel's ID and direction and that STOP works. Then do short, slow floor tests with the ESC power cutoff within reach.
8. Keys: W/S and A/D move along the fixed axes, Q spins counterclockwise, E or Y clockwise; combine them, e.g. W + Y. Space, Esc or STOP halts. Keep focus in the blue key area, since leaving it stops the chassis.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/linxiaosu/robomaster-mecanum-spin-drive/blob/main/README.md) | Wiring, quick start and an explanation of every panel parameter (Chinese) |
| `firmware/Follow_Chassis.hex` | Prebuilt firmware, ready to flash |
| `application/keyboard_drive.c` | Wheel mixing, speed limiting and variable-speed spin code |
| `MDK-ARM/DBUS.uvprojx` | Keil project; use target Follow_Chassis |
| [`Keyboard/`](https://github.com/linxiaosu/robomaster-mecanum-spin-drive/tree/main/Keyboard) | Keyboard panel files, including the bundled pySerial under vendor/ |
| [`LICENSES/`](https://github.com/linxiaosu/robomaster-mecanum-spin-drive/tree/main/LICENSES) | Third-party license texts |

## Good to know

- SINGLE mode drives the selected wheel even when DRY is ticked. Raise the chassis before using it. It runs one motor by ESC ID 1-4 at 50-1500 RPM for 1-15 s.
- The board port labeled UART2 is USART1 on the STM32, which matters when reading or changing the serial code.
- If any wheel target exceeds the limit, all four are scaled by the same ratio, so travel and spin slow together. Example: 150 RPM travel plus 100 RPM spin under a 200 RPM limit becomes 120 / 80 RPM.
- Speeds are wheel-equivalent RPM requests, not measured body speed. The wheel limit can be set up to 6000 RPM. Acceleration and deceleration accept 50-2400 RPM/s.
- Variable-speed spin alternates a low and a high speed. The first low phase lasts the base time (50-2000 ms), later ones about 0.5-1.5 times it. High phases end after 180 or 270 degrees of IMU rotation in turn. In this mode spin ramps at 6000 RPM/s.
- Set the heading mapping to match how the board is mounted. The default assumes the IMU heading decreases when the chassis turns counterclockwise.
- Friction compensation is a raw current command of 0-600, default 0, that fades to zero at a 160 RPM target. The README says to leave it at 0 until direction and limit checks are done.
- The top folder has a demo video (MP4, about 2 MB). The README does not mention referee system power limits, a supercapacitor or a gimbal, and gives no measured performance results.
- No license is stated for the author's own code; the included license files cover third-party parts. The repository was created and last changed on 2026-11-30.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
