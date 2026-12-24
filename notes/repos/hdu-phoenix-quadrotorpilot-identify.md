# QuadrotorPilot_identify: ArUco landing for PX4, PHOENIX (Hangzhou Dianzi University)

<!-- source: https://github.com/HDU-PHOENIX/QuadrotorPilot_identify -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: C++ program that lands a PX4 drone on an ArUco marker, using a LicheeRV Nano board, a GC4653 camera and MAVLink 2 velocity setpoints. -->

C++ program from team PHOENIX that lands a PX4 quadrotor on an ArUco marker. It runs on a LicheeRV Nano board with a GC4653 camera and sends velocity setpoints over MAVLink 2. The README lists one verified hardware setup but gives no landing accuracy or flight results.

[Repository](https://github.com/HDU-PHOENIX/QuadrotorPilot_identify) · C++ · PHOENIX (Hangzhou Dianzi University) · license: not stated · last change 2026-11-13

## What you need

- LicheeRV Nano board, 64-bit RISC-V Linux with musl
- GC4653 image sensor, 1280x720 at 60 FPS
- PX4 flight controller with TELEM2 free, 3.3 V TTL UART at 230400 baud, 8N1
- RISC-V musl cross-compiler that matches the board image
- LicheeRV Nano SDK
- OpenCV 5 built for the Nano
- Nano runtime libraries
- A PC for cross-compiling and for the Python calibration script
- RC transmitter that can take over from the program

## Build and run

1. Read `QUICK_START.md` first. It covers new board setup, dependencies, cross-compiling, camera checks and the first run.
2. On the PC, set `TOOLCHAIN_BIN`, `SDK_ROOT`, `OPENCV_DIR` and `BOARD_LIBS`, then run `./build_nano.sh` in the project root.
3. Copy `build-nano/landing`, `build-nano/lib/` and `config/camera_config.yaml` to one project directory on the board, for example `/root/my_project/`.
4. Wire Nano UART1 (`/dev/ttyS1`) to PX4 TELEM2 with TX and RX crossed and a common ground. Set both sides to 230400 baud and check with `mavlink status` on PX4.
5. On the board, check that `/mnt/data/sensor_cfg.ini` uses a GC4653 720P mode the image supports. The verified mode is `GCORE_GC4653_MIPI_720P_60FPS_10BIT`.
6. Run `camera_720p_capture` and `vpss_fps_test` to check the camera and the scaling to 320x180.
7. Remove the propellers and set `mavlink_enable_motion: 0` for bench tests. Test the UART link as described in `test/README.md`, then close the test program.
8. Run `landing`. Enable motion in stages only after the link, velocity directions, Offboard state and link-loss protection are checked without propellers.

## Where things are

| Path | What is there |
|---|---|
| [`QUICK_START.md`](https://github.com/HDU-PHOENIX/QuadrotorPilot_identify/blob/main/QUICK_START.md) | Setup, build and first-run guide for a new board |
| [`build_nano.sh`](https://github.com/HDU-PHOENIX/QuadrotorPilot_identify/blob/main/build_nano.sh) | Cross-compiles the program and packs the runtime libraries; `run.sh` is a shorter way to call it |
| `config/camera_config.yaml` | Camera intrinsics, distortion, ArUco and MAVLink settings |
| `src/state_machine.*` | Landing state machine |
| `src/detector.*` | ArUco detection |
| `src/pose_solver.*` | Pose solving |
| `src/communicate.*` | MAVLink serial link to PX4 |
| `src/camera.*` | Camera input through the Nano's native VI and VPSS hardware |
| [`camera_calibration/`](https://github.com/HDU-PHOENIX/QuadrotorPilot_identify/tree/main/camera_calibration) | `capture.cpp` takes calibration images on the board; `calibrate.py` computes the calibration on a PC |
| [`test/`](https://github.com/HDU-PHOENIX/QuadrotorPilot_identify/tree/main/test) | UART, camera and VPSS test programs, with a README on UART testing |

## Good to know

- The program does not arm, take off or switch to Offboard mode. Before the first test, confirm that the RC transmitter can take over and that Offboard-loss protection is set up in PX4.
- On exit the program sends zero velocity. The README warns that this does not land or disarm the drone, or guarantee a hover.
- With `mavlink_enable_motion: 1` the state machine can command non-zero velocity.
- Velocity setpoints go out at 20 Hz. The program reads back the PX4 heartbeat and messages for relative height and optical-flow distance.
- Only the Nano's native VI/MPI camera interface works. PC cameras, `/dev/video*` devices and video files are not supported.
- The OpenCV build and other external dependencies are not in the repository. The build stops if it finds an x86_64 compiler, a PC build of OpenCV or incomplete Nano libraries.
- Only one program can use `/dev/ttyS1` at a time, so stop `landing` before a UART test and the reverse.
- After a change of board image, SDK, sensor settings or serial port mapping, repeat the separate camera and MAVLink tests before running the main program.
- No license is stated. The README does not name a RoboMaster season or task, the marker size, the PX4 version or the detection frame rate.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
