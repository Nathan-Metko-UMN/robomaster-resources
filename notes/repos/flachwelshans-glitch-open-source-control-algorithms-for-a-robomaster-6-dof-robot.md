# Engineer robot firmware: 6-axis arm, chassis with leg actuators, custom controller

<!-- source: https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32H723 firmware for an engineer robot: 6-axis arm with kinematics and gravity compensation, chassis with leg control and power limit, and a hand-moved custom controller. -->

Three embedded firmware projects in C for a RoboMaster engineer robot: the chassis, the 6-axis arm, and a custom controller the operator moves by hand to steer the arm. The team and season are not named. The README describes all three as implemented but gives no test results.

[Repository](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm) · C · license: MIT · last change 2026-08-30

## What you need

- Custom main controller boards with STM32H723VGT6 (Cortex-M7), used by all three projects
- Motors on three FDCAN buses; protocols supported: DJI, DM, LK, BM
- CH040 and INA226 devices, WS2812 LEDs, buzzer
- Supercapacitor and referee system on the chassis
- Remote control receiver; keyboard and mouse control
- Keil MDK-ARM 5 with Arm Compiler 5
- STM32CubeMX
- ST-Link or J-Link
- FreeRTOS, STM32 HAL, CMSIS-DSP (in the project folders)

## Build and run

1. The README has no build or flash steps. It names `MDK-ARM/FORGE-H7.uvprojx` as the Keil project and `FORGE-H7.ioc` as the STM32CubeMX project inside each of the three firmware folders.
2. Before first use, lift the robot off the ground and check every motor direction; signs depend on how the motors are mounted.
3. Hold the custom controller at its mechanical zero, power it on, and wait until it has recorded the zero point.
4. Start the arm and confirm that serial data from the controller is arriving (controller `USART10` to arm `USART3`).
5. Set the remote control switch to the position the code calls `RC_SW_N`.
6. Press `Z` to enter powered keyboard and mouse control, then `R` to switch to `Cust_ctrl`, where the arm follows the controller.
7. Move the controller slowly and check the direction and limits of each axis.
8. If communication fails, return to the zero-torque state, cut motor power, then check wiring, frame format and zero points.

## Where things are

| Path | What is there |
|---|---|
| [`ENG_ARM/`](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm/tree/main/ENG_ARM) | Arm firmware: forward and inverse kinematics, workspace limits, gravity compensation, cascaded PID, gripper and camera servo, automatic ore storage and retrieval |
| [`Chassis_DG/`](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm/tree/main/Chassis_DG) | Chassis firmware: four-wheel speed control, two leg actuators, leg kinematics, power limit, supercapacitor, referee system |
| [`CTRL_H7/`](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm/tree/main/CTRL_H7) | Custom controller firmware: joint encoder reading, zero recording, angle normalization, CRC and serial sending |
| `ENG_ARM/MDK-ARM/User/APP/` | Arm state machine, kinematics, PID and task control; the other two projects use the same layout |
| `ENG_ARM/MDK-ARM/User/Device/` | Drivers for motors, remote control and sensors |
| `ENG_ARM/MDK-ARM/User/Bsp/` | Board support code for FDCAN and UART |
| `ENG_ARM/Core/` | CubeMX startup code, peripheral setup and FreeRTOS tasks |
| [`README.md`](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm/blob/main/README.md) | Architecture diagram, communication links, key bindings and safety states (Chinese) |
| [`images/`](https://github.com/flachwelshans-glitch/Open-Source-Control-Algorithms-for-a-RoboMaster-6-DOF-Robotic-Arm/tree/main/images) | Image folder |

## Good to know

- Controller to arm link: 39-byte frame about every 30 ms, header `0xA5`, command `0x0302`, CRC8 and CRC16, 7 angle fields. The `pitch3` field is reserved and currently unused.
- Arm to chassis uses FDCAN1 IDs `0x031` and `0x032` for remote control data, arm state and some joint angles. The chassis returns leg motor online status on `0x404` as a safety interlock for the arm.
- The code goes to zero torque when remote control data is lost, the switch is at `RC_SW_S`, or a key motor drops offline. The arm also leaves custom controller mode when controller data times out.
- Switch position `RC_SW_N` allows keyboard, mouse and custom controller; `RC_SW_C` selects remote control. A joint target of `0` from the custom controller means hold the current position, not move to zero.
- Drive keys: `W`/`S` move in X, `A`/`D` move in Y, `Q`/`E` rotate, `Ctrl` is slow, `Shift` is fast. `Z` switches the arm between zero torque and keyboard and mouse control.
- Arm keys: `F` toggles the gripper, `G` cycles normal, bent-arm and extended-arm step climbing. `C` opens a menu where `Q`/`E` store ore on the left/right and `A`/`D` retrieve it from the left/right.
- Not in the README: build and flash steps, board schematics, CAD, a motor list per joint, arm dimensions, payload, accuracy and measured performance.
- The README warns that motor directions and coordinate frames may change with the mechanical design. It does not say where to set link dimensions, joint limits or PID values for another robot.
- MIT license. The repository was created and last changed on 2026-08-30, so it has no visible maintenance history. The README gives contact details for the author.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
