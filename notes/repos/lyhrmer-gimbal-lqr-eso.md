# gimbal-lqr-eso: C11 yaw and pitch gimbal control library (LQR + ESO) for STM32

<!-- source: https://github.com/LYHrmer/gimbal-lqr-eso -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C11 LQR + ESO control library for yaw and pitch gimbals with GM6020 or DM4310 motors on STM32; the public core is tested only in software and simulation. -->

A control library, not full firmware, for RoboMaster yaw and pitch gimbal axes driven by GM6020 (current mode) or DM4310 (MIT mode). It combines dynamics feedforward, discrete LQR and a disturbance observer (ESO). The public C core is tested in software and simulation only. Author: LYHrmer; team not stated.

[Repository](https://github.com/LYHrmer/gimbal-lqr-eso) · Python · license: MIT · last change 2026-12-22

## What you need

- GM6020 with current mode confirmed enabled, or DM4310 in MIT mode
- STM32 firmware project of your own, in C or C++ (compile check done for Cortex-M4F)
- ARM toolchain for the STM32 target build
- Linux PC with a C compiler and math library for the host tests
- CMake 3.16 or newer
- Python for design tools and simulations (`requirements.txt`); not needed for the host tests

## Build and run

1. Clone: `git clone https://github.com/LYHrmer/gimbal-lqr-eso.git`, then `cd gimbal-lqr-eso`.
2. Build for the PC: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build --parallel`.
3. Test: `ctest --test-dir build --output-on-failure`. All 7 tests should pass; no motor or CAN device is needed.
4. Run the Python simulations with the commands in `docs/quickstart.md`; new results go to `build/`.
5. Check torque scale, timing and axis coordinates, then identify inertia, damping, friction and pitch gravity using the guide for your motor in `docs/`.
6. In your firmware CMake file, after the target is created, include `cmake/GimbalController.cmake` from your copy of the library.
7. Add `gimbal_add_to_target(your_firmware_target GM6020)`, or use `DM4310` as the second argument.
8. Connect feedback, real cycle time, torque output and stop requests as in `examples/stm32/gimbal_periodic.c`. Read `docs/prehardware_review.md` before powering motors.

## Where things are

| Path | What is there |
|---|---|
| `docs/quickstart.md` | Python setup, simulations for both motors, comparison with the original C code |
| `docs/firmware_porting.md` | Full porting order, custom gravity curve, mode switching |
| `docs/control_design.md` | Control structure and equations |
| `docs/system_identification.md` | Identification and tuning overview, with a synthetic yaw example |
| `include/yaw_controller.h` | Single-axis core API; code is in src/yaw_controller.c |
| `include/gimbal_controller.h` | Pitch layer: gravity, joint range and load history |
| `src/gm6020.c` | GM6020 current-mode protocol adapter |
| `src/dm_mit.c` | DM4310 MIT protocol adapter |
| `examples/stm32/` | Periodic call example and callback definitions |
| [`variants/`](https://github.com/LYHrmer/gimbal-lqr-eso/tree/main/variants) | Per-motor notes and simulation-only yaw and pitch parameters |
| `docs/validation_report.md` | Yaw results, their causes and weak cases |
| [`experimental/`](https://github.com/LYHrmer/gimbal-lqr-eso/tree/main/experimental) | Separate experiments: online RLS, PRBS-ISID identification, pitch ESO tuning |

## Good to know

- All sample parameters are marked `simulation_only`. Identify your own axes and tune again before using them on a robot.
- No hardware A/B report exists for the public C core. The README's hardware debug plots and GM6020 pitch confirmation (2026-10-07) come from separate downstream C++ firmware.
- Simulated yaw RMSE against the original C code: DM4310 6.90% lower; GM6020 33.68% lower when the original had no integral, but 4.00% higher when both used the same integral settings.
- Simulated pitch RMSE, same integral settings, gravity compensation on in the new code: DM4310 72.53% lower, GM6020 2.94% lower. Overall pitch acceptance is still `false` because the GM6020 development group failed, although CI passes.
- GM6020 yaw delay: joint tuning raised phase margin at 1 ms command delay from 44.84 to 53.38 degrees in analysis. With a light load and 10 ms delay it is only 6.04 degrees. Default settings were not changed.
- GM6020 uses current frames `0x1FE / 0x2FE`, not the older voltage frames `0x1FF / 0x2FF`. For DM4310, match PMAX, VMAX and TMAX to the motor; its one-to-four mode is not implemented.
- The first valid cycle outputs zero, and latched faults need an explicit reset. Zero torque does not hold pitch up. Do not compile with `-ffast-math`, `-ffinite-math-only` or `-Ofast`.
- Your firmware must supply tasks, modes and the only CAN sender. Coordination of large yaw, small yaw and pitch, automatic tuning and gain switching while running are not implemented.
- MIT license for the new code, docs and simulation data. The control idea credits LamdaDay/YAW_Auto_Controller (team Combat); that original source is downloaded by script and not relicensed here.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
