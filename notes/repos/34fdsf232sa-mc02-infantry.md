# MC02-Infantry: wheel-legged balancing infantry firmware for two DM-MC02 boards

<!-- source: https://github.com/34fdsf232sa/MC02-Infantry -->
<!-- section: embedded/balance-control -->
<!-- about: Unfinished C++20 firmware for a wheel-legged balancing infantry on two DM-MC02 (STM32H723) boards, with a quantized RL balance policy running on the chip at 50 Hz. -->

C++20 firmware for a wheel-legged balancing infantry with one DM-MC02 board (STM32H723) in the chassis and one in the gimbal. It runs a reinforcement-learning (RL) balance policy on the chip at 50 Hz. Incomplete: the README directory list marks board support, drivers, framework and apps as to be built. Team not stated.

[Repository](https://github.com/34fdsf232sa/MC02-Infantry) · C · license: not stated · last change 2026-12-23

## What you need

- 2x DAMIAO DM-MC02 boards (STM32H723VGT6, 1,024 KiB flash), one for chassis and one for gimbal
- Chassis motors: 4x "Tiedan" joint motors (MIT-format frames), 2x M3508 with custom reduction and C620 ESCs
- Chassis other: BMI088 IMU, supercapacitor, ToF sensor, DJI referee system through the slip ring
- Gimbal motors: DM4310 for yaw and pitch, 2x M3508 friction wheels, feeder wheel motor undecided (M2006 or M3508)
- Gimbal other: Epson G354 IMU on a carrier board with hardware sync, USB CDC link to a NUC
- LibXR as a git submodule, pinned to commit 4e96701 (2026-09-14)
- CMake, a C++20 host compiler and GoogleTest for host tests; arm-none-eabi toolchain for Cortex-M7
- DS5 gamepad (its L1 button is used to enable the RL policy)

## Build and run

1. Clone with submodules: `git clone --recurse-submodules https://github.com/34fdsf232sa/MC02-Infantry.git`. If already cloned: `git submodule update --init`.
2. Run host unit tests: `cmake -S . -B build/host && cmake --build build/host -j && ctest --test-dir build/host`
3. Configure the cross build: `cmake -S . -B build/m7 -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi-cortex-m7.cmake -DCMAKE_BUILD_TYPE=Release`
4. Cross-compile: `cmake --build build/m7`
5. On the robot, open the USB CDC terminal and run `rl status`, then `rl bench 100`, to check inference time and output dimensions.
6. Run `rl diag 5` and move the robot by hand to check the signs of the four hip joints, both wheels and the BMI088.
7. With the robot lifted off the ground, run `rl scale 0.30`, then `rl mit imp`, and confirm it behaves safely.
8. Run `rl arm` and press L1 on the DS5 gamepad to enable, then raise the scale in steps to `1.0`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/34fdsf232sa/MC02-Infantry/blob/main/README.md) | Hardware split, build commands, RL deployment steps, sources and licenses (Chinese) |
| [`control/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/control) | Hardware-independent algorithms: five-bar leg VMC (marked done), plus observer, LQR, PID and AHRS |
| `control/include/control/full_actor_v4.hpp` | Interface of the default RL policy, `full_actor_v4` |
| `control/src/full_actor_v4_weights.cpp` | Weights of the default RL policy |
| [`tests/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/tests) | Unit tests that run on a PC with GoogleTest |
| [`cmake/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/cmake) | Cross-compile toolchain, including `arm-none-eabi-cortex-m7.cmake` |
| [`bsp/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/bsp) | Planned place for the CubeMX project `bsp/mc02`; README marks it to be built, contents not checked |
| [`drivers/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/drivers) | Planned motor and sensor protocol code, separate from the bus; README marks it to be built, contents not checked |
| [`rl`](https://github.com/34fdsf232sa/MC02-Infantry/blob/main/rl) | RL training side, which the README ties to `MC02-Infantry-RL`; contents not checked |
| [`third_party/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/third_party) | LibXR submodule (Apache-2.0) |
| [`tools/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/tools) | README plans MATLAB leg modeling and gain fitting here; marked to be built |
| [`docs/`](https://github.com/34fdsf232sa/MC02-Infantry/tree/main/docs) | Documentation folder; the README does not describe it |

## Good to know

- Status is unclear: the README marks BSP, drivers, framework and apps as to be built, yet gives on-robot RL commands. `framework/` and `apps/` are absent from the top level. Check `bsp/` and `drivers/` before planning to flash a board.
- No flashing steps, toolchain version, wiring, CAN IDs or mechanical files are given in the README. It says LibXR is not part of the build until the BSP project exists.
- The policy has about 271,000 parameters and 145 inputs. Weights and activations are quantized (W8A16) and run in plain C++20 with Cortex-M7 SIMD, using 277.18 KiB flash and about 4.6 KiB static buffers. ST Edge AI is not needed.
- Against the original FP32 ONNX model on 132 test samples, the quantized policy has a mean absolute error of 0.00185 and a maximum of 0.01397. The README gives no measured inference time.
- The policy is tuned to one robot: 6-DOF v4 model, 20 guide wheels, no gas spring (0 N), kp = 80.0, kd = 2.6, hip span 0.35, set nominal hip angles, and hip feedforward that scales with `dz`. A different leg design would likely need new training and parameters.
- The README reports 525.64 / 95.0% and steps = 87.5% for training checkpoint #960 but does not define these scores. It reports no results from a real robot.
- Safety design: every external input has a timeout, and a timed-out module goes to a safe state. For the chassis that means zero torque on joints and wheels. Control tasks run at a fixed period with no blocking delays in the send path.
- Bugs in the older F4 code, listed as not carried over: leg force used the inverse Jacobian, not its inverse transpose; VMC ignored its F0/Tp arguments; the board-link check was never called; eight `osDelay(1)` calls stretched the control period to about 10 ms.
- No license is stated for this repository, so reuse terms are unknown. The README says code is copied only from MIT, BSD, Apache or ISC projects; the unlicensed QDU modules were used for ideas only.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
