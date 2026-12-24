# WebotsReferee: simulated referee data module for Webots and LibXR, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/WebotsReferee -->
<!-- section: tools/referee-sim -->
<!-- about: LibXR C++ module that publishes a simulated referee packet in Webots, with 17 mm barrel heat, HP, power limit and shot data, for testing auto-aim code. -->

A small C++ LibXR module that stands in for the referee system inside a Webots simulation. It publishes a referee summary packet with the same layout as on the real MCU, so auto-aim code can be tested without hardware. By the Qingdao University team; defaults describe a red sentry.

[Repository](https://github.com/QDU-Robomaster/WebotsReferee) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-10-11

## What you need

- Webots (CI expects it at `/usr/local/webots`)
- LibXR with its Webots backend
- `QDU-Robomaster/Referee` module, for the referee packet types
- Optional: `WebotsFireNotify` module, the source of live launcher state; not listed as a dependency
- `xrobot` command-line tool, to add the module to a project

## Build and run

1. In an existing LibXR/XRobot project, run `xrobot instance add QDU-Robomaster/WebotsReferee` to write a module instance into the YAML configuration.
2. Edit `param`: `robot_id`, `robot_level`, `max_hp`, `chassis_power_limit` (W), `shooter_heat_limit`, `shooter_cooling_value` (per second), `bullet_speed` (m/s) and `publish_period_ms`.
3. Keep `referee_robot_game_tp_name` equal to the `referee_topic` setting of the subscribers, such as ArmorDetector and Aimer. The default is `robot_game_ref`.
4. List every module that subscribes to the referee summary after this instance in the YAML file.
5. Build with the LibXR Webots backend. CI uses `-DLIBXR_SYSTEM=webots -DLIBXR_DRIVER=webots -DWEBOTS_HOME=/usr/local/webots`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/WebotsReferee/blob/master/README.md) | Purpose, parameters, topics and a YAML example, in both Chinese and English |
| [`WebotsReferee.hpp`](https://github.com/QDU-Robomaster/WebotsReferee/blob/master/WebotsReferee.hpp) | The module class, its constructor and `Param` defaults |
| [`WebotsRefereeTypes.hpp`](https://github.com/QDU-Robomaster/WebotsReferee/blob/master/WebotsRefereeTypes.hpp) | Aliases to the real referee packet types, plus the launcher state, shot event and reject reason types shared with WebotsFireNotify |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/WebotsReferee/blob/master/CMakeLists.txt) | Build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/WebotsReferee/tree/master/.github) | GitHub configuration; the README mentions a CI build for Webots |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- The packet is 117 bytes and reuses the types from `QDU-Robomaster/Referee`. It goes out on `host/robot_game_ref` every 100 ms by default.
- Only part of the packet is simulated: robot status, 17 mm barrel heat, last shot data and a timestamp in microseconds. All other referee fields stay zero.
- Current HP always equals `max_hp`, and the gimbal and chassis output enables are set to 1. The README describes no damage or match progress simulation.
- It does not limit firing itself. It copies cooling value, heat limit and launcher enable from the `webots_launcher/state` topic, and these override the configured values once a state arrives.
- Barrel heat is taken from the newest launcher state or shot event, then reduced by the cooling value up to the publish time and rounded.
- Defaults: robot ID 7 (red sentry), level 1, 200 HP, 45 W chassis power, heat limit 240, cooling 40 per second, 30 m/s. The YAML example from `bsp-webots-autoaim` uses 23 m/s. Change these for another robot.
- This is one module, not a full simulator. The README gives no complete build walkthrough, world file, or version numbers for Webots and LibXR. `bsp-webots-autoaim` is named as a project that configures it.
- License is Apache-2.0. The last listed change is 2026-10-11.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
