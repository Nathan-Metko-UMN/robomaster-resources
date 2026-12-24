# Wheel-legged biped robot: LQR/VMC theory, Simulink models and C board firmware

<!-- source: https://github.com/FIyChan/wheel-legged-biped-robot -->
<!-- section: embedded/balance-control -->
<!-- about: LQR/VMC derivations, Simulink models, leg-length optimization and C board firmware for a wheel-legged balancing robot; leg control is untested on hardware and no robot CAD is included. -->

Learning material for a two-wheeled, wheel-legged self-balancing robot by GitHub user FIyChan (team not stated): PDF derivations, MATLAB/Simulink models, leg-length optimization and a Keil firmware project. Only wheeled motion was tuned on the prototype; leg control was never tested on it.

[Repository](https://github.com/FIyChan/wheel-legged-biped-robot) · C · license: MIT (third-party manuals and examples excluded) · last change 2026-11-10

## What you need

- RoboMaster Development Board C (STM32F407IGHx, 168 MHz)
- HT-03 joint motors with their FOC driver boards
- Wheel hub motors on CAN, torque controlled (model not stated)
- DBUS remote control receiver
- ST-Link or J-Link programmer
- Keil MDK 5.x with ARM Compiler 5 or 6 and the STM32F4xx device pack
- MATLAB R2020b or later with Simulink
- MATLAB Optimization Toolbox (leg-length optimization only)

## Build and run

1. Simulation, no hardware needed: run `two_wheel_model.m` in MATLAB to get the linearized model and the LQR gains.
2. Open `two_wheel_model_control.slx` in the same folder to see the closed-loop response.
3. Compare with the leg approach in `vmc.slx` and the fixed-torque leg swing script `v_angle_FixedTorque.m`.
4. Firmware: install Keil MDK 5.x and the STM32F4xx device pack, then open `chassis_task.uvprojx` in the `MDK-ARM` folder of `chassis_task`.
5. Check that the target device is STM32F407IGHx, run `Rebuild`, and download with ST-Link or J-Link.
6. Before power-on, check the wiring against the supplied diagrams and confirm that the CAN motor IDs match your motors.
7. For the first test, lift the chassis off the ground, limit output torque and keep an emergency stop within reach.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/FIyChan/wheel-legged-biped-robot/blob/main/README.md) | Overview, folder tree, setup steps and known limits (Chinese) |
| Theory folder (Chinese name), LQR subfolder | `two_wheel_model.m`, `two_wheel_model_control.slx` and a PDF on the simplified two-wheel inverted pendulum |
| Theory folder, VMC subfolder | `jacobi.m`, `vmc.slx` and a PDF: virtual spring-damper leg control mapped to joint torques |
| Theory folder, dynamics subfolder | `v_angle_FixedTorque.m` and a PDF with the Lagrangian derivation |
| Theory folder, leg-length subfolder | `optimization.m`, `y_angle.m`, an XLS table of design dimensions and a PDF |
| Embedded folder (Chinese name), code subfolder, chassis_task/ | Keil MDK firmware project with FreeRTOS |
| `chassis_task/application/` | Tasks for chassis, gimbal, joint motors, INS, remote control and detection |
| `chassis_task/components/` | AHRS and DSP algorithms, PID controllers and device drivers |
| Embedded folder, C board subfolder | Development Board C hardware manuals and official examples |
| Embedded folder, joint motor subfolder | HT-03 manual, mechanical drawings, examples and low-level FOC firmware |
| Embedded folder, wiring diagram subfolder | Wiring for the balancing infantry, chassis and remote control system |
| Embedded folder, flowchart subfolder | Flowcharts for the main program, attitude estimation, chassis control and joint motor control |

## Good to know

- The VMC leg control was not verified on the physical prototype. The README says the pandemic limited testing to wheeled motion.
- The author says wheeled control is not optimal and still needs tuning, and calls the project incomplete and for reference only. The README gives no measured results.
- No robot CAD is included: the assembly, SolidWorks parts, DXF/STL/PDF drawings and test videos are all left out. Only a table of design dimensions and HT-03 motor drawings are provided.
- The firmware is a modified copy of RoboMaster's official C board example `17.chassis_task`, so comparing the two should show what the author changed.
- Joint and wheel motors both run in torque mode over CAN, so wrong parameters can cause violent motion.
- The mechanical layout and leg linkage draw on the open-source ARX-4 model. The wheel hub connection follows a design from team ACE of Dongguan University of Technology.
- The README does not explain how to move the LQR gains from MATLAB into the firmware, and does not list the robot's mass or the wheel motor model.
- The author's work is MIT licensed. Bundled third-party material (RoboMaster examples and manuals, HT-03 files and firmware, papers, rule documents) keeps its original terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
