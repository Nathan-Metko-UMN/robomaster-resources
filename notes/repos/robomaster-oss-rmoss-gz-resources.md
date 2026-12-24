# rmoss_gz_resources: Gazebo model pack for RoboMaster simulation (PolarBear fork)

<!-- source: https://github.com/robomaster-oss/rmoss_gz_resources -->
<!-- section: autonomy/simulation -->
<!-- about: Gazebo SDF model pack with RoboMaster referee system modules, 17 mm and 42 mm projectiles, and the 2019 AI Challenge robot, built as reusable xmacro blocks. -->

Shared SDF models for the rmoss_gazebo RoboMaster simulator: referee system modules, 17 mm and 42 mm projectiles, and the 2019 AI Challenge standard robot. This copy is kept by the PolarBear team of Shenzhen MSU-BIT University. It holds models only, with no control plugins.

[Repository](https://github.com/robomaster-oss/rmoss_gz_resources) · CMake · RoboMaster OSS (RMOSS) · license: Apache-2.0 for SDF files; 3D models belong to their original authors · last change 2026-01-28

## What you need

- Gazebo (the README also uses its older name, Ignition); version not stated
- xmacro (github.com/gezp/xmacro), the macro tool that the models are written in
- rmoss_gazebo (github.com/robomaster-oss/rmoss_gazebo) for plugins such as the mecanum wheel drive
- Python packages may be listed in requirements.txt; the README does not discuss them

## Build and run

1. The README gives no install or build commands. Start with `package.xml`, `CMakeLists.txt` and `requirements.txt`.
2. In your own xmacro file, include a module, for example `<xmacro_include uri="model://rmua19_standard_robot/rmua19_standard_robot.def.xmacro" />`.
3. Place the robot inside a `<model>` with `<xmacro_block name="rmua19_standard_robot" .../>`, then add sensor blocks with a parent link such as `chassis` or `gimbal_pitch`.
4. Add your own plugins for the shooter, mecanum drive, gimbal control and light bars. The models do not include them.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/robomaster-oss/rmoss_gz_resources/blob/jazzy/README.md) | Module list, robot example and modeling rules, in Chinese |
| `resource/models/rm21_armor_module/` | 2021 small and large armor plates, with or without support frame, plus meshes |
| `resource/models/rm22_armor_module/` | 2022 armor plates; the README says stickers for the RMUA contest were added |
| `resource/models/rm21_speed_monitor_module/` | Muzzle speed monitors for 17 mm and 42 mm |
| `resource/models/rm21_light_indicator_module/` | Referee system light indicator |
| `resource/models/rm21_video_transmitter_module/` | Video link transmitter |
| `resource/models/rm_projectile_17mm/` | 17 mm projectile; a matching rm_projectile_42mm folder sits beside it |
| `resource/models/rmua19_standard_robot/` | 2019 AI Challenge robot: chassis, wheel and gimbal meshes with xmacro definitions |
| `resource/models/rm25_example_robot/` | Example robot labeled rm25; not described in the README |
| [`test/`](https://github.com/robomaster-oss/rmoss_gz_resources/tree/jazzy/test) | Two SDF files for the 2021 and 2022 referee systems |
| [`update_model.sh`](https://github.com/robomaster-oss/rmoss_gz_resources/blob/jazzy/update_model.sh) | Script whose name suggests it updates the model files; not explained in the README |

## Good to know

- Models and controllers are kept separate on purpose, so you can attach your own plugins without editing the 3D model.
- The 2019 robot supports a mecanum chassis through the rmoss_gazebo plugin, and gimbal pitch and yaw angle control through the official Ignition plugin `JointPositionController`.
- Armor plate light bars can glow in simulation if a plugin is added, which the README suggests for testing auto-aim detection.
- For 2022 rules use the `rm22_*` modules. Block names match the 2021 set, so usage stays the same.
- The RFID module is not modeled. The README says it is waiting for support in a newer Gazebo version.
- Modeling advice: use boxes, cylinders and spheres for collision shapes instead of detailed meshes, and leave out some collisions if needed. The README links a fuller RMOSS modeling guide.
- The README example uses `rplidar_a2` and `industrial_camera` models that are not in this repository. It also uses `${armor_sticker_map_uri}` without defining it in the snippet. Supply or remove these before running it.
- SDF files are under Apache License 2.0. The README says copyright of the 3D meshes stays with their original authors.
- The README does not say how this fork differs from the original robomaster-oss project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
