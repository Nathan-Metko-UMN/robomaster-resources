# DmImu: DM-IMU-L1 classic CAN driver module for LibXR / XRobot (GUET PLDX)

<!-- source: https://github.com/GUET-PLDX/DmImu -->
<!-- section: embedded/drivers -->
<!-- about: LibXR / XRobot C++ module by GUET PLDX that reads the DM-IMU-L1 over classic CAN and publishes angular rate, acceleration, attitude and temperature topics. -->

C++ module from GUET's PLDX team that reads a DM-IMU-L1 six-axis IMU over classic CAN and publishes angular rate, acceleration, attitude and temperature as LibXR topics. The team's sentry uses it to measure the large yaw axis. Host tests are included; the README still lists checks to do on real hardware.

[Repository](https://github.com/GUET-PLDX/DmImu) · C++ · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-12-16

## What you need

- DM-IMU-L1 inertial measurement unit; protocol follows user manual V1.4 for device firmware 2.1.0.0
- Main controller with a classic CAN port; the IMU defaults to 1 Mbit/s
- LibXR and the XRobot framework, with a BSP that sets CAN baud rate and hardware filters
- Vendor's USB companion software for calibration; also used to set CAN mode, IDs and active reporting
- Host tests: CMake, Ninja, CTest and a LibXR source tree
- Python 3 for the BSP's `tools/lint_member_order.py` check

## Build and run

1. Set the IMU's communication type to CAN. Default IDs are `0x001` for requests and `0x011` for data. Saved ID or baud rate changes take effect after a restart.
2. Check out the module through XRobot into `Modules/GUET-PLDX/DmImu/` in your BSP. The BSP's `xrobot.lock` records the module commit.
3. Set the CAN baud rate and hardware filter in the BSP; the module does not change the shared port's settings.
4. Add an instance to the XRobot YAML with `module: GUET-PLDX/DmImu`, your registered CAN name (for example `can3`), `rotation`, topic names, `can_id` and `mst_id`.
5. Leave `poll_period_ms` at 10 to poll at about 100 Hz. Use `0` only if the IMU reports on its own, with acceleration (bit3), angular rate (bit2) and the chosen attitude (Euler bit1, quaternion bit0) enabled.
6. Let the XRobot monitor call `OnMonitor()`, or call `Update()` regularly from the owning task. For three streams at 1 kHz, use a 1 ms monitor period.
7. Configure tests from the BSP root: `cmake -S Modules/GUET-PLDX/DmImu -B build/dm_imu_host -G Ninja -DLIBXR_SOURCE_DIR="$PWD/Middlewares/Third_Party/LibXR"`
8. Build and run them: `cmake --build build/dm_imu_host -j 8`, then `ctest --test-dir build/dm_imu_host --output-on-failure`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GUET-PLDX/DmImu/blob/main/README.md) | Chinese documentation: parameters, topics and units, CAN decoding, diagnostics, YAML example, test commands |
| [`DmImu.hpp`](https://github.com/GUET-PLDX/DmImu/blob/main/DmImu.hpp) | The module source, in a single C++ header |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/DmImu/blob/main/CMakeLists.txt) | CMake file used by the README's host test build |
| [`tests/`](https://github.com/GUET-PLDX/DmImu/tree/main/tests) | Tests for decoding, byte order, rotation, timeouts, queue overflow and simulated 1000 Hz reporting |
| [`.github/`](https://github.com/GUET-PLDX/DmImu/tree/main/.github) | GitHub configuration; contents not listed |

## Good to know

- Units: angular rate in rad/s, acceleration in g (9.80665 m/s^2), Euler angles in radians (ZYX), quaternion as WXYZ, temperature in degrees C. Topic types and units match the ImuLink module, so it can replace that one.
- Attitude comes from either Euler (default) or quaternion frames, never both. The manual does not spell out the quaternion bit layout, so compare captured frames with known attitudes before choosing `QUATERNION`.
- CAN frames carry no device sample time. Topics are stamped with the MCU receive time, no `time_sync` topic is published, and the measurements are not guaranteed to be from the same instant.
- The receive pool holds 16 frames and each `Update()` handles at most 16. Overflow drops new frames; watch `GetDroppedFrames()`. `IsOnline()` needs valid acceleration, angular rate and selected attitude frames, each within `online_timeout_ms` (default 100 ms).
- Registers: `WriteRegister()` returning `OK` only means the local driver accepted the frame; check `GetLastResponse()` for the device's ack. Write `0x20=1` to enter settings, `0xFE=0` to save, `0x20=0` to exit. The module never saves settings itself.
- The team's sentry runs the IMU on CAN3 with IDs `0x70`/`0x71` and 500 Hz active reporting. Another robot needs its own `rotation`, IDs, CAN port and topic names.
- The default data ID `0x011` equals the control ID of the team's large yaw DM4310 motor. Check for ID conflicts before sharing a bus.
- Still to be verified on hardware, per the README: CAN wiring, configuration, real quaternion packing and mounting direction. Confirm axis signs with known movements.
- No license is stated. The repository was created and last changed on 2026-12-16. The README gives no firmware build or flash steps; those depend on your BSP.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
