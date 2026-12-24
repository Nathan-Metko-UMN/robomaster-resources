# Alistun26_vision_hk: auto-aim for Hikvision cameras, Alistun team, season 2026

<!-- source: https://github.com/chengzi-666-ypo/Alistun26_vision_hk -->
<!-- section: vision/auto-aim -->
<!-- about: Alistun's 2026 auto-aim for a Hikvision MV-CS016-10UC camera, adapted from Tongji's 2025 code, with a documented 14-byte USB serial protocol to the C board. -->

Auto-aim program for an onboard computer, adapted by the Alistun team (Guangdong Business and Technology University) from Tongji SuperPower's 2025 release. It uses a Hikvision industrial camera and talks to the C board over USB serial. The README does not name a robot type or report test results.

[Repository](https://github.com/chengzi-666-ypo/Alistun26_vision_hk) · C · Alistun (Guangdong Business and Technology University) · 2026 · license: not stated · last change 2026-12-24

## What you need

- Camera: Hikvision MV-CS016-10UC with Hikvision 6 mm lens
- C board connected by USB virtual serial port
- Ubuntu 22.04
- GCC 11.4.0, CMake 3.22.1
- OpenCV 4.8.0, Eigen3 3.4.0
- OpenVINO 2025.3.0
- Ceres 2.0.0
- HikRobot camera SDK, libusb 1.0.25
- fmt, spdlog, yaml-cpp, nlohmann-json (apt packages)

## Build and run

1. Install the apt packages listed in the README, then the HikRobot SDK, OpenVINO and Ceres. For other setup details the README refers to Tongji's sp_vision_25 README.
2. In the `Alistun26_vision_hk` folder, build with `cmake -B build .` and then `make -C build -j$(nproc)`. Delete an old `build` folder first.
3. Check that the camera and C board are connected with `lsusb`, and find the serial port with `ls -la /dev/ttyACM*`.
4. Set `serial_port` in `configs/standard_serial.yaml`, for example `/dev/ttyACM0`.
5. Calibrate: take about 50 pictures for each of the two programs with `calibration/capture.cpp`. Images are saved in `assets/img_with_q`.
6. Run `calibration/calibrate_camera.cpp` (gimbal still, board moves) and `calibration/calibrate_robotworld_handeye.cpp` (board still, gimbal moves).
7. From the `build` folder, start with `./mt_standard ../configs/standard_serial.yaml`.
8. Optional start at boot: run `sudo ./install_alistun_service.sh` once, then manage it with `systemctl` as `alistun_vision.service`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/chengzi-666-ypo/Alistun26_vision_hk/blob/main/README.md) | Versions, build and start commands, serial protocol, calibration and boot service (Chinese) |
| [`Alistun26_vision/`](https://github.com/chengzi-666-ypo/Alistun26_vision_hk/tree/main/Alistun26_vision) | Folder holding the project; the README places the code in Alistun26_vision_hk inside it |
| `src/mt_standard.cpp` | Main program (path from README, relative to the project folder) |
| `configs/standard_serial.yaml` | Configuration file, including the serial port |
| `calibration/capture.cpp` | Takes calibration pictures |
| `calibration/calibrate_camera.cpp` | Camera calibration |
| `calibration/calibrate_robotworld_handeye.cpp` | Calibration with a fixed board and a moving gimbal |
| `install_alistun_service.sh` | Installs and starts the boot service |

## Good to know

- Serial link is 115200 baud, 8 data bits, 1 stop bit, no parity. Both directions use 14-byte frames: 0xFF, 12 bytes of payload, 0x0D. The frame layout lists no checksum.
- Computer to C board payload: control (uint8), shoot (uint8), yaw and pitch as little-endian floats in radians, then 2 reserved zero bytes.
- C board to computer payload: quaternion w, x, y, z as little-endian int16 times 10000, muzzle speed as int16 in m/s times 100, mode (uint8), enemy color (uint8).
- Mode values: 0 idle, 1 auto-aim, 2 small power rune, 3 big power rune, 4 outpost. Enemy color: 0 both, 1 red, 2 blue. Your C board firmware must send these.
- CAN is disabled. `quaternion_canid` (0x100) and `bullet_speed_canid` (0x101) remain in the configuration because internal logic still matches their low 8 bits.
- The serial port number can change after a C board reset. The README's fix is to look it up again and edit `serial_port` by hand.
- The README gives no accuracy, frame rate or latency figures, does not explain the algorithm, and does not say which files differ from Tongji's code.
- Folder names in the README are inconsistent (`Alistun26_vision`, `Alistun26_vision_hk`, `Alistun25_vision`), so check paths before running its commands. Only the top level of the file list was available for this note.
- No license is stated. The original project is TongjiSuperPower/sp_vision_25 on GitHub; check its terms as well before reuse.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
