# Code tour: PinyCore: firmware for wheel-legged infantry, SCNU-PIONEER code, RMUC 2026

<!-- source: https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry -->
<!-- section: embedded/balance-control -->
<!-- about: C++ and FreeRTOS firmware for a two-board wheel-legged infantry (RMUC 2026): balancing chassis, gimbal, shooter, auto-aim link, referee data and operator UI. -->

C++ firmware on FreeRTOS for a wheel-legged infantry: a gimbal board (master) and a chassis board (slave) linked by CAN. The robot modules need three CAN buses, so they fit the STM32H723 port. Most driving functions are marked done; power and heat limits are not.

[Repository](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry) · 2026 · license: not stated · commit `17575c8` of 2026-12-22 · [README notes](../repos/minhyuin-2026rmuc-zzwheellegged-no1-infantry.md)

## How it runs

1. `Src/Common/Soc/stm32h723/hal/Core/Src/main.c` sets up clocks, FDCAN1 to 3, UARTs, SPI, timers and USB, then calls `initPinyCore()`. The body of that function is not in the source shown.
2. `Src/App/AppManager.cpp`: `initApp()` creates the modules. `TARGET_MASTER` builds gimbal and friction wheels; `TARGET_SLAVE` builds chassis, feeder wheel and UI. Without `APP_USE_COMM`, one board builds all four; the UI still needs `TARGET_SLAVE`.
3. `AppManager::task()` in `Src/App/AppManager.cpp` runs every scheduled callback in order, then `vTaskDelay(1)`. All robot modules share this one task (`AppTask`, priority `HIGH1`).
4. `Src/System/Cmd/Handler/` turns remote control, referee and RTT input into queue messages on `MsgBus_s`. `RefereeHandler.cpp` parses referee data and fills `refereeQueue`.
5. `Src/App/RobotModules/Gimbal/Actuators/Standard/Standard.cpp`: `update()` reads the gimbal, chassis and feeder queues, and prepares chassis, shooter and gimbal-state packets for the chassis board on `HCAN3`.
6. `Src/App/RobotModules/Gimbal/Vision/Vision.cpp` exchanges auto-aim packets with the onboard computer over USB. It sends attitude, target color, task mode and muzzle speed, and receives yaw and pitch targets plus a fire flag.
7. `Src/App/RobotModules/Chassis/Actuators/Bipedal/Bipedal.cpp`: `update()` copies the CAN command into `msg`, updates leg state, floating detection, roll offset and supercapacitors, sends referee data to the gimbal, then runs the state machine.
8. `Src/App/RobotModules/Chassis/Actuators/Bipedal/Balance.cpp`: `bal()` multiplies state error by leg-length-dependent gains to get wheel torque (`setTw`) and hip torque (`setTp`). With `STController`, PIDs set hip torque. `noBal()` only drives wheel speed.
9. `Src/App/RobotModules/ArmorLoader/Actuators/Dial/Dial.cpp` turns the feeder wheel. With the referee extension on, it fires only if barrel heat margin is above 15 and the friction wheels report `running`.
10. `Src/Common/Extensions/Motor/Core/MotorManager.cpp`: `MotorTask` calls `update()` on every registered motor at 1000 Hz, one priority level above `AppTask`.

## Read in this order

