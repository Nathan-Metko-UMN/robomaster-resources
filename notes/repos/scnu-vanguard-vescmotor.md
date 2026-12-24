# VescMotor: VESC brushless ESC CAN driver module for XRobot, Vanguard (SCNU)

<!-- source: https://github.com/SCNU-Vanguard/VescMotor -->
<!-- section: embedded/drivers -->
<!-- about: C++ header module for XRobot/LibXR that drives VESC brushless ESCs over extended CAN, with RPM commands, freewheel, speed/current/duty feedback and offline detection. -->

Single-header C++ module by team VANGUARD (South China Normal University, Foshan Campus) that controls one VESC-firmware brushless ESC over 29-bit extended CAN. It sends speed and freewheel commands and decodes speed, current and duty feedback. It is not tied to one robot type; the example instance is named `fric_0`.

[Repository](https://github.com/SCNU-Vanguard/VescMotor) · C++ · VANGUARD (South China Normal University, Foshan Campus) · license: Apache-2.0 · last change 2026-12-06

## What you need

- Brushless ESC running VESC firmware, set to broadcast CAN `STATUS1` frames
- Brushless motor with known pole pair count (default 7)
- Main controller with a CAN peripheral supported by LibXR (no specific board named)
- LibXR library (version not stated)
- XRobot project that loads modules from a YAML configuration

## Build and run

1. Wire the VESC to the CAN bus, give it a unique node ID, and enable `STATUS1` broadcast in its firmware settings.
2. Add an entry with `module: SCNU-Vanguard/VescMotor` and an `id` such as `fric_0` to the XRobot YAML `modules` list.
3. Under `args`, set `can_bus` (the example uses `can3`) and the `param` block: `esc_id`, `dir` (+1 or -1), `pole_pairs`, `max_mech_rpm`, `offline_timeout_ms`.
4. In the control thread, call `Update()` to load the latest feedback. It returns `ErrorCode::OK` when online and `ErrorCode::NO_RESPONSE` on timeout or before any feedback arrives.
5. Call `SetTargetRpm(mech_rpm)` and then `Send()` to transmit the speed command. Call `Relax()` to send zero current and let the motor coast.

## Where things are

| Path | What is there |
|---|---|
| [`VescMotor.hpp`](https://github.com/SCNU-Vanguard/VescMotor/blob/master/VescMotor.hpp) | The driver, in one C++ header |
| [`README.md`](https://github.com/SCNU-Vanguard/VescMotor/blob/master/README.md) | Chinese and English text: CAN frame tables, constructor parameters, YAML example |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/VescMotor/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/VescMotor/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/SCNU-Vanguard/VescMotor/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- TX frames have DLC 4 and big-endian `int32_t` data: speed on ID `(3 << 8) | esc_id` in eRPM, freewheel on `(1 << 8) | esc_id` with 0 mA.
- RX is `STATUS1` on ID `(9 << 8) | esc_id`, DLC 8: eRPM in bytes 0-3, current in 0.1 A units in bytes 4-5, duty in 0.001 units in bytes 6-7.
- Speeds in the API are mechanical RPM; the module multiplies by `dir` and `pole_pairs` to get eRPM. A wrong `pole_pairs` value makes both the command and the reported speed wrong.
- Defaults: `esc_id` 1, `dir` 1, `pole_pairs` 7, `max_mech_rpm` 10000, `offline_timeout_ms` 200. Targets are clamped to the RPM limit and non-finite inputs become 0.
- The README describes only speed control and zero-current freewheel. It mentions no nonzero current, duty, position or brake commands, and no feedback beyond `STATUS1`.
- `Update()` and the feedback getters must be called from a single control thread. The CAN callback passes data to it through a lock-free snapshot.
- The README gives no build or flash commands, supported board list, LibXR version, VESC firmware version or test results.
- Apache-2.0 license. The repository was created 2026-12-05 and last changed 2026-12-06, so expect little field history.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
