# Climber Vision 2026: C++ hero auto-aim with lob-shot video link, 2026 season

<!-- source: https://github.com/Ryon-droid/Climber_Vision_2026 -->
<!-- section: vision/auto-aim -->
<!-- about: C++/OpenVINO vision code for a 2026 hero robot, based on Tongji's 2025 project, with auto-aim, an MPC planner, video replay testing and a lob-shot video link. -->

Vision code for a 2026 hero robot, with entry points for infantry and sentry too. It covers armor plate auto-aim, power rune aiming, multi-camera perception, and a lob-shot video link over a second serial port. The README calls it the team's match code and learning platform; it does not name the school.

[Repository](https://github.com/Ryon-droid/Climber_Vision_2026) · C++ · 2026 · license: not stated · last change 2026-11-14

## What you need

- Ubuntu (version not stated)
- OpenVINO 2025, installed from the official archive
- OpenCV, Eigen3, fmt, spdlog, yaml-cpp, nlohmann-json, libusb-1.0 (from apt)
- GStreamer with the `x265enc` encoder, for the lob-shot video
- Hikrobot (Hikvision) USB camera for auto-aim; a second one for lob shots
- Embedded controller on a main serial port that sends mode and muzzle speed
- Second serial port for lob-shot video

## Build and run

1. Install OpenVINO 2025 from its official guide, then the apt packages listed in README section 1.
2. Run `ls /opt/intel/` and set the matching `OpenVINO_DIR` in four files: the top-level `CMakeLists.txt` and those in `tasks/auto_aim/`, `tasks/auto_buff/` and `tasks/omniperception/`.
3. Build all: `cmake -B build`, then `make -C build/ -j"$(nproc)"`. For one target: `make -C build/ hero -j4`.
4. In `configs/hero.yaml` set `com_port`, `baudrate`, `enemy_color`, `robot_type`, `R_gimbal2imubody`, and the `aim_camera` and `lobshot_camera` blocks.
5. For lob shots, set `lobshot_com_port` in `configs/lobshot.yaml`. With only the aiming camera and main serial port, set `enable_lobshot: false` in `configs/hero.yaml`.
6. Test without hardware on a recorded video: `./build/video_replay_test -c=configs/hero.yaml -v=<video.avi> -o=/tmp/replay_out.mp4`.
7. Check hardware with `./build/camera_test` and `./build/handeye_test`; run hand-eye calibration with `./build/calibrate_handeye`.
8. Start the hero program: `./build/hero configs/hero.yaml`.

## Where things are

| Path | What is there |
|---|---|
| `src/hero.cpp` | Hero main program: detection and tracking loop, planner thread, switching between auto-aim and lob-shot mode |
| [`src/`](https://github.com/Ryon-droid/Climber_Vision_2026/tree/main/src) | Other entry points: infantry.cpp, sentry.cpp, sentry_aim.cpp |
| `configs/hero.yaml` | Main settings: serial port, two cameras, auto-aim, planner, firing limits |
| `configs/lobshot.yaml` | Second serial port, video encoding and image preprocessing settings |
| `tasks/auto_aim/` | Detection, tracking, aiming, firing decision and planner |
| `tasks/auto_aim/target.cpp` | Target model, including the outpost armor plate lock |
| `tasks/auto_buff/` | Power rune detection and solving |
| `tasks/omniperception/` | Multi-camera perception |
| `tasks/lobshot/` | Lob-shot image cropping, simplification, HEVC encoding and packet scheduling |
| `io/lobshot/` | Builds and sends 0x0310 packets on the second serial port |
| [`scripts/`](https://github.com/Ryon-droid/Climber_Vision_2026/tree/main/scripts) | Python tools to send and receive lob-shot packets and to mock the gimbal and lob-shot serial ports |
| [`calibration/`](https://github.com/Ryon-droid/Climber_Vision_2026/tree/main/calibration) | Calibration folder; contents not described in the README |

## Good to know

- Two paths run in parallel. `Aimer` and `Shooter` only draw the debug window. A separate thread runs `Planner` (MPC), which sends the real gimbal and fire commands.
- The two paths use different fire rules, so their fire rates can differ widely. `fire_thresh`, `fire_yaw_tolerance` and `fire_pitch_tolerance` affect real firing; `first_tolerance`, `second_tolerance` and `decision_spin` affect only the debug view.
- Outpost aiming uses 3x3 cost matching to stay on one armor plate and re-anchors quickly after a mismatch, instead of using a fixed plate number.
- Lob-shot mode starts when the embedded controller sends `mode=2` on the main serial port. The program then changes camera and opens the second port; leaving mode 2 reverses this. No ROS sender is needed.
- `use_traditional` in `hero.yaml` has no effect: the hero program always uses the YOLO detector (`yolov8` by default).
- Only `robot_type: "hero"` uses the trajectory model with air resistance. `speed_control: true` uses smoothed measured muzzle speed; otherwise `bullet_speed` applies. A wrong `enemy_color` makes the tracker ignore all enemy robots.
- Video replay uses an identity quaternion and the configured default muzzle speed. It checks detection, tracking and fire decisions, not real gimbal behavior.
- The README gives no accuracy, frame rate or latency results, does not name the onboard computer, and does not document the main serial protocol.
- No license is stated. The code builds on Tongji's 2025 project, `TongjiSuperPower/sp_vision_25`, reusing its tool layer with a rewritten application layer.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
