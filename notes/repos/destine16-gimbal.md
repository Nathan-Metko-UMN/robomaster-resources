# Destine16/Gimbal: STM32F405 yaw/pitch gimbal firmware with vision input and system ID

<!-- source: https://github.com/Destine16/Gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F405 firmware for a two-axis GM6020 gimbal with BMI088 feedback, USB CDC vision commands, listed PID gains, and system ID tools with logged data. -->

Firmware for a two-axis gimbal that closes yaw and pitch loops on BMI088 IMU feedback, drives two GM6020 motors, and takes angle offsets from a vision computer over USB CDC. It includes a sentry-style target hold mode and logged tuning tests. Team, season and exact robot are not stated.

[Repository](https://github.com/Destine16/Gimbal) · C · license: MIT · last change 2026-05-28

## What you need

- STM32F405 main controller (J-Link device name `STM32F405RG`)
- BMI088 IMU
- 2x GM6020 motors on CAN2: yaw ID 2, pitch ID 4
- J-Link probe for flashing over SWD and for RTT data capture
- Vision computer connected by USB CDC
- CMake with presets; the compiler version is not stated
- FreeRTOS for the firmware tasks
- Python virtual environment `.venv-host` with `host_tools/requirements.txt`

## Build and run

1. Check motor IDs, directions and pitch limits in `Application/robot_def.h` and `Application/gimbal/gimbal_params.c`.
2. Configure the normal firmware: `cmake --preset Debug -DGIMBAL_SYSID_MODE=0 -DVISION_DEBUG_RTT_ENABLE=OFF`
3. Build with `cmake --build --preset Debug`. The output is `build/Debug/Gimbal.elf`.
4. Connect the probe: `JLinkExe -device STM32F405RG -if SWD -speed 4000 -autoconnect 1`
5. In J-Link Commander, enter one per line: `r`, `h`, `loadfile build/Debug/Gimbal.elf`, `r`, `g`, `q`.
6. Install the PC tools: `.venv-host/bin/python -m pip install -r host_tools/requirements.txt`
7. Test motion by keyboard or GUI: `.venv-host/bin/python host_tools/vision_jog_gui.py`. Select the main controller's serial port, not the J-Link's.
8. For system ID, build a preset such as `YawFastMultisineSysid`, capture with `host_tools/gimbal_sysid_rtt_capture.py`, then rebuild with `GIMBAL_SYSID_MODE=0`.

## Where things are

| Path | What is there |
|---|---|
| `Application/robot_def.h` | Motor IDs, directions and limits (shared with gimbal_params.c) |
| `Application/gimbal/gimbal_params.c` | PID gains, output limits and pitch feedforward |
| `Application/cmd/robot_cmd.c` | Mode decisions, vision command handling and system ID hookup |
| `Application/sysid/` | System ID test modes and RTT telemetry frames |
| `Modules/motor/` | GM6020 driver, CAN and the three-loop control |
| `Modules/imu/` | BMI088 driver and attitude task |
| `Modules/vision/` | USB CDC frame parsing and status reply |
| [`host_tools/`](https://github.com/Destine16/Gimbal/tree/main/host_tools) | Python tools for jogging, step commands, RTT capture, analysis and PID optimization |
| `docs/protocol/vision_usb_cdc_protocol.md` | Vision link protocol details |
| `docs/control/pitch_tuning_summary_20260522.md` | Pitch tuning record from 2026-05-22 |
| `docs/control/fast_pid_sysid_workflow.md` | Yaw and pitch fast-response system ID and PID workflow |
| `data/sysid/` | Logged CSV tests, with results in `analysis/` |

## Good to know

- Control chain: angle P, speed PI, current PI, then GM6020 voltage output. Angle Kp / speed Kp / speed Ki are 48 / 3600 / 600 for yaw and 46 / 3100 / 300 for pitch. The current loop uses Kp 0.8, Ki 100.
- Limits: yaw speed 4.8 rad/s, pitch speed 3.4 rad/s, current 3800 raw, voltage 5000 raw. Pitch software travel is about -42 to +42 deg and must stay inside your mechanical hard stops.
- Pitch feedforward is A*sin(theta)+C with A = -1115.8459 and C = -97.4462. It was fitted to this gimbal, so another robot needs its own fit; `PitchStaticFfMapSysid` and `analyze_pitch_static_ff_map.py` do this.
- Vision sends a 10-byte frame: A5 5A, sequence, target_valid, int16 yaw and pitch offsets in 0.0001 rad, CRC16/MODBUS. The firmware replies with a 13-byte status frame holding actual yaw and pitch.
- By default each valid frame's offset is applied once and the new target is held until the next frame, so vision can send at a low rate. With no target the gimbal holds position; scanning code exists but is off.
- Pitch angle comes from the IMU roll axis (`INS.Roll`) and pitch rate from `INS.Gyro[0]`. Positive yaw is counterclockwise from above and positive pitch is camera up. Recheck this mapping if your IMU is mounted differently.
- The author dropped a D term, reference speed feedforward and higher pitch gains because they caused jitter, output saturation or worse static accuracy at +/-3 deg. The README points to test data but gives no error or bandwidth figures.
- On a stall, the firmware clears that axis's PID, backs off a short distance and returns to the no-target state. The README does not mention shooter, chassis, referee system or operator remote support.
- MIT license. The README's pitch optimizer example passes gains 28 / 2800 / 420 and limit 3.6, not the current 46 / 3100 / 300 and 3.4, so change them before use. Host commands use Linux-style paths; Windows users must adapt them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
