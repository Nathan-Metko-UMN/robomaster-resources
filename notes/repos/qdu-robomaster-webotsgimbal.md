# WebotsGimbal: torque-level gimbal controller for Webots simulation, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/WebotsGimbal -->
<!-- section: autonomy/simulation -->
<!-- about: C++ module that simulates a gimbal's embedded controller in Webots, turning auto-aim targets into pitch and yaw motor torques at 1000 Hz. -->

C++ module from QDU-Robomaster (Qingdao University) that plays the role of the gimbal's embedded controller in a Webots simulation. It takes auto-aim targets and IMU feedback and drives pitch and yaw motors by torque at 1000 Hz. It is one module of a larger stack, not a complete simulator.

[Repository](https://github.com/QDU-Robomaster/WebotsGimbal) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-02

## What you need

- Webots with its C++ API (CI path `/usr/local/webots`; version not stated)
- LibXR built with the Webots backend
- `xrobot` command-line tool to add the module instance
- `QDU-Robomaster/WebotsCamera`, which publishes the simulated IMU topics
- A publisher of `host/target_euler`, such as `QDU-Robomaster/Aimer`
- A Webots world with motors named `target_motor_pitch` and `target_motor_yaw`

## Build and run

1. Add the module to an XRobot project: `xrobot instance add QDU-Robomaster/WebotsGimbal`.
2. In the YAML module list, place the `WebotsCamera` instance and the instance that creates `host/target_euler` (such as `Aimer`) before `WebotsGimbal`.
3. Check that the Webots world has motors named `target_motor_pitch` and `target_motor_yaw`.
4. Adjust `param` in the YAML if needed: four PID sets, inertia, torque limits, `control_period_ms`, `log_interval`, `gyro_topic`, `quat_topic`.
5. Build with the LibXR Webots backend, using the CI flags `-DLIBXR_SYSTEM=webots -DLIBXR_DRIVER=webots -DWEBOTS_HOME=/usr/local/webots`.
6. Use the log lines prefixed `WebotsGimbal ctrl` to plot targets, feedback, error and torque offline. Default is one line per 1000 control cycles; `log_interval: 0` turns them off.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/WebotsGimbal/blob/master/README.md) | Chinese and English text: control chain, sign conventions, parameters, topics, YAML example |
| [`WebotsGimbal.hpp`](https://github.com/QDU-Robomaster/WebotsGimbal/blob/master/WebotsGimbal.hpp) | The only C++ source file listed at the top level; the module itself |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/WebotsGimbal/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/WebotsGimbal/tree/master/.github) | GitHub configuration; contents not listed, but the README mentions CI build flags |
| [`LICENSE`](https://github.com/QDU-Robomaster/WebotsGimbal/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Each axis runs an angle loop, then a rate loop, with target-velocity feedforward, inertia feedforward, and Coulomb and viscous friction compensation. Default angle gains are p = 16 (pitch) and 8 (yaw).
- Default torque limits are 0.035 N·m (pitch) and 0.04 N·m (yaw). These suit the simulated model, so do not copy the gains to a real gimbal.
- Inertia and friction terms match the mass, center of gravity, friction, camera mounting and joint axes of the team's current world. Another gimbal model needs retuning; the README lists no parameter for friction.
- `host/target_euler` is 9 floats: roll, pitch, yaw plus their rates and accelerations, in the same layout as the team's real-robot `HostData::HostGimbalTarget`. Roll is ignored.
- Pitch is positive nose-down and yaw is positive to the left. Check these signs before connecting your own auto-aim code.
- A target with pitch and yaw both exactly 0 means the onboard computer releases the gimbal: PIDs reset and both torques go to zero. It is not a command to point straight ahead.
- If an IMU topic or `host/target_euler` does not exist at construction, the module logs an error and throws `std::runtime_error`. Targets with non-finite values are skipped with a warning.
- The README gives no full build walkthrough, no Webots or LibXR version, no world file and no measured tracking results. The listed files include no world either.
- The README already has English text beside the Chinese. License is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
