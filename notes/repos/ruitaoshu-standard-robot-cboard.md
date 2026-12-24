# standard-robot-CBoard: RoboCup middle-size soccer robot firmware from DJI's 2020 infantry

<!-- source: https://github.com/RuitaoShu/standard-robot-CBoard -->
<!-- section: embedded/robot-code -->
<!-- about: Type C board firmware (Keil, FreeRTOS) that adapts DJI's 2020 infantry code to a RoboCup middle-size soccer robot, with wiring notes and beeper fault codes. -->

Type C board firmware that adapts DJI's open 2020 standard robot (infantry) code to a RoboCup middle-size soccer robot. It drives four chassis motors and two ball-holding motors, talks to an electromagnetic kicker, and accepts control from an onboard computer. The author's team is not named.

[Repository](https://github.com/RuitaoShu/standard-robot-CBoard) · C · license: not stated · last change 2026-03-22

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx, stated clock 180 MHz)
- 4 chassis motors and 2 ball-holding motors with ESCs on CAN1 (models not stated)
- Remote controller with two switches, two sticks and a left wheel
- Electromagnetic kicker board on the port labeled UART1
- ADC-to-serial module on the port labeled UART2
- Onboard computer over USB virtual serial port
- MDK-ARM V5 (Keil) with STM32Cube FW_F4 V1.24.0
- FreeRTOS 10.0.0, CMSIS-RTOS 1.02
- SWD debugger for flashing; OLED display module has its own port

## Build and run

1. Wire the Type C board: XT30 for power, CAN1 for chassis and ball-holding motors, UART1 for the kicker, UART2 for the ADC module, USB for the onboard computer.
2. Number the motors 1 to 6: front left, rear left, rear right, front right, left ball-holding, right ball-holding.
3. Build the Keil project in `MDK-ARM/` and flash over SWD. The README gives no project file name or build steps.
4. If the beeper sounds rapidly and constantly after a first flash, flash DJI's example `17.chassis_task` first, then this firmware. Reset or power cycle if it continues.
5. Start calibration: set both remote switches down, then hold the left stick down-right and the right stick down-left for 2 seconds.
6. Calibrate the chassis: push the left stick up-right and the right stick up-left (drawn as `/''\` in the README).
7. Manual driving: right switch down is no force, middle is chassis mode, up is engineering mode.
8. Ball handling: left switch down is no force with the left wheel controlling ball intake by hand, middle holds the ball with the wheel setting kick voltage, up kicks.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English readme linked from the main one; its content was not checked |
| `doc/ch/protocol.md` | Protocol document (Chinese folder) |
| [`application/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/application) | Robot tasks and all control logic |
| [`components/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/components) | Reusable robot modules: command line, drivers, system components |
| [`bsp/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/bsp) | Board support code for the Type C board |
| [`MDK-ARM/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/MDK-ARM) | Keil toolchain folder |
| [`standard_robot.ioc`](https://github.com/RuitaoShu/standard-robot-CBoard/blob/He-Yingmeng/standard_robot.ioc) | STM32CubeMX pin and peripheral configuration |
| [`Src/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/Src) | Top-level source folder, not described in the README |
| [`Inc/`](https://github.com/RuitaoShu/standard-robot-CBoard/tree/He-Yingmeng/Inc) | Top-level header folder, not described in the README |
| [`handshake_test.txt`](https://github.com/RuitaoShu/standard-robot-CBoard/blob/He-Yingmeng/handshake_test.txt) | Not described; the name suggests a test of the handshake with the onboard computer |

## Good to know

- This is not a RoboMaster competition robot. The README's automatic mode text still mentions a gimbal and shooter, and the calibration section says gyro and gimbal calibration have no real use here.
- Beeper codes give the offline motor: 1 front left, 2 rear left, 3 rear right, 4 front right, 5 left ball-holding, 6 right ball-holding. The lowest number is reported first. A steady red light means the remote is offline and all actuators are disabled.
- Port labels differ from CubeMX names: the board's UART1 is uart6 in CubeMX, and the board's UART2 is uart1.
- In automatic mode (right switch down) the onboard computer takes control after a successful handshake. Moving the right switch returns control to the operator temporarily.
- Axes: x points forward and y is 90 degrees counterclockwise from x, seen from above.
- `chassis_task` and `catch_task` have the highest priority and must not be preempted or blocked. Less time-critical work uses software timers whose accuracy depends on task scheduling.
- The README warns that unlicensed Keil builds only up to 20 KB. It mentions a CMake and arm-none-eabi route in a `tools` folder, but no such folder is in the top-level listing.
- Wheel type, motor models, control gains, test results and the kicker hardware design are not given in the README.
- No license is stated on GitHub. The repository was created and last changed on 2026-03-22. For an infantry robot, DJI's original `20.standard_robot` example is the closer starting point.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
