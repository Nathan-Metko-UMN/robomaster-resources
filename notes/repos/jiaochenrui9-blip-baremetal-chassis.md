# BareMetal_Chassis: STM32F407 mecanum chassis firmware without an RTOS (team not stated)

<!-- source: https://github.com/jiaochenrui9-blip/BareMetal_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: Bare-metal STM32F407 firmware for a mecanum chassis with four M3508 motors, an ELRS remote, and BMI088 and IST8310 sensors, run by a 1 kHz timer interrupt. -->

C firmware for a four-wheel mecanum chassis with M3508 motors and an ELRS remote, by GitHub user jiaochenrui9-blip. The README says it matches the FreeRTOS version, Chassis_RM, in function, but uses a 1 kHz control interrupt and a main loop instead of an RTOS. It covers the chassis only; no vehicle test results are given.

[Repository](https://github.com/jiaochenrui9-blip/BareMetal_Chassis) · C · license: not stated · last change 2026-09-08

## What you need

- STM32F407 main controller (exact board not named)
- 4 M3508 motors with ESC IDs 1 to 4 on CAN1 at 1 Mbps
- ELRS receiver with CRSF output at 420000 baud
- BMI088 IMU on SPI1
- IST8310 magnetometer on I2C3
- STM32 HAL (version not stated)
- Arm GNU Toolchain, CMake and Ninja (versions not stated)

## Build and run

1. Install Arm GNU Toolchain, CMake and Ninja.
2. Build Debug: `cmake --preset Debug && cmake --build --preset Debug`. For Release: `cmake --preset Release && cmake --build --preset Release`.
3. Wire the ELRS receiver TX to PB7 with a common ground. Connect receiver RX to PB6 only if you want telemetry.
4. Wire CAN1 (PD1 TX, PD0 RX through a transceiver), check the termination resistors, and set the M3508 ESC IDs to 1 to 4.
5. Set `CHASSIS_MOTOR_MAX_RPM`, the PID gains and the wheel order for your chassis.
6. Flash the board with your own tool; the README gives no flashing steps.
7. For the first power-up, lift the wheels off the ground and keep an emergency stop ready.
8. Keep the robot still and level during IMU calibration, about 2.5 s after power-up. Motors stay disabled until it ends, and also while ELRS is offline or the remote is locked.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/jiaochenrui9-blip/BareMetal_Chassis/blob/main/README.md) | Chinese README: interrupt design, data sharing, pin table, calibration, pre-use checks |
| `Core/Src/main.c` | CubeMX startup code plus all HAL interrupt callbacks |
| `Core/UserModules/Task/` | BareMetal.c/.h: the 1 kHz control tick and the main loop |
| `Core/UserModules/Control/` | Mecanum chassis kinematics |
| `Core/UserModules/Motor/` | CAN, M3508 feedback and speed PID |
| `Core/UserModules/Remote/` | ELRS and CRSF reception, DMA, chassis commands |
| `Core/UserModules/IMU/` | BMI088 and IST8310 drivers, attitude estimation |
| `Core/UserModules/Debug/` | Binary debug protocol, used on USART6 at 115200 baud |
| [`Chassis_BareMetal.ioc`](https://github.com/jiaochenrui9-blip/BareMetal_Chassis/blob/main/Chassis_BareMetal.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`CMakePresets.json`](https://github.com/jiaochenrui9-blip/BareMetal_Chassis/blob/main/CMakePresets.json) | Debug and Release build presets |

## Good to know

- The TIM8 interrupt runs only kinematics, speed PID and CAN output. Calls that can wait stay in the main loop: I2C start (up to about 25 ms) and UART abort (5 ms). The UART abort timeout needs SysTick (priority 15), so it would never expire in a priority 5 interrupt.
- The main loop is paced by a TIM8 tick counter. Running free, it would read the 1000 Hz gyro at about 25 kHz and integrate each sample more than 20 times. Missed ticks add up and are included in dt.
- Chassis commands are copied with interrupts disabled, so motor control never mixes old and new velocity values. A command reaches the motors at most one tick (1 ms) late.
- Calibration drops 500 samples, then uses 2000 for gyro bias and gravity, plus 50 magnetometer samples. If alignment fails, it restarts. With too little magnetometer data the state is DEGRADED: yaw has no absolute reference, but the chassis still drives.
- `BinaryProtocol_SendFrame` blocks and can take several ms for a long frame at 115200 baud, which lowers the attitude update rate. Main loop passes should stay well under 1 ms.
- The README describes no power limit, referee system or supercapacitor support. Check the code and add these before using it on a competition robot.
- All modules except `Core/UserModules/Task/` are said to be byte-identical to those in Chassis_RM, the FreeRTOS version. The README gives no link to it.
- The README warns that a successful build does not replace checks of wiring, motor direction, sensors and the full vehicle. It reports no measured driving performance or CPU load.
- No license is stated. The repository was created and last changed on 2026-09-08.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
