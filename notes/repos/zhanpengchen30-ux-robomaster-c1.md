# robomaster-c1: C board gimbal control, CAN link to A board, and EKF attitude (2026)

<!-- source: https://github.com/zhanpengchen30-ux/robomaster-c1 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F4 firmware for the RoboMaster C board with two-loop gimbal PID, a CAN link to an A board, and Wang Hongxi's quaternion EKF for attitude. -->

STM32F4 firmware built on DJI's C board standard example. It adds two-loop gimbal PID, a CAN link between a C board and an A board, and a third-party quaternion EKF for attitude. The author, whose team is not stated, presents it as a learning project.

[Repository](https://github.com/zhanpengchen30-ux/robomaster-c1) · C · 2026 · license: not stated · last change 2026-10-24

## What you need

- RoboMaster C board (STM32F407)
- A board as the second CAN node
- BMI088 IMU
- IST8310 magnetometer
- DR16 remote control receiver
- FreeRTOS with CMSIS-RTOS v2
- STM32CubeIDE or Keil MDK
- STM32Cube firmware package that includes CMSIS-DSP (`arm_math`)

## Build and run

1. Get the CMSIS-DSP prebuilt libraries (`*.lib` / `*.a`) from a local STM32Cube firmware package. They are excluded by `.gitignore`, and the attitude code needs `arm_math`.
2. Either open `C_Board_Standard_Robot.ioc` in STM32CubeIDE and regenerate the code, or open the Keil project under `MDK-ARM/`.
3. Build the project. The scheduler starts the attitude task `ins_task` from `Application/`.

## Where things are

| Path | What is there |
|---|---|
| [`Application/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Application) | `gimbal_task` (two-loop PID), `board_com` (C board to A board CAN protocol), `ins_task` (attitude estimation) |
| [`Algorithm/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Algorithm) | The author's own PID controller |
| [`Module/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Module) | Motor wrapper and command output |
| [`Bsp/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Bsp) | `bsp_can` (CAN filters, send and receive), `bsp_PWM`, `bsp_dwt` timing |
| [`Components/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Components) | Third-party `Algorithm/QuaternionEKF` and `Controller/controller` |
| [`C_Board_Standard_Robot.ioc`](https://github.com/zhanpengchen30-ux/robomaster-c1/blob/main/C_Board_Standard_Robot.ioc) | CubeMX project |
| [`MDK-ARM/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/MDK-ARM) | Keil project |
| [`Src/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Src) | Generated HAL and FreeRTOS code; `Inc/` is its companion folder |
| [`Drivers/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Drivers) | STM32 HAL and CMSIS, without the prebuilt DSP libraries |
| [`Middlewares/`](https://github.com/zhanpengchen30-ux/robomaster-c1/tree/main/Middlewares) | FreeRTOS source, under `Third_Party/` |
| [`Makefile`](https://github.com/zhanpengchen30-ux/robomaster-c1/blob/main/Makefile) | Makefile at the top level; the README does not explain its use |

## Good to know

- Gimbal control nests a speed loop inside a position loop. A `circle_error` function handles angle differences across the 360 degree wrap.
- The attitude EKF is by Wang Hongxi of Harbin Engineering University. It estimates attitude angles and gyro bias, and includes a chi-square test and a fading factor.
- Wang Hongxi also wrote the controller framework, Kalman filter, transfer function, DWT, PWM and BMI088 driver code. The repository author claims `gimbal_task`, `board_com`, `motor`, `bsp_can` and `pid`.
- No license file is listed. The README says the author's parts and Wang Hongxi's parts each remain their owner's copyright, and asks users to credit the sources and follow DJI's terms.
- The library index mentions A board chassis code, but the README describes only the C board project and does not say where A board firmware is. Check that both sides of the CAN link are present before relying on it.
- The README gives no flashing steps, wiring, motor models, CAN IDs, PID gains or test results. Expect to read the code and retune for another robot.
- The README does not name a specific robot type or claim competition use.
- The repository was created and last changed on the same day, 2026-10-24, so it shows no later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
