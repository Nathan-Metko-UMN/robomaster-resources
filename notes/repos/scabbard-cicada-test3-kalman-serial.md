# Test3_Kalman_Serial: EKF tracking and gimbal serial exercise, Zhejiang University

<!-- source: https://github.com/scabbard-cicada/Test3_Kalman_Serial -->
<!-- section: vision/tutorials -->
<!-- about: Zhejiang University training exercise: write an EKF on polar measurements and a serial protocol to aim a GM6020 from an STM32F407 C board, with a simulated board for use without hardware. -->

Auto-aim training test from the Zhejiang University RoboMaster algorithm group. A ROS 2 program estimates a target from polar measurements with an EKF and sends yaw commands over serial to an STM32F407 that turns a GM6020 motor. The tracker and serial protocol are left for the trainee to write; the firmware is complete.

[Repository](https://github.com/scabbard-cicada/Test3_Kalman_Serial) · C · RoboMaster algorithm group (Zhejiang University) · license: not stated · last change 2026-10-12

## What you need

- Computer with ROS 2 and colcon (distribution not stated in the README)
- Ninja, used by the build script
- Foxglove in a browser for visualization
- Optional: RoboMaster C board (STM32F407)
- Optional: GM6020 motor
- Optional: serial link to the C board, for example `/dev/ttyUSB0`

## Build and run

1. Read `QUESTION.md` first, then the `docs/` files in the order it gives.
2. Check the environment with `bash check_env.sh`; it prints repair commands for missing dependencies.
3. Build with `./compile.sh`, then run `source install/setup.bash`.
4. Without hardware: `ros2 launch tracker_launcher tracker.launch.py mcu:=fake`.
5. With a C board: wire, build and flash it per `lower_computer/gimbal_fw/README.md`, then run `ros2 launch tracker_launcher tracker.launch.py mcu:=real port:=/dev/ttyUSB0` with your own port name.
6. Open https://app.foxglove.dev, connect to `ws://localhost:8765` and import `src/tracker_launcher/foxglove/target_tracker_layout.json`.
7. Unit tests: `colcon test --packages-select target_tracker gimbal_serial_driver`, then `colcon test-result --verbose`.
8. With the launch running, use a second terminal for `ros2 run tracker_launcher verify_serial.py`, then `verify_ekf.py` and `verify_gimbal.py` the same way.

## Where things are

| Path | What is there |
|---|---|
| [`QUESTION.md`](https://github.com/scabbard-cicada/Test3_Kalman_Serial/blob/master/QUESTION.md) | The assignment: tasks, files to change, build and run steps, submission rules |
| `docs/Part_of_Architecture.md` | Overall architecture and the purpose of the exercise |
| `docs/Part_of_Frames.md` | Coordinate frames, angle conventions, hardware, fake and real modes |
| `docs/Part_of_KF.md` | Linear Kalman filter lesson |
| `docs/Part_of_EKF.md` | EKF with polar measurements |
| `docs/Part_of_Communication.md` | Latency, feedforward and the safety state machine |
| `docs/Part_of_Serial.md` | Serial protocol C1/C2, CRC and stream parsing |
| `src/target_tracker/` | EKF and gimbal command code; trainee edits this |
| `src/gimbal_serial_driver/` | Serial driver and the `fake_mcu` software controller; trainee edits the protocol |
| `src/virtual_locator/` | Replays polar measurements as the sensor input |
| `src/tracker_launcher/` | Launch file, Foxglove layout and three check scripts |
| `lower_computer/gimbal_fw/` | Complete CubeMX firmware project, with its own README |

## Good to know

- This is an exercise, not a finished auto-aim system. The unit tests are expected to pass only after the trainee completes the algorithm files.
- Input is a replay of range and angle (r, theta) measured from a fixed station. The README describes no camera or armor plate detector.
- The onboard computer predicts a lead and sends a yaw angle. The README mentions no pitch axis or shooter control.
- The firmware uses cascaded PID to drive the GM6020 and reports the measured motor angle back over serial.
- `fake_mcu` emulates the board through a pseudo-terminal and runs the same control code as the firmware, so most of the work can be done without hardware.
- The README gives no ROS 2 distribution, operating system version or measured tracking results. Check `check_env.sh` and `QUESTION.md` for version details.
- Wiring, flashing, indicator lights, PID tuning and safety notes are in `lower_computer/gimbal_fw/README.md`, which was not read for this note.
- No license is stated, so reuse terms are unknown; ask the authors before copying code.
- The README is in Chinese, so the assignment and seven lessons will probably need translation.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
