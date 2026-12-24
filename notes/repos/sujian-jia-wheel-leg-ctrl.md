# Wheel_Leg_Ctrl: wheel-legged hero chassis control code (RobotPilots, Shenzhen Univ., 2026)

<!-- source: https://github.com/Sujian-Jia/Wheel_Leg_Ctrl -->
<!-- section: embedded/balance-control -->
<!-- about: RobotPilots 2026 wheel-legged hero chassis code for STM32H723: LQR scheduled by leg length and ammo, jump and step state machines, MPC prototype; board files needed to build are missing. -->

STM32H723 chassis firmware for a wheel-legged hero, published by the RobotPilots member who ran its embedded control from late May to early August 2026. It covers LQR balance, jumping, step climbing and leg force control. Board setup files are withheld, so it is for reading, not flashing.

[Repository](https://github.com/Sujian-Jia/Wheel_Leg_Ctrl) · C · RobotPilots (Shenzhen University) · 2026 · license: MIT for Chassis.c and the MPC module; Apache-2.0 for ST startup files · last change 2026-12-09

## What you need

- STM32H723 lower (chassis) board
- Keil uVision; original project uses ARM Compiler 5
- STM32CubeH7 v1.12.1 CMSIS, HAL and FreeRTOS sources (included)
- IMU, plus left and right laser distance sensors for automatic jumping
- Legs with nitrogen gas springs
- Referee system data for remaining ammo
- Not included: `.ioc`, `main.c`, peripheral init, FreeRTOS config, motor and IMU interfaces, robot parameters

## Build and run

1. Open `MDK-ARM/Wheel_Leg_Hero.uvprojx` in Keil uVision to browse the source.
2. To compile and flash, first supply your own `.ioc`, `main.c`, peripheral init, FreeRTOS config, motor and IMU interfaces, and robot parameters. The public version omits them.
3. Leave `ROLL_HEIGHT_MPC_ENABLE = 0` (the default) to use the PID path for roll and leg length.

## Where things are

| Path | What is there |
|---|---|
| `Application/ModuleLayer/Chassis.c` | Control modes, jump and step state machines, gain profile switching, feedforward and torque output |
| `Application/SolvingLayer/Straight_Leg_Calc.c` | LQR wheel torque and virtual leg torque; load, equilibrium and gain updates |
| `Application/ParameterLayer/Straight_Instance.c` | Switches between LQR gain profiles |
| `Application/SolvingLayer/Link_Calc.c` | Converts virtual leg torque and support force into joint torques (VMC) |
| `Application/DeviceLayer/LaserRanging_kalman.c` | Linear Kalman filter on left/right distance and vehicle speed, used for automatic jumps |
| `Application/SolvingLayer/Chassis_Roll_Height_MPC.c` | Optional roll and height MPC prototype, off by default |
| `MDK-ARM/Wheel_Leg_Hero.uvprojx` | Keil project file |
| `assets/closed-loop.svg` | Chassis control loop diagram |
| `assets/centroid-fit.svg` | Diagram of the center of mass and load fit |
| `assets/media/` | MP4 demos: `jump`, `stair`, `ramp` and `slope43` folders |
| [`README.md`](https://github.com/Sujian-Jia/Wheel_Leg_Ctrl/blob/main/README.md) | Chinese text, with equations for the LQR fit, MPC and gas spring model |

## Good to know

- The README videos show a jump onto a 300 mm platform, two steps climbed in a row, a ramp jump, and a jump onto a 43 degree slope followed by a 100 mm step down.
- LQR gains depend on leg length and remaining ammo. Each of the 12 gains (2x6) is an 8-term fit, cubic in leg length and linear in ammo, recomputed every control cycle with 96 multiply-adds in total.
- Center of mass is interpolated between empty and full magazine values taken from SolidWorks. Another robot needs its own mass data and refitted gains. The README describes the offline fitting method but links no script for it.
- Separate gain profiles cover normal balance, automatic jump detection and landing. The state machine swaps the whole coefficient table.
- The MPC did not beat PID on the real robot and was off in the jump and step videos. Its enable check always returns 1, roll inertia is a rough estimate, and the mode, ground contact and stall checks are only comments.
- Gas spring feedforward uses cubic curves fitted separately for the left and right legs. The calibrated values are not published, so you must measure your own springs.
- Base code came from the team's wheel-legged infantry. The author changed parameters and state machines for jumps and steps, and did the LQR adaptation, MPC and spring feedforward.
- `Chassis.c` and the MPC module are MIT; ST startup files are Apache 2.0. The straight-leg model and linkage code are older team code with credits in the source, and the README names no license for them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
