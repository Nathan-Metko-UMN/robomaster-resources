# rm26-WANDER-infantry-ec: C board firmware for the WANDER (GBU) 2026 infantry

<!-- source: https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec -->
<!-- section: embedded/robot-code -->
<!-- about: RM2026 infantry firmware from WANDER (GBU) for the DJI Type C board: gimbal, chassis, shooter, barrel heat control and referee UI in a Keil AC5 project. -->

Embedded control firmware for team WANDER's (GBU) RoboMaster 2026 infantry robot, running on the DJI Type C board. It covers gimbal, chassis, shooter, friction wheels, barrel heat control and the referee system UI. The README does not say how far it has been tested on a robot.

[Repository](https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec) · C · WANDER (Great Bay University) · 2026 · license: MIT · last change 2026-10-28

## What you need

- DJI RoboMaster Type C board (STM32F407IGHx) with BMI088 IMU on SPI1
- DT7 remote with DR16 receiver (DBUS on USART3)
- RoboMaster referee system serial link (USART6)
- VTM video link serial connection (USART1)
- RoboMaster motors with C620/C610 ESCs and GM6020 motors on CAN1/CAN2
- Friction wheel ESCs driven by PWM (TIM8 CH1/CH2)
- Keil MDK-ARM V5.32 or later with ARM Compiler 5.06 update 7 (AC5)
- STM32CubeMX 6.16.0 with STM32Cube FW_F4 V1.28.3, only to change the hardware configuration

## Build and run

1. Install Keil MDK-ARM V5.32 or later and check that AC5 is present. Keil 5.37 and later no longer include AC5 by default.
2. Clone the repository. The HAL and CMSIS files are in `Drivers/`, so CubeMX code generation is not needed.
3. Open `MDK-ARM/project.uvprojx` in Keil and build.
4. If the build gives many errors, check the compiler under `Options for Target > Target > ARM Compiler`. Install AC5, or migrate the project to AC6.
5. To change pins or peripherals, edit `project.ioc` in STM32CubeMX 6.16.0.

## Where things are

| Path | What is there |
|---|---|
| `User/App/app.c` | `App_Init()`, the single startup entry point; sets the order of IMU calibration, referee system and friction wheel ESC handshakes |
| `User/Control/` | Gimbal, chassis, shooter, friction wheel and barrel heat control |
| `User/Driver/` | Drivers for the remote, referee system, video link, motors and BMI088 |
| `User/BSP/` | Board support: CAN, UART, PWM, GPIO, flash and IMU middleware |
| `User/Algorithm/` | PID, low-pass filter, CRC and key scanning |
| `User/App/` | Startup code and referee system UI drawing |
| [`Core/`](https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec/tree/main/Core) | CubeMX output: main, peripheral setup, interrupts, HAL configuration |
| [`Drivers/`](https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec/tree/main/Drivers) | STM32 HAL library and CMSIS |
| [`MDK-ARM/`](https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec/tree/main/MDK-ARM) | Keil project `project.uvprojx` and the startup assembly file |
| [`project.ioc`](https://github.com/GBU-WANDER-RM/rm26-WANDER-infantry-ec/blob/main/project.ioc) | CubeMX project, the reference for the hardware configuration |

## Good to know

- A 1 ms TIM1 interrupt calls `Gimbal_Control`, `Chassis_Control` and `Shooter_Control` in turn. The README mentions no RTOS.
- The code is layered as BSP, drivers, control and application, and all module startup goes through `App_Init()`. Startup order matters; `User/App/app.c` explains it in Chinese comments.
- The README has an unresolved Git merge conflict about where `User/` sits. One side says the Keil project references `../User/*`, which fits the top-level `User/` folder; the other puts it inside `MDK-ARM/`. If files are missing in Keil, check these paths first.
- The README does not state the chassis type (mecanum wheel, omni wheel or swerve), motor CAN IDs, wiring, PID gains or flashing steps. Look for these in the code and `project.ioc`.
- Auto-aim, an onboard computer link and a supercapacitor are not mentioned in the README.
- No test results or performance figures are given.
- MIT license, copyright 2026 MOS.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
