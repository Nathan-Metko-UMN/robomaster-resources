# RM2027-Heavy: step-climbing chassis firmware and simulation (team not known, season 2027)

<!-- source: https://github.com/czself/RM2027-Heavy -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 firmware and offline simulation for a 2027 chassis with mecanum wheels, front tracks and rear legs; loaded step climbing is not yet proven on the real robot. -->

C firmware for a RoboMaster 2027 "heavy" chassis with four mecanum wheels, two front tracks and two rear legs, run by one STM32F407 board, plus offline step-climb simulation. Published by GitHub user czself. Low-speed wheel tests are done; loaded step climbing is not proven on the real robot.

[Repository](https://github.com/czself/RM2027-Heavy) · C · 2027 · license: Apache-2.0 · last change 2026-12-21

## What you need

- STM32F407 C board (linker file is for STM32F407IGHx)
- Eight motors on CAN1: 4 mecanum wheels, 2 front tracks, 2 rear legs; Damiao motors are mentioned, full model list not in README
- ET08 remote control
- DAP debug probe for the keyboard and mouse builds
- BMI088 IMU for the heading-hold builds
- PlatformIO Core for firmware builds
- CMake 3.16 or later, a C11 compiler and Python 3 for offline simulation
- FreeRTOS Kernel V10.3.1 (included in `third_party/`)
- Optional: MuJoCo in Python for the simulated trial of three rounds up and down a step

## Build and run

1. Build the simulation from the repository root (no hardware contacted): `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j 2`.
2. Run the tests: `ctest --test-dir build --output-on-failure`.
3. Simulate flat driving with `./build/yz_sim drive`, and a 200 mm step with `./build/yz_sim --cascade step 200 build/axes.csv`.
4. Plot speed and angle error for all eight motors: `python3 -B review/precision_view.py build/axes.csv build/axes.html`, then open the HTML file.
5. Drive the simulated robot: build target `yz_keys`, run `python3 -B YZ_Chassis/tools/keyboard.py`, press T to unlock, wait for the flat-driving state, then hold Space with WASD and Q/E. Esc shuts down.
6. Read the wiring section in `YZ_Chassis/README.md` and the calibration table `YZ_Chassis/board/yz_calibration.h` before using hardware.
7. Build four-wheel ET08 firmware: `pio run -e cboard_yz_standalone -j 2`. For the FreeRTOS version with IMU heading control: `pio run -e cboard_yz_rtos`.
8. Build and check the locked 200 mm step trial kit offline: `python3 -B YZ_Chassis/tools/step200/build_kit.py build/step200-kit`.

## Where things are

| Path | What is there |
|---|---|
| `YZ_Chassis/README.md` | Wiring, build, keyboard and remote operation, verification |
| `YZ_Chassis/RTOS.md` | FreeRTOS scheduling and tuning guide for R5 |
| `YZ_Chassis/IMU.md` | R4 heading hold with the BMI088 |
| `YZ_Chassis/board/yz_calibration.h` | Calibration table |
| `YZ_Chassis/yz_cascade.c` | Encoder unwrapping and per-axis angle and speed control |
| `YZ_Chassis/yz_geometry.c` | Four-bar linkage geometry of the rear legs |
| `YZ_Chassis/yz_chassis.c` | Mecanum wheel control |
| `YZ_Chassis/motion/` | Remote input (`yz_radio.c`) and step-climb control (`yz_motion.c`) |
| `YZ_Chassis/board/yz_main.c` | Main loop for all targets except R5 |
| `YZ_Chassis/sim/` | Offline simulation; regression tests are in `YZ_Chassis/tests/` |
| `YZ_Chassis/tools/step200/README.md` | Staged 200 mm step trial kit for the real robot |
| [`review/`](https://github.com/czself/RM2027-Heavy/tree/main/review) | Step-climb review notes and motor accuracy comparison tools |

## Good to know

- Tested on the real robot: static check of all eight motors, short low-speed wheel runs (forward, back, turn left and right), each track in both directions, short retraction of each rear leg, and the SA switch cancelling keyboard control.
- Not yet accepted on the robot: the new cascade control, leg extension, two-leg synchronization, emergency stop under power, and step climbing. R4 (IMU) and R5 (FreeRTOS) had not been flashed to a board.
- Simulation covers 100, 150 and 200 mm steps, but the real-robot step trial accepts only 200 mm.
- The default build, `cboard_yz_chassis`, only listens on CAN and prints diagnostics on USART1. The full-robot targets also stay silent with the current calibration, because three verification switches are set to 0.
- `cboard_yz_standalone` disables the tracks, legs and step climbing. It limits motor current but does not estimate power, so it is not a solution for the referee power limit.
- Shutdown or a fault that disables the motors removes active leg support, so the robot can drop. Support it during tests.
- During a climb the operator must confirm twice, with the robot stopped: guide wheels carrying load, and rear wheels on top. With wheel slip, motor feedback alone cannot prove a wheel has cleared the edge.
- For another robot, expect to redo the calibration table and the rear-leg linkage geometry. The README shows no CAD, parts list or mechanical drawings.
- Repository license is Apache-2.0; FreeRTOS is MIT, and CMSIS and the STM32F4 HAL keep their own licenses. The base project and reused modules come from `CZY-06/RM2027`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
