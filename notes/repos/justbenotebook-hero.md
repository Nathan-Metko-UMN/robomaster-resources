# HERO: hero robot firmware, RobotPilots (Shenzhen University), RM2021

<!-- source: https://github.com/JustBeNotebook/HERO -->
<!-- section: embedded/robot-code -->
<!-- about: RM2021 hero firmware from RobotPilots (Shenzhen University) for STM32F407 gimbal and chassis controllers, with low-compute auto-aim prediction against spinning robots. -->

C firmware for the RoboMaster 2021 hero of team RobotPilots, Shenzhen University. It has two Keil projects, one for the gimbal main controller and one for the chassis main controller, plus an auto-aim routine for spinning targets. Vision code and the supercapacitor board's firmware are not included.

[Repository](https://github.com/JustBeNotebook/HERO) · C · RobotPilots (Shenzhen University) · 2021 · license: Non-commercial, technical exchange only · last change 2021-09-02

## What you need

- STM32F407 main controllers, one for the gimbal and one for the chassis (chassis project has an STM32F407VE debug config)
- Keil 5 on Windows 10
- J-Link debug probe for flashing
- Referee system and a supercapacitor control board, both linked through the chassis controller
- DR16 remote control receiver (driver in the chassis project)
- IMU: the chassis project has BMI270 and MPU6050 drivers; the README does not say which is fitted
- Separate onboard computer for auto-aim detection; model not stated

## Build and run

1. Chassis controller (`HERO_slaver_V1`, matched by its referee and supercapacitor code; the README does not name the folders): open `HERO_slaver_V1/hero_slaver/USER/LED.uvprojx` in Keil 5 and build.
2. Gimbal controller: open the Keil project under `hero_master_V2/rp_hero_hal_v1/` and build. Its exact project file name is not in the file list we read.
3. Flash each build to its own STM32F407 board with a J-Link.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JustBeNotebook/HERO/blob/main/README.md) | Overview, spinning-target algorithm with plots, folder guide, system and data flow diagrams (Chinese) |
| [`hero_master_V2/rp_hero_hal_v1/`](https://github.com/JustBeNotebook/HERO/tree/main/hero_master_V2/rp_hero_hal_v1) | Project with CubeMX files; by its name and contents, the gimbal controller |
| [`hero_master_V2/rp_hero_hal_v1/Application/AlgorithmLayer/predict.c`](https://github.com/JustBeNotebook/HERO/blob/main/hero_master_V2/rp_hero_hal_v1/Application/AlgorithmLayer/predict.c) | By name, the auto-aim prediction code; start here for the spinning-target logic |
| [`hero_master_V2/rp_hero_hal_v1/Application/AlgorithmLayer/`](https://github.com/JustBeNotebook/HERO/tree/main/hero_master_V2/rp_hero_hal_v1/Application/AlgorithmLayer) | PID, CRC, filters, Kalman filters and math helpers |
| [`HERO_slaver_V1/hero_slaver/USER/`](https://github.com/JustBeNotebook/HERO/tree/main/HERO_slaver_V1/hero_slaver/USER) | Chassis controller Keil project `LED.uvprojx` and `main.c` |
| [`HERO_slaver_V1/hero_slaver/SYSTEM/task/task.c`](https://github.com/JustBeNotebook/HERO/blob/main/HERO_slaver_V1/hero_slaver/SYSTEM/task/task.c) | Task code of the chassis project |
| [`HERO_slaver_V1/hero_slaver/HARDWARE/chassis/chassis.c`](https://github.com/JustBeNotebook/HERO/blob/main/HERO_slaver_V1/hero_slaver/HARDWARE/chassis/chassis.c) | Chassis control |
| [`HERO_slaver_V1/hero_slaver/HARDWARE/super_cap/supercap.c`](https://github.com/JustBeNotebook/HERO/blob/main/HERO_slaver_V1/hero_slaver/HARDWARE/super_cap/supercap.c) | Supercapacitor board interface |
| [`HERO_slaver_V1/hero_slaver/HARDWARE/my_judge/`](https://github.com/JustBeNotebook/HERO/tree/main/HERO_slaver_V1/hero_slaver/HARDWARE/my_judge) | Referee system code, including operator client display files |
| [`HERO_slaver_V1/hero_slaver/HARDWARE/CAN/CAN.c`](https://github.com/JustBeNotebook/HERO/blob/main/HERO_slaver_V1/hero_slaver/HARDWARE/CAN/CAN.c) | CAN bus driver |
| [`picture/`](https://github.com/JustBeNotebook/HERO/tree/main/picture) | Images, probably those used in the README |
| Top-level items with Chinese names | A folder of 2 files showing the anti-spin effect, and three XMind maps: hero overview, data flow, software layers |

## Good to know

- The gimbal controller runs the whole robot's logic and processes auto-aim data. The chassis controller relays between the referee system, the supercapacitor board and the gimbal controller.
- Spinning problem: a straight-line motion model predicts past the edge of a spinning robot, so few projectiles hit a plate.
- Method: add the relative target angle to the gyro angle to get an absolute plate angle. For a steadily spinning target this is a sawtooth. A speed spike marks a plate switch, and the angles before and after it set the range.
- If a prediction leaves the range, the excess is carried over to the opposite end, which gives the angle of the next plate before it appears.
- The authors say the added computation is small enough to ignore its effect on auto-aim frame rate. No hit rates or other measurements are given in the README text.
- Known weakness: the range updates slowly, so hit rate drops clearly when the spinning target also moves. Predicting the range was planned but not done.
- Also left as future work: keeping the four wheel speeds in the commanded ratio under the power limit.
- No license is stated, and the last change was 2021-09-02. Check referee system code against the current protocol before reuse.
- The README gives no wiring, pin map, motor list or tuning steps, so a port to another robot has to work these out from the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
