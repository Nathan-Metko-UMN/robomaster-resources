# rm_behavior_tree: ROS 2 sentry decision tree, PolarBear (SMBU), RM2024 (GitHub copy)

<!-- source: https://github.com/niurunhua/behavior_tree -->
<!-- section: autonomy/decision -->
<!-- about: PolarBear's RM2024 sentry decision tree for ROS 2 Humble, with five attack, defense and ramp-blocking presets and a fake referee publisher; needs the parent workspace. -->

Behavior tree that decides where a RoboMaster sentry goes: attack, retreat, resupply or block. Written by PolarBear (Shenzhen MSU-BIT University) for the 2024 season. It covers decisions only; navigation and auto-aim come from the parent sentry workspace.

[Repository](https://github.com/niurunhua/behavior_tree) · C++ · Polar bear (Shenzhen MSU-BIT University) · 2024 · license: MIT · last change 2026-06-08

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- BehaviorTree.CPP 4.5 (`ros-humble-behaviortree-cpp`)
- BehaviorTree.ROS2 (fork included in the repository)
- Navigation and auto-aim modules from the parent workspace RM2024_SMBU_auto_sentry_ws (Gitee)
- Optional: pb_rmsimulation simulator (Gitee)
- Optional: Groot2 to view and edit the trees

## Build and run

1. Install the library: `sudo apt install ros-humble-behaviortree-cpp`
2. Clone the repository. The README clones the Gitee original: `git clone https://gitee.com/SMBU-POLARBEAR/rm_behavior_tree.git`, then `cd rm_behavior_tree`
3. Build: `colcon build --symlink-install --cmake-args -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`
4. Source the workspace in each terminal (standard ROS 2 step, not in the README): `source install/setup.bash`
5. Start the fake referee system topics with `publish_script.sh` in `rm_decision_interfaces/`
6. Launch a tree in simulation: `ros2 launch rm_behavior_tree rm_behavior_tree.launch.py style:=retreat_attack_left use_sim_time:=True`
7. Choose another behavior by setting `style` to a preset file name: `attack_left`, `attack_right`, `retreat_attack_left`, `protect_supply` or `rmuc_01`
8. To view the trees, install Groot2 and open `Project.btproj` (the README links to the one in `rm_behavior_tree/config/`)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/niurunhua/behavior_tree/blob/main/README.md) | Setup, launch command and preset descriptions, mostly in Chinese |
| [`rm_behavior_tree/`](https://github.com/niurunhua/behavior_tree/tree/main/rm_behavior_tree) | The sentry decision tree package |
| `rm_behavior_tree/config/Project.btproj` | Groot project file, as linked from the README |
| [`rm_decision_interfaces/`](https://github.com/niurunhua/behavior_tree/tree/main/rm_decision_interfaces) | Custom ROS message types for referee system data |
| `rm_decision_interfaces/publish_script.sh` | Publishes fake referee system topics for testing |
| [`BehaviorTree.ROS2/`](https://github.com/niurunhua/behavior_tree/tree/main/BehaviorTree.ROS2) | Fork of the upstream wrappers for action clients, service clients, topic subscribers and publishers |
| [`attack_left.xml`](https://github.com/niurunhua/behavior_tree/blob/main/attack_left.xml) | Tree file at the top level, named like the attack-left preset |
| [`LICENSE`](https://github.com/niurunhua/behavior_tree/blob/main/LICENSE) | MIT license text |

## Good to know

- The README says this is a submodule of RM2024_SMBU_auto_sentry_ws and depends on its other modules, so do not expect a complete sentry from this repository alone.
- The tree exchanges data with navigation and auto-aim through ROS 2 topics and actions. To use another stack, match those interfaces. The README does not list topic or action names.
- `attack_left` and `attack_right` attack that side of the enemy when healthy, return to the central buff point if team average HP is below the enemy's, and go to supply at low HP. A hit in retreat triggers a recheck of the retreat. They can dodge when hit.
- `retreat_attack_left` behaves like `attack_left`, plus a fixed retreat to the wall in front of the home base for the last 1:30 of the match.
- `protect_supply` is defensive: it shields the supply zone from projectiles first, then after a set time withdraws to the left side of the home base. Healing and evasive movement stay active.
- `rmuc_01` blocks the ramp jump area and dodges over a small range when hit. Healing at an HP threshold comes first; returning home when outpost HP drops below a set value has the lowest priority.
- The presets were written for the 2024 season. Expect to change goal positions and thresholds for another season or map; the README does not say where they are set.
- The README's script path starts with `rm_decision_ws/`, a folder that is not in this repository. Use the copy in `rm_decision_interfaces/`.
- This GitHub copy was created and last changed on 2026-06-08 and has 0 stars. The README points to Gitee for the original. It gives no match results or test data.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
