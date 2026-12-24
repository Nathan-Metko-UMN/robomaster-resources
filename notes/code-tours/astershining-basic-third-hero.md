# Code tour: Basic_Third_Hero: dual-board hero robot firmware on STM32F407, season 2026

<!-- source: https://github.com/asterShining/Basic_Third_Hero -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32F407 firmware for a mecanum-wheel hero, with VT03/DT7 input, six friction wheels, supercapacitor power control, operator UI and H.264 video forwarding. -->

Firmware for a mecanum-wheel hero, split into two STM32F407 FreeRTOS programs: a gimbal board and a chassis board. It covers operator input, gimbal, shooter, chassis power and referee system UI. It reads as robot code still being tuned. Comments say the vision module was removed, and the island-climbing mechanism is switched off.

[Repository](https://github.com/asterShining/Basic_Third_Hero) · 2026 · license: not stated · commit `5365761` of 2026-06-05 · [README notes](../repos/astershining-basic-third-hero.md)

## How it runs

1. Start-up: `main()` in `gimbal/Src/main.c` and `chassis/Src/main.c` sets up peripherals, calls `RobotInit()` in that board's `application/robot.c`, then starts FreeRTOS. `RobotInit()` runs all app init functions with interrupts off.
2. Tasks: `OSTaskInit()` in each `application/robot_task.h` starts IMU and motor loops with `osDelay(1)`, `RobotTask()` with a 5 ms delay and a 10 ms daemon. The gimbal adds a 20 ms image bridge, the chassis a 10 ms UI task.
3. Input choice: `GetActiveControlSource()` in `gimbal/application/cmd/robot_cmd_source.c` takes the VT03 video link first, then the DT7 remote. With both offline, `RobotCMDTask()` in `robot_cmd.c` calls `EmergencyHandler()` for zero force.
4. Commands: `robot_cmd_remote.c` turns sticks and switches into modes. `MouseKeySet()` in `robot_cmd_keymouse.c` adds WASD, mouse and keys: F friction wheels, R 12/16 m/s, X spinning, B free mode, V 180 degree turn, G UI redraw.
5. Gimbal and shooter: `robot_cmd.c` publishes `gimbal_cmd` and `shoot_cmd`. `RobotTask()` in `gimbal/application/robot.c` then calls `GimbalTask()` and `ShootTask()` in the same 5 ms loop. The source of those two was not shown.
6. Board link: `robot_cmd.c` sends `Chassis_Ctrl_Cmd_s` with `CANCommSend()` on CAN1, ID 0x012. `chassis/application/chassis/chassis.c` replies with `Chassis_Upload_Data_s` on ID 0x011.
7. Chassis: `ChassisTask()` in `chassis.c` reads the command, sets the power limit, computes `wz` for follow or spinning, rotates `vx` and `vy` by `offset_angle`, and calls `MecanumCalculate()` in `chassis_motion.c`.
8. Wheel output: `LimitChassisOutput()` in `chassis_motion.c` updates the supercapacitor and sets four wheel speed targets. `MotorControlTask()` in `chassis/modules/motor/motor_task.c` runs `DJIMotorControl()` and `PowerControl()`.
9. Operator UI: `RefereeUIUpdateData()` in `chassis_ui.c` fills `ui_data`. `UITask()` in `chassis/modules/referee/referee_task.c` draws pitch, power, buffer energy, muzzle speed and supercapacitor state, at 20 Hz for motion and 10 Hz for numbers.
10. Video: `CustomImageBridgeTask()` in `gimbal/modules/custom_image_bridge` takes raw H.264 from an onboard computer over USB and forwards it on USART6 as message `0x0310`. Comments give one 300-byte payload per 20 ms as the limit.

## Read in this order

| File | What is there |
|---|---|
| [`gimbal/application/robot_def.h`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/robot_def.h) | Gimbal board settings: board type, pitch limits, feeder wheel angle and ratio, and all command and feedback structs |
| [`chassis/application/robot_def.h`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/application/robot_def.h) | Chassis board copy of the same file, plus feedforward, slope and yaw inertia values. Compare it with the gimbal copy |
| [`gimbal/application/robot_task.h`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/robot_task.h) | Task list, priorities, stack sizes and periods. The chassis has its own version |
| [`gimbal/application/cmd/robot_cmd.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/cmd/robot_cmd.c) | Main command loop: safe defaults each cycle, input choice, recovery after zero force, and sending to all modules |
| [`gimbal/application/cmd/robot_cmd_private.h`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/cmd/robot_cmd_private.h) | Mouse, stick and keyboard gains, hold times and shared state for the command files |
| [`gimbal/application/cmd/robot_cmd_source.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/cmd/robot_cmd_source.c) | Choice between VT03 and DT7, and the resets done when the source changes |
| [`gimbal/application/cmd/robot_cmd_remote.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/cmd/robot_cmd_remote.c) | DT7 and VT03 switch meanings, stick scaling and fire control from the remotes |
| [`gimbal/application/cmd/robot_cmd_keymouse.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/cmd/robot_cmd_keymouse.c) | Keyboard and mouse control, speed ramps and the 180 degree turn |
| [`gimbal/application/gimbal/`](https://github.com/asterShining/Basic_Third_Hero/tree/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/gimbal) | Yaw and pitch control with model feedforward and pitch calibration, per the README. Source not shown |
| [`gimbal/application/shoot/`](https://github.com/asterShining/Basic_Third_Hero/tree/5365761989fb43571b3bb322f96d25837bbcfacb/gimbal/application/shoot) | Six friction wheels, feeder wheel position loop, single-shot states and jam recovery, per the README. Source not shown |
| [`chassis/application/chassis/chassis.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/application/chassis/chassis.c) | Chassis init (motor IDs, CAN, referee system) and the main chassis task |
| [`chassis/application/chassis/chassis_private.h`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/application/chassis/chassis_private.h) | Tuning constants for follow, spinning and supercapacitor use. Also turns `USE_SUPER_CAP` on |
| [`chassis/application/chassis/chassis_motion.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/application/chassis/chassis_motion.c) | Mecanum wheel math, supercapacitor on/off states and wheel targets |
| [`chassis/application/chassis/chassis_follow.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/application/chassis/chassis_follow.c) | Hand-over from spinning to follow mode, and the rate limit on turn commands |
| [`chassis/modules/motor/`](https://github.com/asterShining/Basic_Third_Hero/tree/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/modules/motor) | Drivers for DJI, DM, HT, LK, servo and step motors, and the power control entry point |
| [`chassis/modules/referee/referee_task.c`](https://github.com/asterShining/Basic_Third_Hero/blob/5365761989fb43571b3bb322f96d25837bbcfacb/chassis/modules/referee/referee_task.c) | Operator UI layout and packet timing |

## To run it on your robot

- Sizes, in both `robot_def.h` files: `WHEEL_BASE` 450 mm, `TRACK_WIDTH` 415 mm, `RADIUS_WHEEL` 60 mm, `REDUCTION_RATIO_WHEEL` 19. Mass and center of gravity (`ROBOT_MASS` 22.4 kg, `ROBOT_COG_H` 0.31 m) are marked for you to measure.
- Wheel motors, in `ChassisInit()` in `chassis.c`: M3508 on CAN2 with IDs 1 (`motor_lf`), 2 (`motor_rf`), 3 (`motor_rb`), 4 (`motor_lb`). IDs 2 and 4 are reversed. Speed loop: `Kp` 3.7, no `Ki` or `Kd`, `MaxOut` 15000.
- Board wiring: CAN1 joins the boards (0x012 to chassis, 0x011 back). The supercapacitor is on chassis CAN2, sending on 0x061 and receiving on 0x051. Set in `chassis.c` and `robot_cmd.c`.
- Serial ports: the gimbal board uses USART3 for the DT7 and USART6 for the VT03 (`RobotCMDInit()` in `robot_cmd.c`). The chassis board uses USART6 for the referee system (`ChassisInit()` in `chassis.c`).
- Feeder wheel, in `gimbal/application/robot_def.h`: `ONE_BULLET_DELTA_ANGLE` 80 degrees per shot, `REDUCTION_RATIO_LOADER` 268/17, `NUM_PER_CIRCLE` 9. All three depend on your mechanism.
- Gimbal, in `gimbal/application/robot_def.h`: pitch limits of -7 to 40 degrees, a 7 degree slow-down zone, and IMU signs such as `GIMBAL_PITCH_SIGN` (-1). Check the signs before enabling motors. Motor IDs for gimbal and shooter were not shown.
- Yaw zero is the DM motor's own zero (`YAW_CHASSIS_ALIGN_DEG` 0). Reset it after assembly: hold VT03 Pause for 2 s while already in zero force, or use the DT7 stick combination in `RemoteControlSetDT7()`.
- Follow and spinning: follow gains are constants inside `ChassisTask()` (`follow_yaw_kp` 14, `follow_yaw_kd` 0.5, `follow_yaw_kff` 1.3). Spinning speeds are in `chassis_private.h` (start 1400, minimum 900, maximum 3200).

## Worth reusing

- Input selection in `gimbal/application/cmd/`: VT03 and DT7 fallback with key states reset on every switch. Needs `remote_control`, `video_link_km` and the message center.
- `UpdateSuperCapOutputState()` in `chassis_motion.c`: supercapacitor states with a 200 ms minimum switch time and 1 s off, 1 s on fault retry. Needs `super_cap` and referee system data.
- `chassis_follow.c`: smooth change from spinning to follow, with a braking window of about 100 ms and a slew limit on `wz`. The control law is in `ChassisTask()`. Needs the DWT timer and shared state from `chassis.c`.
- UI scheduler in `referee_task.c`: skips motion and number packets that have not changed, shares bandwidth between packets and redraws everything on request. Needs `referee_UI` and `rm_referee`.
- `gimbal/modules/custom_image_bridge` (2 files): forwards H.264 video from USB to the `0x0310` link. Needs the USB and USART6 drivers. Its source was not shown, so check it first.
- IMU task in `chassis/modules/imu/ins_task.c`: quaternion EKF attitude from a BMI088, with heater control to 40 C. Needs `QuaternionEKF`, the BMI088 driver, the PID module and TIM10 PWM.

## Watch out

- Link loss: the visible part of `ChassisTask()` uses the last CAN command without checking that the link is online. Only the UI code checks. `can_comm` was not shown, so test by unplugging CAN1 with the wheels off the ground.
- Live at power-on: `RobotCMDInit()` sets `vt03_boot_zero_force_pending` to 0, so the VT03 does not start in zero force, although other comments say it should. The robot can be enabled as soon as the VT03 connects.
- Barrel heat: `rest_heat` exists in the structs, but the code seen in `chassis.c` never fills `chassis_feedback_data`. Part of that file and all of `shoot/` were not shown, so check both before you rely on heat limiting.
- The two `robot_def.h` files disagree: pitch limits are -11 to 34 degrees on the chassis and -7 to 40 on the gimbal, and feeder wheel values differ. `Chassis_Ctrl_Cmd_s` must match exactly, including `USE_ISLAND_ACTION`.
- `USE_SUPER_CAP` is commented out in `chassis/application/robot_def.h` but defined in `chassis_private.h`, so the supercapacitor code is on. Editing only `robot_def.h` will not turn it off.
- Rear wheel names look swapped: `motor_lb` (ID 4) is reversed like the right front wheel, and `MecanumCalculate()` gives it the usual right rear formula. Go by motor ID and test each wheel.
- Misleading numbers: `vx` and `vy` are not in m/s (full keyboard speed is 6600), the 40 degree pitch limit has a comment saying 25, and without a valid referee system limit the chassis uses 80 W.
- No license is stated, and some files carry 2022 HNU YueLu copyright notices. Also, the README builds into `build/chassis` at the top level, but says `jlink.sh` flashes `build/basic_framework.elf`, so check the path.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
