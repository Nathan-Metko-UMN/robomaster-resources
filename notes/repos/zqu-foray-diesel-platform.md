# Diesel platform: C++ hardware and infrastructure layer, Foray (Zhaoqing University)

<!-- source: https://github.com/ZQU-Foray/diesel_platform -->
<!-- section: embedded/drivers -->
<!-- about: C++17 onboard computer library from Foray with hardware-tested Livox and Hikvision drivers, parameters and clocks; ROS 2 output is images only and the USB link to the embedded controller is untested. -->

C++17 base library for a robot's onboard computer by team Foray: clocks, parameters, error codes, and drivers for Livox LiDARs and Hikvision cameras. It is not tied to one robot type. Both drivers are tested on hardware; actuator interfaces, CAN, serial, logging and math modules are not started.

[Repository](https://github.com/ZQU-Foray/diesel_platform) · C++ · Foray (Zhaoqing University) · license: Apache-2.0 · last change 2026-12-14

## What you need

- CMake 3.16 or newer and a C++17 compiler
- yaml-cpp; GTest for tests; Eigen3
- zlib (`zlib1g-dev`), mandatory for the Hikvision driver
- libusb-1.0 (`libusb-1.0-0-dev`), optional, for native USB3 camera control
- ROS 2 Humble, only for the ROS output and workspace build
- Livox SDK2 (optional) with a Mid-360s LiDAR (tested on hardware) or Mid-360 (supported, no hardware test stated)
- Hikvision MVS SDK (optional); cameras tested: MV-CS004-10GC (GigE), MV-CS016-10UC (USB3 control only)
- `diesel_interfaces`, the team's own interface repository
- SDL2, optional, for live preview in the camera tool

## Build and run

1. Core library, no ROS: `cmake -S src/diesel_platform_core -B ~/.cache/diesel-platform-build/platform -DCMAKE_BUILD_TYPE=Release`, then `cmake --build ~/.cache/diesel-platform-build/platform -j"$(nproc)"`.
2. Test the core: `ctest --test-dir ~/.cache/diesel-platform-build/platform --output-on-failure`.
3. Livox driver without the SDK (stub and mock tests): configure `src/diesel_platform_driver_livox` with `-DCMAKE_PREFIX_PATH="$HOME/.cache/diesel-platform-prefix" -DDIESEL_BUILD_DRIVER_LIVOX=OFF`.
4. Real LiDAR: install Livox SDK2 to a private prefix (script `build_livox_sdk2.sh` is in the separate `diesel_ws` repository).
5. Then reconfigure with `-DDIESEL_BUILD_DRIVER_LIVOX=ON -DDIESEL_LIVOX_SDK_PROVIDER=PREBUILT -DLIVOX_SDK2_ROOT=<sdk path> -DDIESEL_LIVOX_BUILD_TOOLS=ON`.
6. Check the LiDAR with `diesel_livox_dump` (writes PCD and a top-view PPM; `--stream` prints points). `diesel_livox_config` reads or sets its IP, pose and host ports.
7. Camera: build with `-DDIESEL_HIKVISION_BUILD_TOOLS=ON` and use `diesel_hikvision_dump` for frame rate and drop statistics; `--view` opens a preview if SDL2 was found.
8. ROS 2 workspace: `rosdep install -y -r --from-paths . --ignore-src --rosdistro humble`, then `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZQU-Foray/diesel_platform/blob/main/README.md) | Build commands, API tables, driver features and status of each module |
| `src/diesel_platform_core` | Core package without ROS: time, parameters, config, frame pools, device interfaces |
| `src/diesel_platform_driver_livox` | Livox Mid-360 and Mid-360s driver |
| `docs/architecture_layers.md` | The three layers (Exchange, Hardware Adapted, Lower Driver) and dependency rules |
| `docs/hal_architecture.md` | Device lifecycle, threads, frame pool and zero-copy limits |
| `docs/driver_deployment.md` | SDK2 build, network, PPS/PTP and runtime setup |
| `docs/driver_livox.md` | Livox packet parsing, framing, time sync, manual tests |
| `docs/driver_hikvision.md` | Hikvision driver design, configuration mapping and timestamps |
| `docs/camera_config.md` | `camera.*` parameter keys and which can change at runtime |
| `docs/net_bootstrap.md` | Automatic network setup for LiDAR and GigE cameras, with rollback |
| `docs/robolink_protocol_review.md` | Field-by-field review of the unconfirmed USB protocol |
| `docs/sdk_packaging_survey.md` | Comparison of how RoboMaster teams package closed camera SDKs |

## Good to know

- This is a library, not a runnable robot program. The README leaves the run step blank until the team's top-level assembly is ready.
- The USB CDC link to the embedded controller has passed offline tests only. The RoboLink protocol is not frozen, and the README forbids using it to drive a gimbal or shooter.
- ROS output publishes `sensor_msgs/Image` only; `PointCloud2` is missing, so LiDAR data does not reach ROS nodes yet. ROS output needs `-DDIESEL_PLATFORM_WITH_ROS=ON` and always makes one deep copy.
- USB3 cameras: the native backend handles discovery and settings without MVS, but not image streaming; `start()` returns `kNotSupported`. Set `DIESEL_HIKVISION_USB3_BACKEND=mvs` to use the MVS backend instead.
- The Hikvision driver accepts only five 8-bit Mono/Bayer formats and rejects other frames. The Livox driver does not support dual-return data.
- GigE capture at 720x540 and 125 Hz was measured to work at MTU 1500; MTU 9014 is recommended but not required.
- Setup tools can bridge network ports, set the host address and MTU, and roll back on failure, with rights requested through polkit. For USB3 cameras without root, copy `99-diesel-usb3vision.rules` to `/etc/udev/rules.d/` and reload udev.
- The emergency stop design (zero chassis speed on timeout, cut shooter power) is described, but the actuator layer it belongs in is listed as not started.
- Apache-2.0 license. The README and the documentation titles it lists are in Chinese. The build directory must be on a local disk if the source is on an SMB share, because symbolic links fail there.

## Known problems and fixes

- **Hikvision USB3 camera (2bdf:0001) without MVS SDK: LIBUSB_ERROR_ACCESS / EACCES for non-root users** The udev rule normally comes with the MVS installer, so without MVS normal users can list the camera but not open it (no write access). Add your own udev rule for idVendor 2bdf giving the plugdev group read and write. In tests, a rule made the camera's nodes readable. ([issue 19](https://github.com/ZQU-Foray/diesel_platform/issues/19))
- **Can a Hikvision MV-CS016-10UC USB3 camera be used without the MVS SDK?** Partly. Over plain libusb, enumeration, the control channel and GenICam reads and writes worked (exposure, gain, frame rate, pixel format). Image streaming was not tested. Avoid 2048 byte READ commands: they hang the camera until it is unplugged. ([issue 22](https://github.com/ZQU-Foray/diesel_platform/issues/22))
- **Livox control command times out, then a late reply corrupts memory or makes a failed command look successful** The SDK was given a pointer to a stack object that was gone after the timeout. Fixed in dev commit 27d2e55 (PR #15) with a heap state slot plus a generation check that rejects late replies. When posted, main did not have the fix, so check your branch. ([issue 11](https://github.com/ZQU-Foray/diesel_platform/issues/11))
- **Ubuntu 22.04: one-step LiDAR/camera network setup is refused through pkexec and also as root** The helper checks POLKIT_ACTION_ID, POLKIT_ACTION_UID and SUDO_UID, but pkexec 0.105 only sets PKEXEC_UID. Check with: pkexec env | grep -E 'POLKIT|PKEXEC|SUDO'. The fix was assigned to PR #18; the thread shows no retest. ([issue 12](https://github.com/ZQU-Foray/diesel_platform/issues/12))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
