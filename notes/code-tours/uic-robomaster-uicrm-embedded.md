# Code tour: UICRM-Embedded: STM32 robot firmware and shared C++ library, UIC RoboMaster (BNBU)

<!-- source: https://github.com/UIC-RoboMaster/UICRM-Embedded -->
<!-- section: embedded/frameworks -->
<!-- about: STM32 FreeRTOS firmware from UIC RoboMaster: shared drivers and control library plus full programs for several robots and a projectile purchase button box. -->

FreeRTOS firmware in C++ for DJI Type A/C, Damiao MC01/MC02 and small STM32F1/F3 boards. One shared library (`boards/`) serves the programs `Ares`, `Cakey`, `DGStandard`, `Hero`, `Neo` and `BulletExchanger`. This tour saw 35 of 251 text files; library sources were not among them.

[Repository](https://github.com/UIC-RoboMaster/UICRM-Embedded) · Navigator (Beijing Normal-Hong Kong Baptist University) · license: GPL-3.0 · commit `f57b5cc` of 2026-12-11

## How it runs

1. Boot: `boards/base/<board>/Core/Src/main.c` sets the clock, runs the CubeMX `MX_*_Init` calls and starts FreeRTOS. Robot code fills three hooks: `RM_RTOS_Init`, `RM_RTOS_Threads_Init` and `RM_RTOS_Default_Task`.
2. `programs/Cakey/src/main.cpp`: `RM_RTOS_Init` creates every object in order, from CAN and IMU to chassis and UI. `RM_RTOS_Threads_Init` starts the buzzer, remote, gimbal, chassis, shooter and UI threads. The default task prints status every 50 ms.
3. `programs/Cakey/src/referee_task.cpp`: `referee` reads the referee system on `huart3`; `refereerc` reads the video link remote data on `huart2`. Other tasks read both objects directly, plus `dbus` for the normal remote.
4. `programs/Cakey/src/gimbal_task.cpp`: `gimbalTask` centers the gimbal for 1500 cycles of 1 ms, calls `ahrs->Cailbrate()`, then turns stick, mouse or `minipc->target_angle` into pitch and yaw targets. `UpdateIMU` or `Update` closes the loop.
5. `programs/Cakey/src/chassis_task.cpp`: `chassisTask` waits for IMU calibration, rotates stick or WASD speed from gimbal frame to chassis frame, adds follow or spinning rotation, smooths with `Ease`, then calls `SetSpeed`, `UpdatePower` and `Update`.
6. `programs/Cakey/src/shoot_task.cpp`: `shootTask` ramps two PWM friction wheels to output 900, then moves the M2006 feeder wheel by `2 * PI / 8` per step. It holds the feeder wheel when barrel heat is within 25 of the limit.
7. `programs/Cakey/src/ui_task.cpp`: `uiTask` draws mode, friction wheel state, firing rate, auto-aim and fault messages on the operator screen through `referee_uart`. Key V redraws everything; key C clears messages.
8. Two-board robots: `programs/Ares/gimbal/src/chassis_task.cpp` does the same speed math but sends it with `ChassisCanBridgeSender` from CAN bridge ID 0x51 to 0x52, registers 0x70 to 0x73.
9. `programs/Ares/chassis/src/main.cpp`: the chassis board registers callbacks for XY speed (0x70), turn (0x71), power limit (0x72) and current power (0x73). Every 10 ms it samples battery voltage and calls `chassis->Update()` for four M3508 motors.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/README.md) | Toolchain setup, build and flash steps, board list, and which programs are maintained or retired |
| [`programs/Cakey/src/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Cakey/src/main.cpp) | Best first read: single-board robot, commented init order, thread start and debug print loop |
| [`programs/Cakey/src/chassis_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Cakey/src/chassis_task.cpp) | Drive modes, frame rotation, wheel motor IDs and PID, supercapacitor setup, power limit input |
| [`programs/Cakey/src/gimbal_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Cakey/src/gimbal_task.cpp) | Gimbal start-up, IMU calibration, auto-aim input, GM6020 IDs and cascaded PID gains, `check_kill` |
| [`programs/Cakey/src/shoot_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Cakey/src/shoot_task.cpp) | PWM friction wheels, M2006 feeder wheel, jam callback, barrel heat check |
| [`programs/Cakey/src/ui_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Cakey/src/ui_task.cpp) | Operator screen drawing and fault messages |
| [`programs/Ares/gimbal/src/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Ares/gimbal/src) | Gimbal board of a two-board robot: `main.cpp`, `chassis_task.cpp` (CAN bridge sender), `imu_task.cpp` (Type C IMU pins, heater at 45 C) |
| [`programs/Ares/chassis/src/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Ares/chassis/src/main.cpp) | Chassis board: motors, CAN bridge callbacks, 10 ms loop; supercapacitor code commented out |
| [`programs/DGStandard/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/DGStandard) | Two-board robot with supercapacitor and mini PC; both `main.cpp` files seen |
| [`programs/Hero/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Hero) | Two-board hero: 19:1 wheel motors, supercapacitor on the bridge CAN bus |
| [`programs/Neo/gimbal/src/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded/blob/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/Neo/gimbal/src/main.cpp) | Gimbal board that also prints navigation targets from `minipc->robot_move` |
| [`programs/BulletExchanger/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/programs/BulletExchanger) | Button box that buys projectiles by sending key presses and mouse clicks; screen positions in `include/config.h` |
| boards/components/, boards/algorithm/, boards/drivers/ | Shared library: gimbal, chassis, shooter and referee UI; PID, AHRS, EKF and power limiting; motor, IMU, remote and supercapacitor drivers (contents not seen) |
| [`boards/platform/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/boards/platform) | HAL and RTOS wrappers for stm32f1, f3, f4 and h7 (contents not seen) |
| [`boards/base/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/boards/base) | CubeMX projects, one per board, with `main.c` and `FreeRTOSConfig.h` |
| [`examples/`](https://github.com/UIC-RoboMaster/UICRM-Embedded/tree/f57b5cc1c52f611bd3474a4e59491578fc2ea80e/examples) | Small tests per board: motor, IMU, referee, supercapacitor, chassis and more; use them to check wiring first |

## To run it on your robot

- Wheel motor IDs differ per robot. FL/FR/BL/BR: Cakey 0x201/0x202/0x203/0x204 on `can1` (`chassis_task.cpp`); Ares 0x202/0x201/0x204/0x203; DGStandard and Hero 0x202/0x201/0x203/0x204 (`chassis/src/main.cpp`).
- Wheel gear ratio: `SetTransmissionRatio(14)` on Cakey, Ares and DGStandard, 19 on Hero. Also set `SetMaxMotorSpeed` (`2 * PI * 7`, Hero `2 * PI * 8`) in the same files.
- Gimbal motors in `programs/Cakey/src/gimbal_task.cpp`: GM6020 pitch 0x208 (transmit 0x1FF) and yaw 0x209 (transmit 0x2FE), both on `can2`. Retune all four PID sets for your inertia.
- Gimbal zero offsets and travel limits come from `gimbal_init_data` (`yaw_offset_`, `pitch_offset_`, `pitch_max_`, `yaw_max_`). Its definition is not in the files shown; find it before powering the gimbal.
- Shooter in `programs/Cakey/src/shoot_task.cpp`: feeder wheel M2006 at 0x207 on `can2`, ratio 36, 8 steps per turn; friction wheels on `htim1` channels 1 and 4, 500 Hz, idle 400 us, run output 900.
- Two-board link: bridge IDs 0x51 (gimbal) and 0x52 (chassis), registers 0x70 to 0x73, must match in `gimbal/src/chassis_task.cpp` and `chassis/src/main.cpp`.
- Supercapacitor: CAN IDs 0x02e, 0x02f and 0x030, 24 V maximum, power total 100, charge 150, discharge 250. Set in Cakey `chassis_task.cpp` or the DGStandard and Hero `chassis/src/main.cpp`.
- Ports are per board: Cakey prints on `huart8`, referee on `huart3`, video link on `huart2`; Ares IMU pins are in `gimbal/src/imu_task.cpp`. Define `HAS_REFEREE`, or power is fixed at 100 W and the barrel heat check is left out.

## Worth reusing

- Chassis math in `programs/Cakey/src/chassis_task.cpp`: gimbal-frame driving, follow and spinning modes. Needs yaw motor angle, IMU yaw, `ConstrainedPID` and `Ease`.
- Gimbal-to-chassis CAN link: `ChassisCanBridgeSender` and `CanBridge`, as used in Ares. Needs `bsp::CAN` and `control::Chassis`.
- Jam handling in `programs/Cakey/src/shoot_task.cpp`: `jam_callback` backs the feeder wheel off by `2 * PI / 32`. Needs the `ErrorHandle` mode of `ConstrainedPID`.
- `programs/BulletExchanger/`: three-button projectile purchase box on an STM32F103. Needs `communication::Referee` and its `CUSTOM_CLIENT_DATA` message.
- Referee reader example in `examples/DJI_Board_TypeC_general/referee/main.cpp`: prints power, heat, muzzle speed and HP. Needs `bsp::UART` and `communication::Referee`.
- Background buzzer player in `programs/Ares/gimbal/src/buzzer_task.cpp`: `Buzzer_Sing` returns at once and a thread plays the song. Needs `driver::Buzzer`.

## Watch out

- Cakey `shootTask` waits with `while (ahrs->IsCailbrated())`, but its comment says it waits for IMU init and `chassisTask` uses `!`. The test looks inverted: it skips the wait, or blocks if calibration is already done.
- `chassis_task.cpp` in Cakey and Ares writes the chassis angle error into the global `pitch_diff`. In Cakey `gimbalTask` uses the same variable for its pitch command, so the two threads can overwrite each other.
- Cakey `ui_task.cpp` feeds `true` for all four wheel motors, so their offline warnings never fire. The IMU temperature flag is also fixed to `true`, so a false `IMU TEMP NOT SAFE` message likely shows once at start. The capacitor bar always gets 1.0.
- Cakey auto-aim checks `shoot_cmd` but not whether the mini PC link is alive, so the last target may stay in use after a lost link. Yaw from the mini PC is negated.
- Ares chassis comments out both the supercapacitor and `has_super_capacitor = false`. The value then depends on the default in `chassis_t`, which is not in the files shown.
- Hero `chassis/src/main.cpp` still has test code: every 10 ms loop prints `helloworld` and requests the Mario song again, so it likely repeats nonstop. A comment there warns that Damiao CAN ports are reversed compared with DJI boards.
- BulletExchanger clicks fixed screen positions such as (1160, 560). Recalibrate them in `include/config.h` for your screen. The 200 button is two clicks on the 100 position.
- Retired programs (`Sentry`, `Dart`, `Car3` and others) exist only in the `RMUL2026` release tag. The team code is GPL-3.0; ST and FreeRTOS files carry their own terms.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
