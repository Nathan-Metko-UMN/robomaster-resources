# mas-infantry-firmware: mecanum infantry firmware, Hebei Univ. of Technology, RMUL 2023

<!-- source: https://github.com/BriMonzZY/mas-infantry-firmware -->
<!-- section: embedded/robot-code -->
<!-- about: Hebei University of Technology's RMUL 2023 mecanum infantry firmware for DJI's C board, with CAN links between boards, PC control over USB and fault beeps. -->

C firmware for a mecanum infantry robot on DJI's C board (STM32F407), by brimonzzy at Hebei University of Technology for RMUL 2023. It covers chassis, gimbal, shooter, referee system and PC control. The README's TODO list is blank and some files are marked with a question mark.

[Repository](https://github.com/BriMonzZY/mas-infantry-firmware) · C · Mas robot (Hebei University of Technology) · 2023 · license: MIT · last change 2023-08-20

## What you need

- DJI RoboMaster Development Board C (STM32F407IGHx, configured at 180 MHz), in chassis and gimbal roles
- Mecanum chassis with four wheel motors, wheels mounted in the O pattern
- Gimbal with yaw, pitch and feeder wheel motors; motor ESCs on CAN
- Snail friction wheel motors and a shooter trigger switch
- DBUS remote control receiver (DR16) on UART3; referee system on UART6
- Optional onboard computer on the chassis board's USB virtual serial port, for automatic mode
- Optional serial link on UART1 for the command-line shell
- Keil MDK-ARM V5, or arm-none-eabi with make and CMake
- STM32Cube FW_F4 V1.24.0, FreeRTOS 10.0.0, CMSIS-RTOS 1.02

## Build and run

1. Keil route: open the `project.uvprojx` project in `MDK-ARM/`. The README warns that an unlicensed Keil can only build firmware up to 20 KB.
2. GNU route: install make, CMake and arm-none-eabi and set the environment variables. `build.bat` and `build-debug.bat` are in the top folder, but the README does not explain them.
3. Set the board role with the jumper cap: fitted means chassis, removed means gimbal.
4. For the 2019 robot structure, enable the `ICRA2019` macro in `appcfg.h`; it switches wheel track, wheelbase and gimbal axis settings.
5. Before power-on, check that no projectile has passed the trigger switch. To remove one, hold one friction wheel and turn the other.
6. Calibrate on level ground with the robot still: short-press the white button. It also runs after the first flash or cleared parameters. After the gyro, the gimbal board finds its angles using the hard stops.
7. Manual mode: right switch up makes the chassis follow the gimbal; middle makes the gimbal follow the chassis. Left switch up toggles the friction wheels, down fires single or continuous shots.
8. Automatic mode: right switch down. The PC takes control; left switch up turns friction wheels on, middle turns them off, down allows single shots only.

## Where things are

| Path | What is there |
|---|---|
| [`application/`](https://github.com/BriMonzZY/mas-infantry-firmware/tree/main/application) | Chassis, gimbal and shooter tasks, plus startup, communication and sensor tasks |
| application/ (infantry_cmd.h) | Command and message definitions shared by the boards and the PC |
| application/ (appcfg.h) | Build options, including the ICRA2019 structure macro |
| `components/modules` | Control functions for chassis, gimbal and shooter |
| `components/algorithms` | Mecanum kinematics, PID and ramp filter |
| `components/protocol` | Packing, sending and receiving of protocol messages |
| `components/referee` | Referee system code |
| `components/bmi088` | BMI088 IMU driver and attitude code |
| [`bsp/`](https://github.com/BriMonzZY/mas-infantry-firmware/tree/main/bsp) | Board support: CAN, UART, remote control and flash drivers, plus CubeMX output |
| `doc/en/readme.md` | English README |
| `doc/en/protocol.md` | English protocol document |
| [`MDK-ARM/`](https://github.com/BriMonzZY/mas-infantry-firmware/tree/main/MDK-ARM) | Keil project |

## Good to know

- English documents are linked in `doc/en`: a README and a protocol description. Start there; they were not read for this note, so their match with the current code is unchecked.
- The boards talk over CAN: gimbal address 0x500, chassis address 0x600. Software timers send chassis position, angle and speed to the PC, and broadcast gimbal data, every 10 ms.
- The chassis and gimbal tasks have the highest priority and must not be blocked or preempted. Work without strict timing runs on software timers, whose accuracy depends on task scheduling.
- Known problem: if the Snail motors fail to initialize, their noise disturbs the gyro and can make the gimbal uncontrollable. The README suggests a band-stop filter, which this version does not include.
- After a single shot in automatic mode, return the left switch to the middle. Otherwise, switching back to manual mode starts continuous fire at once.
- Beeps show offline motors, highest priority first: 1 right front, 2 left front, 3 left rear, 4 right rear, 5 yaw, 6 pitch, 7 feeder wheel. They are masked only with the right switch down and the chassis board linked to a PC running the driver.
- A steady red light means the remote is offline and all actuators are disabled. A steady blue light means no onboard computer heartbeat in automatic mode. No control and no alarm: check the jumper cap.
- The attitude solver is supplied as a compiled library, `AHRS.lib`, so its algorithm may not be readable or editable.
- The README gives no flashing steps, PID tuning guide or test results. GitHub lists the license as MIT, and there is also a separate `license.txt`. The last change was in August 2023.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
