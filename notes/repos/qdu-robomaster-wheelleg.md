# Wheelleg: LibXR control module for a wheel-legged chassis (Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/Wheelleg -->
<!-- section: embedded/balance-control -->
<!-- about: C++ LibXR module that controls a five-bar wheel-legged chassis with four DM8009 hip motors and two wheel motors, using LQR gains that vary with leg length. -->

C++ module from QDU-Robomaster that balances and drives a wheel-legged chassis with two five-bar legs. It covers standing, spinning, jumping, stair climbing, reset and the operator's client UI. It is one module of a larger LibXR robot configuration, not a complete firmware project.

[Repository](https://github.com/QDU-Robomaster/Wheelleg) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-23

## What you need

- 4 DM8009 hip motors on CAN, MIT mode, default IDs 1, 2, 4, 3
- 2 RoboMaster wheel motors through `RMMotor`, torque mode, reduction ratio 15.765
- Body IMU publishing through `AtomImuCan`
- Supercapacitor read through `SuperPower`
- Gimbal module publishing `yawmotor_angle` in rad
- LibXR and the `xrobot` command-line tool
- QDU-Robomaster modules: `LegVmc`, `DMMotor`, `RMMotor`, `CMD`, `Referee`, `SuperPower`, `AtomImuCan`, `Gimbal`
- A BSP that registers its CAN buses with `XR_REGISTER`

## Build and run

1. In an XRobot/LibXR project, run `xrobot instance add QDU-Robomaster/Wheelleg` to write an instance with default parameters.
2. List the `CMD`, `Referee`, `SuperPower` and two `RMMotor` instances before Wheelleg in the YAML and enter their ids as its arguments.
3. Set the four `hip_*_can` arguments to CAN names registered by the BSP. Motors may share a bus; the example uses `can1` for the left leg and `can2` for the right.
4. Add the `AtomImuCan` and `Gimbal` modules. The control thread does not start until every subscribed Topic exists.
5. Set the link lengths, `mech_zero`, `wheel_radius`, hip motor IDs and directions, PIDs and `k_poly_coefficient` for your robot.
6. Switch modes by activating `Wheelleg::WheellegEvent::SET_MODE_*` (RELAX, STAND, ROTOR, RESET, JUMP) on the event returned by `GetEvent()`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Wheelleg/blob/master/README.md) | Chinese and English text: control flow, modes, constructor, parameters, Topics and a full YAML example |
| [`Wheelleg.hpp`](https://github.com/QDU-Robomaster/Wheelleg/blob/master/Wheelleg.hpp) | The only C++ source file listed; holds the module |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Wheelleg/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/Wheelleg/tree/master/.github) | GitHub configuration; contents not shown in the listing |
| [`LICENSE`](https://github.com/QDU-Robomaster/Wheelleg/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- The loop runs every 2 ms. In stand, spin and jump, LQR gains are interpolated from left and right leg length, then combined with leg-length and roll PIDs. Reset and stair modes use swing-angle and leg-length PIDs.
- The LQR gains are 40 fitted polynomials with 6 coefficients each. The README gives no robot mass or inertia and no fitting script, so another robot needs its own LQR design and fit.
- Default geometry: links of 0.21 m and 0.25 m, 0 m hip length, 0.15 m base leg length, 0.06 m wheel radius. Base thrust is 115 N per leg and maximum speed is 2.8 m/s.
- Hip torque is limited to +/-35 N·m. Maximum speed drops with leg length and supercapacitor energy; boost raises it by 15% when there is enough energy.
- In stand or spin, a hip motor error, wheel motors not ready, or excess swing angle or pitch relaxes the motors and switches to reset. Lost control switches to relax. Wheel motors count as ready after 2.5 s online.
- Stair mode has no listed mode event: the `STRETCH` command extends the legs, and stair preparation starts after about 200 cycles.
- Not in the README: compiler and board setup, flashing, a tuning procedure, test results, CAD, and the season or robot it was used on.
- Licensed under Apache-2.0. Created 2025-12-10, last changed 2026-12-23. The QDU-Robomaster modules it depends on are separate; check their licenses too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
