# RP-26AutoAim-Frame: plugin-based C++ auto-aim framework, RobotPilots (Shenzhen Univ.), 2026

<!-- source: https://github.com/SZURPVision/RP-26AutoAim-Frame -->
<!-- section: vision/auto-aim -->
<!-- about: C++20 auto-aim framework without ROS that loads each module as a shared library from a JSON config; example plugins contain no algorithms. -->

C++20 framework from RobotPilots, Shenzhen University, that runs an auto-aim pipeline as separately built shared libraries chosen in a JSON file. It is not tied to one robot type. The core runtime is included, but the README says the plugins are minimal runnable examples with no algorithms.

[Repository](https://github.com/SZURPVision/RP-26AutoAim-Frame) · C++ · RobotPilots (Shenzhen University) · 2026 · license: MIT · last change 2026-08-14

## What you need

- Ubuntu 22.04 or newer
- C++20 compiler: GCC 11+ or Clang 14+
- CMake 3.22 or newer
- OpenCV 4.8 or newer
- Eigen3
- Sophus
- Google glog
- Foxglove SDK: already included in the repository, no separate install

## Build and run

1. Install OpenCV, Eigen3, Sophus and glog. The README gives no install commands.
2. Clone: `git clone git@github.com:SZURPVision/RP-26AutoAim-Frame.git`
3. Enter the folder with `cd RP-26AutoAim-Frame`. The README's `cd RP26-AutoAim-Frame` has the hyphen in the wrong place and will fail.
4. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`
5. Build: `cmake --build build --parallel 2`. The program and all libraries go to `output/`.
6. Choose plugins in `config/runtime_config.json`: `name` must match the registered name, `library` must match the `.so` file in `output/`.
7. Start from the repository root: `./output/app`. It reads the fixed path `config/runtime_config.json`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/RP-26AutoAim-Frame/blob/main/README.md) | Design reasons, plugin configuration, steps for adding a plugin, build commands (Chinese) |
| [`config/runtime_config.json`](https://github.com/SZURPVision/RP-26AutoAim-Frame/blob/main/config/runtime_config.json) | List of plugins to load, their order and their thread groups |
| [`src/core/README.md`](https://github.com/SZURPVision/RP-26AutoAim-Frame/blob/main/src/core/README.md) | Rules for using the core and the parent project's CMake design |
| [`src/core/app/interface/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/core/app/interface) | Base classes for camera, detector, tracker, fire control, receive and send plugins |
| [`src/core/app/interface/type/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/core/app/interface/type) | Data types passed between plugins, such as InputFrame and TrackResult |
| [`src/core/app/context/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/core/app/context) | Context, the communication network between plugins, with its own README |
| [`src/core/app/class_loader/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/core/app/class_loader) | Shared library loading and plugin factory |
| [`src/core/app/runtime/main.cpp`](https://github.com/SZURPVision/RP-26AutoAim-Frame/blob/main/src/core/app/runtime/main.cpp) | Entry point of the `app` program |
| [`src/app_plugin/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/app_plugin) | Six example plugins: receive decoder, camera manager, detector, tracker manager, fire control, send encoder |
| [`src/core/utility/foxglove_viz/`](https://github.com/SZURPVision/RP-26AutoAim-Frame/tree/main/src/core/utility/foxglove_viz) | Foxglove visualization publishers and server wrapper, with its own README |

## Good to know

- You must supply your own detection, tracking, aiming and fire control code. The README does not say whether the example camera, receive and send plugins work with real hardware, and it names no camera, computer or embedded controller.
- The team designed it after its 2026 regional, where algorithms, drivers and communication code depended on each other and developers could not be sure they used the same algorithm version.
- ROS was left out on purpose: the team says it adds project management work and raises auto-aim latency somewhat. No latency measurements are given.
- Each plugin gets its own thread group by default. `AttachTo` puts a plugin in the group of one listed earlier; the group then calls each `process()` in config order. In the supplied config, SendEncoder shares a group with FireControlSystem.
- `process()` handles one round and must return. It may wait for one input, but must not contain an endless loop.
- To add a plugin: inherit an interface from `src/core/app/interface`, implement `process()`, register it with `REGISTER_PLUGIN`, build it as a `SHARED` library linked to `app_interface_lib` and `class_loader_lib`, then add it to the JSON file.
- The README example caches Context endpoints in local static variables. If you create several objects of one plugin class, use member variables instead, as the README warns.
- The README does not fully match the files: it shows MinimalDetector.cpp, while the repository has NNDetector.cpp, and it mentions `plugins.json` where the file is `runtime_config.json`.
- The team's own code is under the MIT License. Included third-party code keeps its own licenses. The core is bundled here for release; the team advises keeping it as a separate subproject in real development.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
