# RM2027-AutoAim: sentry and infantry auto-aim with MPC aim planning, 2027 season

<!-- source: https://github.com/SHM-white/RM2027-AutoAim -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for 2027 sentry and infantry robots, based on Tongji's sp_vision_25, with MPC aim planning, a live debug GUI, calibration tools and Jetson CUDA notes. -->

C++ vision software that detects and tracks targets and plans gimbal motion with MPC, for sentry and infantry robots, plus a power rune debug program. Published by GitHub user SHM-white; the team is not named. Based on Tongji's sp_vision_25. Four programs build by default, and the code was still changing in December 2026.

[Repository](https://github.com/SHM-white/RM2027-AutoAim) · C++ · 2027 · license: MIT · last change 2026-12-22

## What you need

- CMake 3.21 or newer
- C++ compiler
- NVIDIA Jetson with CUDA for the documented inference setup (`docs/jetson-cuda-build.md`)
- Gimbal controller that speaks the repository's AB serial protocol
- Camera (model not stated in the README)
- Dependencies installed by `scripts/setup/install_dependences.sh`
- Optional: VS Code with CMake Tools, PlotJuggler

## Build and run

1. Install dependencies with `scripts/setup/install_dependences.sh`, and read `docs/jetson-cuda-build.md` for Jetson inference setup.
2. Set robot parameters in `configs/`, for example `configs/sentry.yaml`. `ipc_socket_path` sets the socket shared with the decision process.
3. From the project root, configure and build Debug: `cmake --preset default`, then `cmake --build --preset default`. Output goes to `build/`.
4. For Release: `cmake --preset release`, then `cmake --build --preset release`. Output goes to `build-release/`.
5. Start the sentry program: `./build/sentry configs/sentry.yaml`. Vision and decision processes can start in either order.
6. Build test and calibration tools one at a time, for example `cmake --build --preset default --target calibrate_camera`. Other targets: `capture`, `gimbal_test`, `detector_verify`, `gimbal_mpc_response_test`.
7. Run the hardware-free tests: `cmake -S tests/contracts -B build/contracts -DCMAKE_BUILD_TYPE=Debug`, `cmake --build build/contracts --parallel 8`, `ctest --test-dir build/contracts --output-on-failure`.
8. For start at boot, point the desktop autostart entry's `Exec` at the absolute path of `scripts/deploy/autostart.sh`, which calls `scripts/deploy/watchdog.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/SHM-white/RM2027-AutoAim/tree/main/src) | Entry points: `sentry`, `standard_mpc`, `auto_aim_debug_mpc`, `auto_buff_debug_mpc`; old programs in `src/archive/` are not built |
| [`tasks/`](https://github.com/SHM-white/RM2027-AutoAim/tree/main/tasks) | Algorithm code |
| `io/gimbal/` | AB serial protocol link to the gimbal |
| `io/uds/` | Unix domain socket link to the decision process |
| [`configs/`](https://github.com/SHM-white/RM2027-AutoAim/tree/main/configs) | Robot parameters, and PlotJuggler layouts in `configs/plotjuggler/` |
| `calibration/README.md` | Chessboard calibration and image plus quaternion capture |
| `docs/protocols/gimbal-ab.md` | AB protocol fields and where each value comes from |
| `docs/vision-nav-decision-interface.md` | Socket interface between vision and decision |
| `docs/debugging/auto-aim-mpc-gui.md` | Guide to the live MPC debug GUI |
| `docs/debugging/gimbal-mpc-response.md` | Gimbal response test: rectangular trajectories, plots, data export |
| `docs/2027-vision-migration.md` | Where to replace recognition parts for the new season |
| `docs/upstream-guide.md` | Algorithm description kept from the upstream project |

## Good to know

- Safety: `auto_aim_debug_mpc` moves the gimbal by default. Pass `--enable-control=false` to only receive feedback. Its fire flag is always off.
- The gimbal link uses this project's AB serial protocol, so another robot needs matching embedded firmware or a rewritten `io/gimbal/`. The README does not link to any firmware.
- Vision and decision talk over an AF_UNIX SOCK_SEQPACKET socket, by default `/tmp/rm_sentry/vision.sock`. The watchdog script no longer loads a ROS environment.
- The old infantry, drone and C board sentry programs are archived and not built. `-DENABLE_LEGACY_CBOARD=ON` restores only the old CAN/UART transport and `CommandGener`, not those programs.
- The `default` preset is a Debug build with 4 parallel jobs; `release` uses 8. Use `release` when you need optimized code.
- `BUILD_TESTING` is off by default. Turning it on adds only three hardware-free contract tests; hardware tests must be built by target name.
- The README gives no accuracy, frame rate or latency results, and does not name the camera, Jetson model or operating system version. Check `docs/` and `configs/` for these.
- The README only covers build, structure and communication. Algorithm explanations are in `docs/upstream-guide.md`, which comes from the upstream project.
- MIT license: reuse and changes are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