| File | What is there |
|---|---|
| [`Src/App/AppManager.cpp`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/AppManager.cpp) | Start here: which modules exist on which board, and the order they run in |
| [`Src/Common/Soc/stm32h723/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/Common/Soc/stm32h723) | STM32H723 port: CubeMX code, pins, three FDCAN buses. `Src/Common/Soc/stm32f407/` is the STM32F407 port with two CAN buses |
| [`Src/System/Cmd/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/System/Cmd) | Input handling: `RcMsgHandler`, `RefereeHandler`, `RttMsgHandler` and the message bus |
| [`Src/System/Comm/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/System/Comm) | Folder for communication between the boards (6 files, contents not shown) |
| [`Src/App/RobotModules/Gimbal/Actuators/Standard/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Gimbal/Actuators/Standard) | Two-axis gimbal: `Standard.cpp` for control, `State/` for `RUN`, `AUTO`, `U_TURN`, `LAUNCH` and `STOP` |
| [`Src/App/RobotModules/Gimbal/Vision/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Gimbal/Vision) | USB link to auto-aim. `VisionPacketImpl.hpp` defines both packets byte by byte |
| [`Src/App/RobotModules/Chassis/Actuators/Bipedal/Bipedal.hpp`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Chassis/Actuators/Bipedal/Bipedal.hpp) | Chassis sizes, speed limits, calibration angles, PID gains and the documented control API |
| [`Src/App/RobotModules/Chassis/Actuators/Bipedal/Bipedal.cpp`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Chassis/Actuators/Bipedal/Bipedal.cpp) | Chassis motor setup, CAN packets, main `update()` and UI data |
| [`Src/App/RobotModules/Chassis/Actuators/Bipedal/Balance.cpp`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Chassis/Actuators/Bipedal/Balance.cpp) | Balance laws for three models: `WBRController` (10 states), `WLController` (6) and `STController` (4) |
| [`Src/App/RobotModules/Chassis/Actuators/Bipedal/State/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Chassis/Actuators/Bipedal/State) | 13 state files, including launch, stand, rescue, tank, turn, spin, climb and jump. Only `LaunchState.hpp` is shown |
| [`Src/App/RobotModules/Chassis/Actuators/Bipedal/FiveRod/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/Chassis/Actuators/Bipedal/FiveRod) | Leg model (`WheelLegged/`) and `Controller/` folder (contents not shown) |
| [`Src/App/RobotModules/ArmorBooster/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/ArmorBooster) | Friction wheels, despite the name: `DualFric` (two DM3519) or `TripFric` (three M2006) |
| [`Src/App/RobotModules/ArmorLoader/Actuators/Dial/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/RobotModules/ArmorLoader/Actuators/Dial) | Feeder wheel: automatic, single shot, jam and stop states, plus barrel heat estimate |
| [`Src/Common/Extensions/Referee/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/Common/Extensions/Referee) | Referee system receiver, transmitter and message structs. `Referee.hpp` is dated 2026/3/3 |
| [`Src/App/UI/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/App/UI) | Operator screen graphics, sent by priority. `UIApp.cpp` fills in live robot data |
| [`Src/Common/Extensions/Motor/Core/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/17575c8eff05e84b6777cc461656b795ace329a6/Src/Common/Extensions/Motor/Core) | Common motor interface and drivers for DAMIAO, DJI, LK, MAITA and Unitree motors |

## To run it on your robot

- Build options: run the `menuconfig` target or pass `-DCONFIG_NAME=yourconfig` to choose settings. `AppManager.cpp` takes module types from macros such as `CHASSIS_TYPE`, `GIMBAL_TYPE` and `ARMORBOOSTER_TYPE`.
- Chassis motors in `Bipedal.cpp`: four DM8009 hips on `HCAN2` (`offsetId` 1 to 4), two M3508 wheels on `HCAN1` (`offsetId` 5 and 6) with `XROLL_GEARBOX_RR`. Check every `isReverse` flag.
- Hip zero angles in `Bipedal.hpp`: replace `LF_HIP_CALIBRATED_ANG`, `LB_HIP_CALIBRATED_ANG`, `RF_HIP_CALIBRATED_ANG` and `RB_HIP_CALIBRATED_ANG` with values measured on your robot.
- Body data in `Bipedal.hpp`: `W_DIAMETER` 0.11704 m, `W_DISTANCE_HALF` 0.4611/2 m, `MASS_BODY` 23.584, `REAL_Q_OFFSET`, `EXPT_Q_OFFSET`, `EXPT_PHI_OFFSET`. Leg mass and minimum length come from `WheelLegged`.
- Balance gains come from `WBRController::gain`, `WLController::solve` and `STController::gain`, called in `Balance.cpp`. Recompute them for a different mass or leg; their source and any gain generator are not shown.
- Gimbal in `Standard.cpp` and `Standard.hpp`: DM4310 pitch on `HCAN1` (`offsetId` 2), DM4310 yaw on `HCAN3` (`offsetId` 1). Change `PITCH_LAUNCH_ANG`, `YAW_LAUNCH_ANG`, the reverse flags, `YAW_INERTIA` and `PITCH_FEEDFORWARD`.
- Shooter: set friction wheel IDs and `FAST_FRIC_RATE` in `DualFric.hpp/.cpp` or `TripFric.hpp/.cpp`. In `Dial.hpp`, set `BULLET_NUM_ROUND` (10), `OUTER_RR` and the jam limits `BLOCK_CURRENT` (2.3 A) and `BLOCK_SPEED_MIN` (0.3 rad/s).
- Supercapacitors in `Bipedal.hpp`: `hipCap_` (0x224/0x225) and `wheelCap_` (0x222/0x223) on `HCAN1`. If you turn off `EXTENSION_SUPERCAP`, move `refereeData` and `isAlive` out of that block in `Bipedal.cpp`, or it will not compile with the referee on.

