# Gimbal SMC Controller: portable C99 sliding mode gimbal control for GM6020 and DM4310

<!-- source: https://github.com/LYHrmer/gimbal-smc-controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C99 sliding mode gimbal controller for STM32 with GM6020 and DM4310 support and parameter identification tools, tested in simulation but not on a real robot. -->

A C99 library by GitHub user LYHrmer (team not stated) that computes joint torque for each gimbal axis with sliding mode control (SMC) and converts it to GM6020 or DM4310 commands. It also has tools to estimate inertia, damping, friction and pitch gravity. Tested in software and simulation only, not on a real robot.

[Repository](https://github.com/LYHrmer/gimbal-smc-controller) · C · license: MIT · last change 2026-09-10

## What you need

- STM32 main controller; the README gives priority to the RoboMaster Type C board and its official examples
- GM6020 motor in native current mode, or DM4310 motor in MIT mode with kp=kd=0
- Existing robot firmware that supplies targets, mode management, INS attitude data and CAN send/receive
- PC build: C99 compiler, CMake 3.16+ and a build tool
- Python 3.9+ for the model source check; the controller and online fitting do not need Python
- NumPy for the optional offline identification tests
- No HAL, RTOS, C++ or heap memory needed by the library

## Build and run

1. Clone: `git clone https://github.com/LYHrmer/gimbal-smc-controller.git`, then `cd gimbal-smc-controller`
2. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug`
3. Build: `cmake --build build --parallel`
4. Test without motors: `ctest --test-dir build --output-on-failure`. With Python installed, 13 tests should pass; 15 with the optional offline identification checks.
5. Port to the robot with `docs/STM32_PORT.md`, then set up motor frames with `docs/MOTOR_PROTOCOL.md`. Start from `include/gimbal_smc.h` and `examples/`.
6. If parameters are unknown, collect and calibrate data with `docs/GM6020_IDENTIFICATION.md` or `docs/DM4310_IDENTIFICATION.md`, then fit offline with `docs/IDENTIFICATION.md`.
7. For pitch, set gravity compensation, zero position, travel limits and braking margin with `docs/PITCH_TUNING.md`.

## Where things are

| Path | What is there |
|---|---|
| `docs/QUICKSTART.md` | First run, choice of interface, units and conventions |
| `include/gimbal_smc.h` | Main controller interface |
| `include/gimbal_motor.h` | GM6020 and DM4310 motor protocol interface |
| `include/gimbal_identification.h` | Online gimbal parameter identification interface |
| [`examples/`](https://github.com/LYHrmer/gimbal-smc-controller/tree/main/examples) | Integration examples |
| `docs/STM32_PORT.md` | Adding the library to existing STM32 gimbal firmware, for manual aim and auto-aim |
| `docs/MOTOR_PROTOCOL.md` | CAN groups, motor modes, ranges, IDs and feedback |
| `docs/CONTROL_DESIGN.md` | Controller design and parameters |
| `docs/PITCH_TUNING.md` | Pitch gravity, travel limits and tuning |
| `docs/IDENTIFICATION.md` | Offline fitting of inertia, damping, friction and gravity |
| `docs/VALIDATION.md` | Test results, conditions and what is not covered |
| `docs/PROJECT_STRUCTURE.md` | Folders, dependencies, build options and which source files to add |

## Good to know

- No real robot validation yet. The README says its results do not show real accuracy, full firmware compatibility or worst-case execution time on the MCU.
- Reported software results: 576 open-source model combinations and 20 pitch scenarios pass in closed-loop simulation. Six static libraries compile for Cortex-M4F hard-float.
- GM6020 current commands use CAN IDs `0x1FE/0x2FE`; the old voltage groups are `0x1FF/0x2FF`. The old official `CAN_cmd_gimbal()` cannot take current commands unchanged. Voltage mode gets raw frame packing only.
- The default is a linear sliding surface with an optional regularized terminal term. Torque limits, torque rate limits, speed filtering and data validity checks are included.
- Units are rad, rad/s, rad/s^2 and N·m at the joint. Angular velocity must be the derivative of the controlled angle in the same frame.
- The reference generator limits speed and acceleration but may still overshoot. For multi-turn yaw, set `wrap_angle=false` in both controller and generator; your code tracks the turn count.
- Identification, offline or online (RLS), needs a fixed base, fixed configuration and synchronized, calibrated joint torque feedback. It gives candidate parameters to verify, not control gains. Online `ready` only means enough data; your code must adopt the values.
- Three-axis and folding double-pitch gimbals can reuse the single-axis module, but target allocation, the folding state machine and linked-axis validation do not exist yet.
- New code is MIT. Archived third-party models keep BSD-3-Clause or Apache-2.0 terms. The method draws on Fudan University's open-source SMC project, `xinruilee04/smc_controller`, with an independent C implementation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
