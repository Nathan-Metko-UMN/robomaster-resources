# Code tour: Dart-FYP: STM32 dart launcher firmware and test projects, NUS RoboMaster, 2026

<!-- source: https://github.com/nusrobomaster/Dart-FYP -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32 firmware for a four-dart launcher on DJI Dev Board A, with launcher and feeder state machines, DM motors over CAN, a touchscreen UI, KiCad files and bench tests. -->

FreeRTOS firmware for a four-dart launcher on DJI Dev Board A (STM32F4), kept as a workspace of separate STM32CubeIDE projects. `Implement_pitch_yaw_feeder` is the fullest one shown, with pitch, yaw, feeder, launcher and touchscreen parts. It still has test switches and TODOs. The other projects are prototypes and bench tests.

[Repository](https://github.com/nusrobomaster/Dart-FYP) · Calibur Robotics (National University of Singapore) · 2026 · license: not stated · commit `2117f89` of 2026-04-15

## How it runs

1. Start-up: `Implement_pitch_yaw_feeder/Core/Src/main.c` declares handles for CAN1, SPI4, I2C2, USART1, TIM2, TIM3 and TIM4, and three static tasks: `controlTask`, `pitchnyawTask`, `launcherTask`. Part of this file was cut from the source shown.
2. Task bodies: `ControlTask`, `PitchnYawTask` and `LauncherTask` in `main.c` are `__weak` placeholders. `ControlTask` only starts USB. The real launcher code is `Core/Src/Tasks/launcherTask.c`. Other files in `Tasks/` were not shown.
3. Motor feedback: `HAL_CAN_RxFifo0MsgPendingCallback` in `main.c` accepts CAN ID 0x00, reads the motor ID from the low 4 bits of byte 0, and calls `dm_fbdata` for the pitch, yaw, feeder or launching motor.
4. Sensors: `HAL_GPIO_EXTI_Callback` in `main.c` sets flags for touch (PF10), the pitch endstops (PA2, PA3), the launcher endstop (PH12) and the feeder endstop (PI5).
5. Launcher init: `LauncherTask` in `launcherTask.c` sets four servos to rest, sends the feeder motor to `POS_RAD_1_0` (180 deg), then waits 15 s. The main state machine runs only while remote switch `rc.s[1] == 1`.
6. Find the lock: in `launcherTask.c`, state `SEEK_LOCK_CW` drives the launching motor at -4 rad/s. When the lock pin (PI0) reads low and 2000 ms have passed since it first did, the state becomes `LOCKED`.
7. Set the zero: `LOCKED` in `launcherTask.c` drives at +4 rad/s until the feeder endstop trips. After the first dart it waits for the feeder position first. It saves `pos_wrap` as `op_endstop_position`, the zero for later travel, then enters `FEED`.
8. Feed a dart: `FEED` in `launcherTask.c` uses `reverse_pos_pid` to move the launching motor to distances such as `PAUSE_1_DIST` (-10 rad), matched to `feeder_state_t`. The first of four darts skips this step.
9. Set the shot: `REVERSE_TO_WEIGHT` in `launcherTask.c` runs the PID to `LAUNCHER_REVERSE_POS_TARGET` (30 rad from the endstop), limited to 10 rad/s. The `HOLD`, release and feeder sequence code was cut from the source shown.
10. Outputs: the end of the loop in `launcherTask.c` writes four servo angles with `servo_set_angle`, then sends the feeder and launching motor commands on CAN1 with `dm_ctrl_send`, 1 tick apart.

## Read in this order

| File | What is there |
|---|---|
| [`Implement_pitch_yaw_feeder/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/main.c) | Start here. The header comment is the full pin list. Also CAN receive, endstop interrupts and task definitions. |
| [`Implement_pitch_yaw_feeder/Core/Src/Tasks/launcherTask.h`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/Tasks/launcherTask.h) | Launcher and feeder states, feeder angles, servo angles, travel distances and gains. |
| [`Implement_pitch_yaw_feeder/Core/Src/Tasks/launcherTask.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/Tasks/launcherTask.c) | Launcher and feeder state machines, `servo_set_angle`, and remote-controlled test functions. |
| [`Implement_pitch_yaw_feeder/Core/Src/Tasks/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/Tasks) | Seven task files. Only `launcherTask.c` and `launcherTask.h` were shown. |
| [`Implement_pitch_yaw_feeder/Core/Inc/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Inc) | Project headers, 18 files, not shown. Look here first for `DART_CONFIG.h`, which `main.c` and `launcherTask.c` include. |
| [`Implement_pitch_yaw_feeder/Core/Src/UI/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/UI) | Touchscreen UI code, 13 files, not shown. |
| [`Implement_pitch_yaw_feeder/Core/Src/LCD_CAP/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/Implement_pitch_yaw_feeder/Core/Src/LCD_CAP) | LCD, touch and drawing drivers for the capacitive touchscreen. |
| [`eez-projects/FYP_UI_2.0/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/eez-projects/FYP_UI_2.0) | EEZ Studio project for the touchscreen UI. |
| [`kicad_files/Dart_launcher_robot_pcb/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/kicad_files/Dart_launcher_robot_pcb) | KiCad files for the dart launcher circuit board, 20 files. |
| [`docs/`](https://github.com/nusrobomaster/Dart-FYP/tree/2117f89d11b94ecd45149012e72bd87d935d94f4/docs) | Jekyll site titled "ASI-403 Dart Interim Report". `_config.yml` lists subsystem, launcher, pitch and yaw pages under `exclude`, so look for those files in the repository. |
| [`DM_motor_Dev_A/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/DM_motor_Dev_A/Core/Src/main.c) | Bench test for one DM4310 motor: multi-turn position by counting wraps, with position and speed modes. |
| [`test_brushed_dc_motor/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/test_brushed_dc_motor/Core/Src/main.c) | Bench test for the brushed pitch motor. Reads a TIM2 encoder at 2400 counts per turn and prints the angle over USB. |
| [`prototype4/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/prototype4/Core/Src/main.c) | Prototype with nine tasks and separate motor headers (`motor_dm.h`, `motor_servo.h`, `motor_brushed.h`, `motor_safety.h`). |
| [`prototype3/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/prototype3/Core/Src/main.c) | LVGL screen, HX711 load cell and one DM4310. Sets tension by load cell reading. |
| [`prototype2/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/prototype2/Core/Src/main.c) | The same load cell logic with a motor on CAN IDs 0x200 and 0x203 and a simple text display. |
| [`learning_rtos/Core/Src/main.c`](https://github.com/nusrobomaster/Dart-FYP/blob/2117f89d11b94ecd45149012e72bd87d935d94f4/learning_rtos/Core/Src/main.c) | Early FreeRTOS practice project with remote control, load cell and display. `prototype1` is a similar early step. |

## To run it on your robot

- Motor IDs: all DM motors must report on CAN ID 0x00 and have different low 4 bits in their IDs. Matching is in `main.c`. The place where the IDs are set was not shown; look for the definitions of `dm_yaw_motor`, `dm_feeder_motor` and `dm_launching_motor`.
- Pitch wiring, listed in `main.c`: up PB1, down PC3, PWM PB0 (TIM3_CH3), encoder PA0 and PA1 (TIM2), endstops PA2 (45 deg) and PA3 (35 deg).
- Launcher and feeder wiring, listed in `main.c`: feeder servos PD12, PD13, PD14 and release servo PD15 (all TIM4), lock status PI0, feeder endstop PI5, launcher endstop PH12.
- Feeder angles in `launcherTask.h`: start at `POS_DEG_1_0` = 180 deg, step `POS_DEG_INC` = 60 deg. Trim with `POS_1_TUNING` to `POS_3_TUNING`; `POS_4_TUNING` is unused there. Some angles are set by hand, such as `POS_RAD_2_1_0` = 6.24 rad.
- Launcher travel in `launcherTask.h`, in motor radians from the endstop: `LAUNCHER_REVERSE_POS_TARGET` 30, `PAUSE_1_DIST` -10, `PAUSE_2_4DIST` -9.5, `PAUSE_3_DIST` -11.5275772. Measure these again for a different mechanism.
- Servo angles in `launcherTask.h`: release 11 deg, rest 100 deg, feeder unload 30, 45 or 50, and 35 deg. `servo_set_angle` in `launcherTask.c` assumes 270 deg servos with 500 to 2500 us pulses.
- Gains in `launcherTask.h`: launcher position PID 33.0, 0.01, 0.5; feeder motor KP 15 and KD 1.5; `LAUNCHER_REVERSE_TOR` 1.3. Speed limits are 4 rad/s for feeding and 10 rad/s for the shot, set in `launcherTask.c`.
- Load cell, prototypes only: `RAW_ZERO` (-246337) and `RAW_KNOWN` (-141436 at 1000 g) in each prototype `main.c` belong to one sensor. Calibrate your own.

## Worth reusing

- `servo_set_angle` in `launcherTask.c`: clamps an angle and writes the pulse width. Needs only an STM32 HAL timer that counts in 1 us steps.
- Multi-turn DM4310 control in `DM_motor_Dev_A/Core/Src/main.c`: counts position wraps and switches between speed and position mode. Needs `bsp_damiao`.
- LVGL port in `prototype3/Core/Src/main.c`: `lvgl_port_init`, `my_flush_cb` and `touch_read_cb`. Needs LVGL and the `LCD_CAP` drivers on SPI4.
- Load cell tensioning in `prototype2/Core/Src/main.c`, `StartTask04`: drives the motor until the reading is 1000 g plus or minus 50 g. Needs `hx711.h` and FreeRTOS queues.
- Pin list in the header of `Implement_pitch_yaw_feeder/Core/Src/main.c`: a ready wiring plan for a dart launcher on Dev Board A.

## Watch out

- The feeder motor gets a 180 deg position command at start-up in `launcherTask.c`, before the 15 s wait and before any remote switch is checked. Keep hands clear at power-on.
- Unless `TESTING_WOUT_YAW` and `TESTING_SERVO` are both set, `WAIT` in `launcherTask.c` goes to `FIRING` even if the UI dart count is 0. It also resets `dart_count`, so the cycle can repeat while the switch is on. `dart_count > 0` bypasses the lock check.
- In `SEEK_LOCK_CW`, the lock timer does not restart if the lock signal drops and returns, so a brief early contact can count toward the 2000 ms. The comment beside it says 300 ms.
- Test behavior depends on `TESTING`, `TESTING_FEEDER`, `TESTING_SERVO`, `TESTING_WOUT_YAW` and `LAUNCH_CONTROL`. Their values were not shown. Only `LAUNCH_CONTROL == 2` can compile: `reverse_pos_pid` is declared only then but used without guards.
- The launcher PID assumes a fixed 10 ms step (`dt = 0.01f`), but the visible end of the loop waits only 1 tick. Check the real loop time before you reuse or change the gains.
- `ctrl_motor` in the prototypes and test projects fills only bytes 4 and 5 of the 0x200 frame. The other bytes are uninitialized, so other ESCs that listen to 0x200 could get random current commands.
- Names and notes conflict in the main project: the pitch endstop flags are called `op_sen_yaw_45deg` and `op_sen_yaw_35deg`, and the pin list says the pitch encoder needs 5 V in one place and 3.3 V in another.
- PA0 and PA1 are the lock pins in `prototype3` and `prototype4`, but the pitch encoder in the main project. The repository states no license for its own code, and at least three projects carry a full LVGL copy.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
