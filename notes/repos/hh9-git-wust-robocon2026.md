# WUST_RoboCon2026: STM32F407 firmware for an omni chassis and arm, WUST Robocon, 2026

<!-- source: https://github.com/Hh9-git/WUST_RoboCon2026 -->
<!-- section: embedded/robot-code -->
<!-- about: Bare-metal STM32F407 Robocon firmware for an omni chassis with lift and gripper, using M3508, M2006 and Haitai 8108 motors, with a documented list of known bugs. -->

Bare-metal C firmware by the Wuhan University of Science and Technology Robocon team for a remote-driven robot with a four-wheel omni chassis, lift, gripper, pusher and suction cup. It is Robocon code, not RoboMaster. Driving and actuators are wired up; the 2-joint arm force control is written but not connected.

[Repository](https://github.com/Hh9-git/WUST_RoboCon2026) · C · Robocon team (Wuhan University of Science and Technology) · 2026 · license: not stated · last change 2026-07-30

## What you need

- Main controller with STM32F407IGHx (168 MHz, 1024 KB flash, 192 KB RAM, 12 MHz crystal)
- DJI M3508 motors: 4 for the chassis (CAN1, IDs 1-4), plus IDs 5 and 6
- DJI M2006 motor, ID 7 on CAN1, for gripper rotation
- Haitai 8108 motor on CAN2, MIT protocol
- FlySky FS-i6X remote with SBUS receiver on USART3
- BMI088 IMU on SPI1; SSD1306 0.96 inch OLED on I2C2
- Servos on TIM1 PWM; pneumatic gripper, pusher and suction cup on PC6, PI6, PI7
- `gcc-arm-none-eabi`, CMake 3.22 or later, Ninja, ST-Link tools
- STM32CubeMX 6.16.1 with FW_F4 V1.28.3, only to change peripheral setup

## Build and run

1. Install the ARM GCC toolchain, CMake, Ninja and ST-Link tools, then open a terminal in `C_Board/`.
2. Configure a debug build: `cmake --preset Debug`
3. Compile: `cmake --build build/Debug`
4. Connect the ST-Link over SWD and flash: `st-flash --config stlink.cfg write build/Debug/C_Board.bin 0x08000000`
5. Move switch SWA up to enable the robot. SWA down is the emergency stop.
6. Drive with the right stick, rotate with left stick X, and move the lift with left stick Y. Knob VRA sets the Haitai motor angle and VRB the gripper rotation.
7. Use SWB for the pneumatic gripper, SWC for the pusher, and SWD for the servo and suction cup.
8. To tune PID, connect Vofa+ to USART1 at 115200 baud, choose JustFloat, and send commands such as `P1=8.0!` (speed loop Kp).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Hh9-git/WUST_RoboCon2026/blob/main/README.md) | Chinese documentation with pin, DMA, CAN frame, remote mapping and known-issue tables |
| [`C_Board/`](https://github.com/Hh9-git/WUST_RoboCon2026/tree/main/C_Board) | The firmware project the README describes |
| `C_Board/C_Board.ioc` | STM32CubeMX project with pin and peripheral setup |
| `C_Board/CMakePresets.json` | Debug and Release build presets |
| `C_Board/User_File/Task/` | Application code: main loop, chassis, remote control, arm |
| `C_Board/User_File/Device/` | Drivers for DJI and Haitai motors, remote, OLED, servo, Vofa+ and the Action odometry module |
| `C_Board/User_File/Middleware/Driver/` | CAN, UART, timer and PWM wrappers |
| `C_Board/User_File/Middleware/Algorithm/` | PID variants, impedance controller and fast math |
| `C_Board/User_File/BSP/` | Board support: key, LEDs, buzzer, BMI088 |

## Good to know

- Known bug, high severity: motor speed and current feedback are read as `uint16_t` instead of `int16_t`, so speed feedback is wrong in reverse. Fix `dvc_dji_motor.c` lines 49-50 before reusing the driver.
- Known bug, high severity: the CAN1 callback is registered in both `Chassis_Init` and `Task_Init`, so every CAN message is processed twice.
- There is no RTOS. All motor PID and CAN sending runs inside the SBUS receive interrupt, which the README lists as too long. `DJ_MotorRun()` is also called 3 times per callback, sending redundant CAN frames.
- The speed loop is P-only (Ki = 0), so a steady-state error remains. The tracking differentiator on the angle loop adds target lag. The remote sticks have no deadband, so off-center drift makes motors jitter.
- Chassis geometry to change for another robot: 4 omni wheels mounted at 45 degrees, 76 mm wheel diameter, 281 mm center distance. The README also mentions mecanum wheels, but the layout it details is omni.
- The arm module uses impedance control with links of 0.4 m and 0.3 m and a limit of 3.0 N·m per joint. It is not called from the control loop.
- Vofa+ tuning and the Action odometry module share USART1, so only one can be active at a time.
- The README has no referee system, power limit or shooter code description, so a RoboMaster robot would need those added. It also reports no measured performance results.
- No license is stated. The README covers only `C_Board/`; the other folders (`02test_clion/`, `Chassis/`, `RC_Review_2026/`, `RC_Source_2026/`, `Rabbit/`, `elephant/`) are not explained.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