## Worth reusing

- `Src/Common/Extensions/Referee/`: referee frame parser with CRC checks and 2026 message structs. Needs the UART and DMA wrappers, FreeRTOS event groups and `Crc.hpp`.
- `Src/App/UI/`: `UIClient` and `UIBuilder` queue referee graphics by priority and waiting time. Contains MIT-licensed code from Priority_UI (IsaacZH). Needs FreeRTOS and `UISender`.
- `Src/App/RobotModules/Chassis/PowerCtrl/PowerController.hpp`: motor power model, online parameter fit and torque limiting. Needs `RLS.hpp`, `IIR.hpp` and CMSIS-DSP.
- `Src/Utils/Mathematica/KF/EKF.hpp`: small extended Kalman filter template that takes model functions and Jacobians. Needs `KF.hpp` and the repository's matrix class.
- `Src/Common/Extensions/Motor/Utils/MotorCommonMacros.hpp`: angle wrap, shortest arc, arc clamp and unit conversion helpers. Uses only the standard library (C++20 `<numbers>`).
- `Src/Common/Kernel/Task.hpp`: small C++ base class for a FreeRTOS task with static stack. Needs only FreeRTOS.

## Watch out

- `calcPitchTorq()` in `Standard.cpp` returns a float but its only `return` is commented out. `ctrlPitchAuto()` sends that undefined value to the pitch motor. Write this function before using auto-aim pitch.
- `DualFric.cpp` uses `curVel_` and `velFltr_`, but neither `DualFric.hpp` nor its base class declares them, so `DualFric` should not compile as shown. `TripFric.hpp` does declare them.
- `DualFric` sends its state on `HCAN1`, but `Dial.cpp` listens for it on `HCAN3`, as `TripFric` uses. If `running` never arrives, the feeder wheel will not fire with the referee extension on. Check your wiring.
- Lost remote: `Standard::update()` stops the gimbal, chassis and feeder wheel after more than 1200 loops without a message. `DualFric` and `TripFric` show no such timeout, and `Bipedal::update()` shows none for a lost board link.
- The README lists heat limiting as unfinished, yet `Dial.cpp` has a heat check. It works only with `EXTENSION_REFEREE`; without it, the rate is 15 projectiles/s times `shootFreqRatio` with no heat limit. Chassis power limiting is also unfinished.
- Two definitions of `isPlay`: `RefereeHandler.cpp` tests `gameType == 0x01`, while `Bipedal.cpp` tests `gameProgress == 4`. Decide which one you need before relying on it.
- `LQR.hpp` stops when the norm of `P_` is tiny, not when `P_` stops changing, so it will normally run all 1000 iterations. Fix that test before solving gains on the robot.
- No license is stated for the repository. The first build downloads libraries from GitHub. This tour is based on 50 of 236 text files, so most chassis states, leg code and controllers were not checked.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
