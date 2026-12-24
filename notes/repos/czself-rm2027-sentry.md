# czself RM2027 sentry: STM32F407 firmware and ROS 2 navigation while spinning (2027)

<!-- source: https://github.com/czself/rm2027-sentry -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: STM32F407 firmware and ROS 2 Humble navigation for a 15.9 kg omni-wheel sentry that follows paths while spinning, using an inverted Mid-360 lidar. -->

Embedded control firmware and a ROS 2 navigation stack for a 15.9 kg four-omni-wheel sentry that follows planned paths while its chassis spins. The firmware covers chassis, gimbal, vision serial link and referee system data. A camera and vision workspace is included. Published by GitHub user czself; team not stated.

[Repository](https://github.com/czself/rm2027-sentry) · C · 2027 · license: not stated · last change 2026-12-24

## What you need

- STM32F407 main controller (C-Board) running FreeRTOS
- BMI088 IMU
- Livox Mid-360 lidar, mounted inverted on the gimbal
- Four-omni-wheel chassis and two-axis gimbal (motor models not stated)
- Hikvision (Hikrobot) camera, model not stated
- Onboard computer with ROS 2 Humble and Nav2 (computer model not stated)
- Point-LIO and small_gicp_relocalization
- pb_omni_pid_pursuit_controller (Nav2 controller plugin)
- Python 3 for the navigation tools

## Build and run

1. Build the firmware: `cd c-board`, then `./scripts/build.sh`. The README does not give the toolchain or flashing steps.
2. On the onboard computer, start 3D localization and Nav2: `cd nav2027_real`, then `./run_real_nav.sh loc3d`.
3. Find the starting pose on the map: `python3 tools/auto_init_pose_3d.py`.
4. Run the GICP wait script: `python3 tools/wait_for_gicp.py`.
5. Turn on spinning while driving (3.4 rad/s): `ros2 topic pub --once /nav_spin_wz std_msgs/msg/Float32 "{data: 3.4}"`.
6. Set the faster spin used after arrival (5.5 rad/s): `ros2 topic pub --once /nav_idle_spin_wz std_msgs/msg/Float32 "{data: 5.5}"`. It only acts when `/nav_active` and `/gicp_healthy` are both true.

## Where things are

| Path | What is there |
|---|---|
| `c-board/applications/robot/chassis/` | Chassis firmware that splits the target velocity across the four wheels |
| `c-board/tests/host/` | Control logic tests that run on a PC |
| `c-board/docs/navigation/chassis_nav_link.md` | Document on communication between chassis and navigation |
| `c-board/docs/navigation/nav_stack_migration_comparison_20261207.md` | Comparison of navigation stack options |
| `nav2027_real/tools/auto_init_pose_3d.py` | Global start-pose search: 2D wall matching, then 3D KD-Tree check |
| `nav2027_real/tools/spin_cmd_mixer.py` | Node that combines Nav2 translation commands with chassis spin |
| `nav2027_real/perception/` | Localization configuration |
| `nav2027_real/nav2/` | Nav2 configuration, including safety radii and speed scaling |
| `nav2027_real/maps3d/corridor_20261211_040302/` | Scanned 3D point cloud `map_3d_clean.pcd` and 2D map `map_2d_from_3d.pgm/.yaml` |
| `vision_ws/src/ros2_hik_camera/` | Hikvision camera node |
| `vision_ws/src/rm_auto_aim/` | Vision module that processes target observations |
| `vision_ws/src/rm_serial_driver/` | Serial link between onboard computer and main controller |

## Good to know

- Localization chain: Livox Mid-360, Point-LIO, `odom_base_bridge`, `cloud_to_odom`, `small_gicp_relocalization`. Reported median first-fix error is about 5-6 cm on the scanned field map; the map's loop-closure Z jitter is 3.1 cm.
- Command chain: Nav2 controller, `spin_cmd_mixer`, `velocity_smoother`, `collision_monitor`, then `/cmd_vel`. The mixer applies a 0.08 s phase lead so that spinning does not bend the path into arcs or a final spiral.
- The chassis is controlled under a 100 W power limit. The README recommends 3.4 rad/s spin while moving and 5.5 rad/s when holding position.
- The `/scan` slice covers heights of 0.12-1.20 m, which the README says reliably detects the 20 cm raised-area edges of RMUL 2027. The self-filter radius is 0.38 m.
- For another robot, review these size settings: robot radius 0.40 m, inflation radius 0.78 m, stop zone 0.43 m, slowdown zone 0.58 m, approach slowdown distance 1.25 m. The lidar mounting and self-filter radius also need checking.
- The included 2D map is aligned to the RMUL 2027 start zone, red raised area and 3.00 m central combat zone. A different field needs its own 3D and 2D maps.
- The README refers to the RMUL 2027 participant and rules manuals V1.0.0 (2026-10-15). Check settings against any later rules.
- Not stated in the README: dependency installation, ROS workspace builds, flashing, wiring, motor and ESC models, and how to build or run the vision workspace.
- No license is stated, so reuse terms are unknown; ask the author. This repository manages its own `c-board/`; another copy, `RM2027/RM2027/c-board/`, is in a separate Git repository and changes do not sync between them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
