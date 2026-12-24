# RM2024 wheel-legged infantry chassis firmware and MATLAB model, Reborn (USTB)

<!-- source: https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis -->
<!-- section: embedded/balance-control -->
<!-- about: STM32F446 C++ chassis firmware and MATLAB model for Reborn's 2024 wheel-legged infantry, with LQR, VMC, Kalman speed fusion and jumping. -->

Chassis control firmware and MATLAB modeling for the wheel-legged balancing infantry of team Reborn, University of Science and Technology Beijing, season 2024. It covers balance, forward motion, speed estimation and jumping. The README describes it as part of the chassis code, not the whole robot.

[Repository](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis) · C · Reborn (University of Science and Technology Beijing) · 2024 · license: not stated · last change 2025-09-11 · **[Code tour](../code-tours/jerrygong0911-rm2024-reborn-legwheel-chassis.md)**

## What you need

- Damiao MC01 board (STM32F446, onboard RS-485); the authors suggest the Damiao H7 board if you can get it
- BMI088 IMU
- 4 x Unitree A1 motors for the hip joints
- 2 x LK MF9025-16T wheel hub motors
- STM32CubeMX, CMake, GCC and OpenOCD (no versions given)
- VS Code as the editor
- MATLAB for the model (version and toolboxes not stated)

## Where things are

| Path | What is there |
|---|---|
| `user/algorithm` | Algorithms for the wheel-legged chassis, including LQR, VMC and CRC checks |
| `user/application` | Top-level tasks and their task functions |
| `user/modules` | Device drivers, including Unitree A1 motor, BMI088 and referee system |
| `user/bsp` | Wrappers around the STM32 HAL library |
| [`k_calc/`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/tree/main/k_calc) | Not described in the README; the name suggests the MATLAB gain calculation |
| [`EC_DM_Board.ioc`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/main/EC_DM_Board.ioc) | STM32CubeMX project with the board configuration |
| [`CMakeLists.txt`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/main/CMakeLists.txt) | CMake build definition |
| [`STM32F446RCTX_FLASH.ld`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/main/STM32F446RCTX_FLASH.ld) | Linker script for running from flash |
| [`DM_Board.jflash`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/main/DM_Board.jflash) | J-Flash project file, by its extension |
| [`Core/`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/tree/main/Core) | CubeMX project code folder; the team's own code is mainly in user/ |

## Good to know

- The README names the toolchain but gives no build, flash, wiring, calibration or tuning steps. Expect to work these out from the project files.
- A linear Kalman filter fuses speed estimates to keep the robot stable on rough terrain. It works alongside a balance controller and a forward motion controller.
- The authors report that motor communication, control, board-to-board communication and referee system tasks all run at 1 kHz.
- Unitree A1 communication uses half-duplex serial with DMA in both directions through HAL callbacks. The reported task time is 0.32 ms. The authors say this works on the Damiao MC01 and Unitree's control board.
- The user/ code is mainly object-oriented C++, although GitHub lists C as the main language. The project structure draws on the open-source embedded framework of Hunan University's Yuelu team.
- Another robot will likely need new model parameters and controller gains, plus new drivers if the motors differ. The README does not list which values to change.
- For known weaknesses and improvement ideas, the README only points to the wheel-legged section of a forum article: https://bbs.robomaster.com/wiki/91166/22843
- No license is stated, so ask the authors about reuse terms. The top level shows no CAD or schematic folder, and the README mentions only MATLAB modeling and embedded code.
- Listed references include the Ascento jumping robot paper (ICRA 2019) and Shanghai Jiao Tong University's RM2023 balancing infantry control release.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
