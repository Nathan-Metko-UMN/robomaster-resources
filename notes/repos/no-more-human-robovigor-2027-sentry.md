# RoboVigor 2027 RMUL 3V3 autonomous sentry: main software repository

<!-- source: https://github.com/no-more-human/robovigor-2027-sentry -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: RoboVigor's 2027 RMUL sentry software: ROS 2 Humble on two Jetson Orin Nanos with auto-aim, Point-LIO navigation, py_trees decisions and a Gazebo simulation. -->

ROS 2 software for RoboVigor's fully autonomous sentry for the 2027 University League (RMUL 3V3). It covers auto-aim, dual-sensor navigation, behavior tree decisions, serial links and simulation. It is an early baseline: the README says each package lists its current shortcomings.

[Repository](https://github.com/no-more-human/robovigor-2027-sentry) · Python · RoboVigor · 2027 · license: not stated · last change 2026-12-23

## What you need

- 2x Jetson Orin Nano 8GB, JetPack 6.2.1
- ROS 2 Humble, run through Docker Compose
- Daheng USB3 camera with ARM64 Galaxy SDK (`libgxiapi.so`, `gxipy`)
- Livox Mid-360S lidar
- Odin1 Lite sensor
- 5-port gigabit switch inside the robot
- 2x STM32 controllers: one gimbal, one chassis (chassis side also carries referee system data)
- Chassis with four omni wheels, plus a large and a small yaw axis
- `.onnx` armor plate detection weights

## Build and run

1. Simulation container: `docker compose -f docker/docker-compose.yml --profile dev-sim run --rm dev-sim`
2. Inside it: `colcon build --symlink-install && source install/setup.bash`, then `ros2 launch sentry_sim sim_nav_decision.launch.py robot_color:=red`
3. In a second terminal run `ros2 run sentry_sim mock_referee_panel.py` and type `start`, `lowhp`, `weaken` or `hit42` to watch the decision tree react.
4. On both Jetsons, while online: set `net.core.rmem_max=26214400`, copy `scripts/host/99-robovigor.rules` to `/etc/udev/rules.d/`, then reload and trigger udev.
5. Build images: `docker compose -f docker/docker-compose.yml --profile vision build` on Nano-A; use `--profile nav` on Nano-B.
6. On Nano-A: install the Galaxy SDK, add the `.onnx` weights, run `scripts/build_trt_engine.sh` to make an FP16 `.engine`, and put camera intrinsics and extrinsics in `sentry_autoaim.yaml`.
7. Start with the same compose file: `--profile vision up -d` on Nano-A, `--profile nav up -d` on Nano-B. Check `docker logs` for `capture=direct_galaxy` and run `ros2 topic hz /gimbal/state`.
8. Last step before a match: `sudo bash scripts/host/setup_dual_nano_net.sh --role <nano-a|nano-b> --iface enP8p1s0`. It disables wireless and enables start at boot.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Overall system architecture |
| `docs/jetson_deploy.md` | Full deployment guide for the two Jetsons |
| `docs/serial_protocol.md` | Serial protocol to the STM32 boards (0xA5 frames) |
| `docs/frames_and_tf.md` | Coordinate frames and TF tree |
| `src/rv_autoaim/` | Armor plate detection, PnP, EKF for spinning targets, trajectory and fire control; camera input is in src/rv_camera/ |
| `src/rv_serial/` | CRC8/CRC16 framing, receive state machine, gimbal and chassis bridges |
| `src/sentry_perception/` | Fuses both sensors' point clouds as the large yaw turns and filters out the robot body |
| `src/sentry_localization/` | Point-LIO odometry and ICP relocalization at match start |
| `src/sentry_navigation/` | 2027 field map, keepout zones, Theta* and MPPI (omni) settings, twist_mux |
| `src/sentry_decision/` | Python py_trees behavior tree: standby, clear weakened state, retreat, counterattack, hold points |
| `src/sentry_sim/` | Gazebo 2027 field, omni wheel and sensor plugins, mock referee panel |
| [`tools/`](https://github.com/no-more-human/robovigor-2027-sentry/tree/main/tools) | CAD mesh simplification, camera calibration, keepout mask editor, virtual serial port |

## Good to know

- No license is stated, so ask the team before reusing code.
- Work is split by board. Nano-A (192.168.10.1) runs auto-aim and the gimbal link; Nano-B (192.168.10.2) runs navigation, decisions and the chassis link. They share wired Ethernet with `ROS_DOMAIN_ID=1`.
- The four `rv_*` packages do not depend on navigation. The team plans to move them to its infantry and heavy robots by changing only YAML parameters.
- Without the larger UDP receive buffer, nodes fail with `rmw handle is invalid`, because CycloneDDS needs at least 4 MB.
- By default auto-aim reads the camera directly. Pass `direct_capture:=false` if you need the `/camera/image_raw` topic.
- The design assumes 2027 RMUL rules: no operator, a fixed 750 projectiles, the small dot-matrix armor plate, and a return to the supply zone to clear the weakened state after revival. Trajectory code uses 23.5 m/s muzzle speed.
- The README gives no measured results for hit rate, latency or localization accuracy, and does not show that the stack has run in a match.
- The STM32 firmware is not among the listed folders. Another robot needs firmware that follows `docs/serial_protocol.md`, plus its own URDF, camera calibration and IP settings.
- Auto-aim simulation needs a separate project, `ForgetWW520/rm_aim_sim`, connected through the bridge in `sim/rm_aim_sim/`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
