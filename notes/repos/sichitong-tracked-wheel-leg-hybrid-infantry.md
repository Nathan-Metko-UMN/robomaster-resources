# Tracked Wheel-Leg Hybrid Infantry firmware (STM32F405), XMU RCS, 2026

<!-- source: https://github.com/SiChiTong/Tracked-Wheel-Leg-Hybrid-Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F405 FreeRTOS firmware for Xiamen University's 2026 infantry with Damiao folding legs, tracks and a mixed omni/mecanum chassis. -->

Embedded control firmware for Xiamen University RCS's 2026 infantry robot, which combines folding legs driven by Damiao motors with tracks for climbing steps. It covers chassis, gimbal, shooter, referee system and operator controls. The README gives no test results or completion status.

[Repository](https://github.com/SiChiTong/Tracked-Wheel-Leg-Hybrid-Infantry) · C++ · RCS (Xiamen University) · 2026 · license: not stated · last change 2026-05-13

## What you need

- Team-designed STM32F405 main controller board
- Two Damiao motors for the left and right knee joints
- DJI M3508, M2006 and M6020 motors (supported by the motor driver)
- Gyro on UART at 115200 baud
- Onboard computer for auto-aim on UART at 460800 baud
- RC receiver (DBUS), referee system and supercapacitor
- FreeRTOS
- Visual Studio 2022 with VisualGDB (recommended), or CLion / VSCode with CMake
- GNU Arm Embedded Toolchain; J-Link or DAP-Link probe with OpenOCD or J-Link GDB Server

## Build and run

1. Clone from the SiChiTong GitHub link. The clone URL in the README is a placeholder (`YourOrganization`) and will not work.
2. Check the UART and CAN pin mapping against your own STM32F405 board before building.
3. Open `FreeRTOS.sln` in Visual Studio 2022 with VisualGDB installed, and choose the `Debug` or `Release` configuration.
4. Run `Build` -> `Build Solution` and confirm there are no errors.
5. Connect a J-Link or DAP-Link to the board's SWD port, check the 24 V / 12 V supplies and the Damiao and DJI motor communication wiring, then power on.
6. Press F5 (`Start Debugging`) to flash. The program stops at `main`; press F5 again to run.

## Where things are

| Path | What is there |
|---|---|
| [`FreeRTOS.sln`](https://github.com/SiChiTong/Tracked-Wheel-Leg-Hybrid-Infantry/blob/master/FreeRTOS.sln) | Visual Studio solution, the entry point for building |
| [`STM32F405/`](https://github.com/SiChiTong/Tracked-Wheel-Leg-Hybrid-Infantry/tree/master/STM32F405) | Firmware folder; the README lists the files below by name, but their exact paths were not checked |
| `STM32F405.cpp` | `main()`, global objects, and motor PID values in the `can1_motor` and `can2_motor` arrays |
| `user/taskslist.cpp` | FreeRTOS tasks and their creation in `start_task()` |
| `user/control.cpp` | State machine, chassis and gimbal kinematics, limit protection |
| `user/Power_limit.cpp` | Chassis power limit algorithm |
| `user/judgement.cpp` | Referee system data structures and unpacking |
| `device/HTmotor.cpp` | Damiao motor driver with MIT, position and speed modes |
| `device/motor.cpp` | DJI M3508, M2006 and M6020 driver and feedback |
| `device/RC.cpp` | Remote control, keyboard and mouse decoding; key bindings in `RC::OnPC()` and `RC::OnRC()` |
| `device/xuc_can.cpp` | UART protocol to the vision computer, despite the file name |
| `basic/` | Low-level CAN, UART, timer and delay setup and callbacks |

## Good to know

- The chassis mixes omni and mecanum wheels in an asymmetric layout, so the inverse kinematics are specific to this robot. Another chassis needs that code in `control.cpp` rewritten.
- Feeder anti-jam: if the feeder wheel motor is overloaded for more than 1.5 s, it reverses for 2.1 s and then resumes firing.
- Vision and gyro use direct UART links instead of CAN, to leave CAN bandwidth for motor traffic.
- Control, CAN transmit and motor update tasks run every 2 ms, decoding every 1 ms, and referee UI drawing every 30 ms. A separate task enables the Damiao motors in stages and retries on error.
- Power limiting uses live referee system data to cap drive output before current commands are sent. No measured power data is given.
- Operator keys: Z / C raise and lower the legs, X switches between spinning and follow mode, and G changes the shooting state.
- Before moving the legs on different hardware, check the `DMmotor[0].setPos` and `DMmotor[1].setPos` limits in `RC::OnPC()` and `CONTROL::CHASSIS::Update()` to avoid mechanical collisions.
- The README links no CAD, board schematics, pin map, wiring diagram or vision code. It also gives no step height, speed or other test results.
- No license is stated. The README says the code is for technical exchange and the team's own knowledge handover, so ask the team before reusing it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
