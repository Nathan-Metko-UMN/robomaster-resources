# XXU-RoboMaster-Sentry: sentry chassis and gimbal-yaw firmware, Xinxiang University, V1.3

<!-- source: https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry -->
<!-- section: embedded/chassis-control -->
<!-- about: Xinxiang University sentry firmware for the DJI A board: mecanum or omni wheel chassis, follow and spinning modes, GM6020 world-frame yaw hold, and a Python serial tuning tool. -->

STM32F427 firmware for a sentry with a four-wheel mecanum or omni wheel chassis and a GM6020 gimbal yaw axis. Remote switch `sw1` selects follow (up), manual (middle) or spinning (down). The README describes no shooter, gimbal pitch control, referee system or auto-aim. V1.2 was tested on the robot.

[Repository](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry) · C · Xinxiang University · license: not stated · last change 2026-10-12

## What you need

- DJI A board (STM32F427IIH6), mounted on the gimbal so its IMU measures gimbal heading
- 4 M3508 motors with C620 ESCs on CAN1 at 1 Mbps
- GM6020 yaw motor on CAN1, motor ID 1 by default
- Onboard MPU6500 IMU on SPI5
- DBUS remote control receiver on USART1
- ST-Link programmer
- CMake, Ninja and VS Code; STM32CubeMX only to regenerate code
- Serial link to USART2 (PD5/PD6, 115200 baud) for plotting and tuning
- Python with pyserial and matplotlib for the tuning tool

## Build and run

1. Open the project in VS Code. `Ctrl+Shift+B` builds and flashes, `F5` builds, flashes and debugs. Success shows `Download verified successfully`.
2. Before the first gimbal test, lower `GIMBAL_YAW_MAX_OUT` from 3000 to 300 in case the yaw direction is wrong. Restore it once the axis converges.
3. Install the tool with `python -m pip install pyserial matplotlib`, then run `python tools\serialplot.py COM4` with your own port. Send values as `name=value#`.
4. Lift the chassis and send `test_wheel=1#` to `4#`: front left, front right, rear left, rear right. If the wrong wheel turns, fix the IDs in the `DJI_Motor_Init` calls in `main.c`. `test_wheel=0#` exits.
5. Push forward and touch the top of each wheel: it should move toward the front of the robot. Flip wrong ones with `rev_fl=-1#` and similar, then save to `CHASSIS_REV_*` in `chassis_config.h`.
6. In `chassis_config.h`, set wheel radius, wheelbase, track and `CHASSIS_TYPE` (README shows `CHASSIS_OMNI4`). Wheel speed PID starts at 15 / 0.15 / 0. `CHASSIS_SERIALPLOT_MODE` 1 plots wheel speeds, 2 plots gimbal yaw.
7. Keep the robot still for about 1 s after power-on for gyro calibration. Check that pitch rises when the gimbal looks up and yaw rises counterclockwise; otherwise change `ATTITUDE_SIGN_*` in `attitude.h`.
8. Release the stick and push the gimbal by hand: it should return. If the stick turns it the wrong way, set `GIMBAL_YAW_DIR` to -1 in `gimbal.h`. If it shakes, lower `gimbal_world_kp`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry/blob/main/README.md) | Wiring, control flow, calibration order, tuning variables and known issues (Chinese) |
| `User_Application/chassis_config.h` | Chassis settings: wheel type, dimensions, limits, PID, remote channels, plot mode |
| `User_Application/chassis_control.c` | Remote mapping, mode switching, heading compensation and the table of tunable variables |
| `User_Application/chassis.c` | Chassis object: inverse and forward kinematics calls, motor commands |
| `User_Application/gimbal.c` | Yaw world-heading hold, chassis-rate feedforward, power-on alignment; settings are in `gimbal.h` |
| `User_Algorithm/User_Chassis/` | Mecanum and omni wheel kinematics |
| `User_Algorithm/User_Attitude/` | Complementary filter for yaw and pitch |
| [`User_Drives/`](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry/tree/main/User_Drives) | Drivers for CAN, DJI motors, DBUS, UART, SPI and MPU6500 |
| `Core/Src/main.c` | Motor ID assignment and heading source hookup |
| `Core/Src/bsp.c` | Global instances and main-loop event table |
| `tools/serialplot.py` | Serial plotting and live tuning program for a PC |
| [`docs/`](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry/tree/main/docs) | Includes a derivation of the spinning and follow control (Chinese) |

## Good to know

- Test status: the README reports wheel directions, remote yaw control, offline protection and safe power-on as tested on the robot for V1.2. It gives no such result for V1.3, which added world-frame yaw hold.
- V1.3 targets a fault where the gimbal turned with the chassis, so spinning while driving traced a circle (0.25 m radius at 4 rad/s and 1 m/s). Yaw now uses IMU feedback plus chassis-rate feedforward.
- Yaw drifts because it is integrated from the gyro with no magnetometer. The README rates it as good for seconds to tens of seconds, with realignment after long spinning. The IMU heater is also not enabled.
- The README contradicts itself. One passage still says spinning traces a circle, though later sections call it fixed. The follow gain is listed as 30 in the setup table but 0.05 in the fix notes. Check the code.
- Wheel motor IDs match this robot's wiring: front left 2, front right 3, rear left 1, rear right 4. Wrong IDs scramble the motion, and changing wheel direction signs cannot fix that.
- Default limits: 2 m/s translation, 3 rad/s rotation, 200 W per wheel. At 72 W per wheel the motors stalled on starting. The README mentions no referee system power limit or supercapacitor.
- Safety: the chassis stops after 100 ms without remote data. If the yaw motor goes offline after being connected, rotation and heading compensation are disabled but translation still works.
- CubeMX overwrites `CMakeLists.txt`. After regenerating, run the VS Code repair task and wait for its all-checks-passed message. Rerun CMake configure after adding any `.c` file.
- No license is stated. The README names no compiler version or command-line build steps. It credits Kunming University of Science and Technology's open-source A board project for the architecture and driver layout.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
