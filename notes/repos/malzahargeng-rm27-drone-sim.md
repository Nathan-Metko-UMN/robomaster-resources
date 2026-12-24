# RM27_drone_sim: PX4 and Gazebo drone navigation simulation, RMUC 2027 field (team not stated)

<!-- source: https://github.com/MalzaharGeng/RM27_drone_sim -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: PX4 and Gazebo simulation of a RoboMaster 2027 drone that flies out, lands, relaunches, returns and lands on an AprilTag using stereo visual-inertial positioning; simulation results only. -->

Simulates the Harrier quadrotor drone in an RMUC field: H-pad takeoff, stereo visual-inertial positioning (VIO), hover and landing in front of the target plate, relaunch, return and AprilTag landing. Full runs pass in simulation only. Armor plate strike and dart intercept are not connected.

[Repository](https://github.com/MalzaharGeng/RM27_drone_sim) · C++ · 2027 · license: not stated · last change 2026-12-19

## What you need

- WSL Ubuntu 26.04 (the accepted test environment)
- ROS 2 Lyrical
- Gazebo Jetty 10.5
- PX4 SITL (pinned source in `PX4-Autopilot/`) and Micro XRCE Agent
- ORB-SLAM3 and AprilTag
- Python, NumPy, OpenCV for offline tests; pyulog to recompute PX4 logs
- Planned flight hardware: MicoAir 743 V2 AIO 35A; 4 x T-MOTOR 1204 6500 KV; 1816 propellers
- Planned onboard computer: Orange Pi CM5 (RK3588S, 4 GB RAM, 32 GB storage)
- Planned sensors: DECXIN stereo camera, OV9281 downward camera (1280 x 800, 120 Hz target), downward ToF

## Build and run

1. Offline check first, on Linux or WSL from the repository root: `python3 -B -m unittest discover -s tests`. Versions and installation are in `docs/OPERATIONS.md`.
2. Run `python3 -B -m unittest` inside `experiments/hpad_joint_20261123/outbound_sitl` and again inside `experiments/hpad_joint_20261123/relaunch_sitl_20261130`.
3. For the full simulation, prepare ORB-SLAM3, the PX4 build and scene assets as listed in `experiments/hpad_joint_20261123/outbound_sitl/FROZEN_INPUTS.md`. PX4 build steps are in `docs/PX4_SOURCE.md`.
4. Go to `experiments/hpad_joint_20261123` and validate the one-way configuration and inputs: `bash outbound_sitl/launch.sh --check`.
5. Start the accepted one-way run (r03): `bash outbound_sitl/launch.sh auto_kf_dual_outbound_training01`.
6. Read `verdict` in `outbound_sitl/runs/<run>/outbound_audit.json`.
7. For relaunch and return (f04), follow `relaunch_sitl_20261130/stage2/REPRODUCE.md`: unpowered precheck, then standalone precision landing, then the full mission.

## Where things are

| Path | What is there |
|---|---|
| `docs/ARCHITECTURE.md` | System structure and source code index |
| `docs/OPERATIONS.md` | Installation, versions and operating manual |
| `docs/PX4_SOURCE.md` | How to build the pinned PX4 source |
| `experiments/hpad_joint_20261123/outbound_sitl/` | One-way flight: launch script, required inputs, tests |
| `experiments/hpad_joint_20261123/relaunch_sitl_20261130/` | f04 mission: relaunch, return, precision landing, tests |
| [`rm27_sim/`](https://github.com/MalzaharGeng/RM27_drone_sim/tree/master/rm27_sim) | Field, Harrier model, camera and AprilTag assets |
| `rm27_sim/models/drone_harrier/hardware.json` | Drone hardware configuration list |
| `docs/HARRIER_HANGAR.md` | Harrier model, camera and tag coordinates |
| `docs/verification/` | Audit results, run indexes and raw records |
| `docs/EXPERIMENTS.md` | Test design and acceptance criteria |
| `docs/VERSIONS.md` | Version history |
| [`PX4-Autopilot/`](https://github.com/MalzaharGeng/RM27_drone_sim/tree/master/PX4-Autopilot) | Pinned PX4 source |

## Good to know

- All results come from PX4/Gazebo simulation. Mass, inertia and thrust use the X500 model and are not calibrated to the real Harrier, so do not carry tuning over to hardware without checking it.
- Control chain: ORB-SLAM3 estimates local pose from simulated stereo images and IMU, PX4 fuses it and follows Offboard setpoints. Gazebo ground truth is recorded separately for audits.
- The default one-way run r03 landed 19.03 cm horizontally from its planned point at the plate. A candidate run reached 2.68 cm, but two other runs in its group aborted, so r03 stays the default.
- The f04 full mission passed two audited runs with the same configuration, with H-pad horizontal errors of 1.36 and 1.51 mm. These are simulation figures.
- For relaunch, the VIO process and map stay alive after motor stop. The drone regains Offboard control only after ground contact, stillness and a consistent position reference are confirmed.
- ToF height assistance is off by default in simulation. When enabled it helps relaunch and final descent, and falls back to normal height control at pad edges, in the blind zone or on stale data.
- Not a one-command setup: local binaries and large generated meshes must be prepared separately. Some offline tests skip without ROS, PX4, Gazebo or the author's local builds and assets.
- For f04, `--check` actually starts the simulation to test Offboard, but does not send ARM. For the one-way run, `--check` validates configuration and inputs.
- No license is stated, so ask the author about reuse terms. Optional v2.3.0 cuts the auxiliary stereo rate to 5 Hz after PX4 takes over position, lowering mean simulation CPU load from 14.16 to 10.91 logical cores.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
