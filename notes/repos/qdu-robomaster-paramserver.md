# ParamServer: live parameter tuning GUI for LibXR C++ modules, Qingdao University, 2026

<!-- source: https://github.com/QDU-Robomaster/ParamServer -->
<!-- section: tools/debugging -->
<!-- about: PyQt5 GUI and C++ TCP server for tuning LibXR module parameters live from `xrobot.yaml`, with save back to the file; Qingdao University, archived 2026. -->

A PyQt5 desktop client and a C++ TCP server for changing module parameters while the robot program runs. It is a module for LibXR/XRobot projects on the onboard computer, from Qingdao University's RoboMaster team, and is not tied to one robot type. The repository is archived.

[Repository](https://github.com/QDU-Robomaster/ParamServer) · Python · WEILAI (Qingdao University) · 2026 · license: not stated · last change 2026-05-02

## What you need

- Python 3.x (minor version not stated)
- PyQt5
- pyyaml
- LibXR (C++ library, version not stated)
- XRobot command-line tools: `xrobot_add_mod`, `xrobot_gen_main`
- TCP/IP connection between the GUI computer and the onboard computer

## Build and run

1. In an existing XRobot project, add the module you want to tune: `xrobot_add_mod Module` (replace `Module` with its name).
2. Add the server: `xrobot_add_mod ParamServer`.
3. In the tuned module, define a nested `Config` struct matching the YAML, a static `CommandFun`, and a static `CommandAdapter` that calls it. The sample constructor also adds `CommandFun` to `LibXR::RamFS` as a command file.
4. In `CommandFun`, handle `show` and key/value commands. Write new values to a cached config, set an atomic dirty flag, and apply the cache at the start of the next frame.
5. In `xrobot.yaml`, set the `ParamServer` entry: `name` (command prefix), `instance` (for example `"@Module_0"`), `command_adapter` (for example `Module::CommandAdapter`). The constructor also takes a TCP `port`.
6. Generate the main program entry with `xrobot_gen_main`, then build and start your project the usual way.
7. Start `GUI.py` with access to the same `xrobot.yaml`. It builds one tab per module from the `cfg` tree.
8. Edit a value and click Apply. The GUI sends a command such as `module param_1 1.0`. Tuned values can also be saved back to `xrobot.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/ParamServer/blob/master/README.md) | Chinese documentation: constructor arguments, setup commands, C++ and YAML examples |
| [`GUI.py`](https://github.com/QDU-Robomaster/ParamServer/blob/master/GUI.py) | PyQt5 tuning window; reads `xrobot.yaml` and builds the parameter tabs |
| [`Clients.py`](https://github.com/QDU-Robomaster/ParamServer/blob/master/Clients.py) | Python client code; by its name, the TCP side of the GUI (not described in the README) |
| [`ParamServer.hpp`](https://github.com/QDU-Robomaster/ParamServer/blob/master/ParamServer.hpp) | By its name, the `ParamServer<T>` module class whose constructor the README documents |
| [`ParamRegistry.hpp`](https://github.com/QDU-Robomaster/ParamServer/blob/master/ParamRegistry.hpp) | By its name, the registry of tunable modules (not described in the README) |
| [`ParamBus.hpp`](https://github.com/QDU-Robomaster/ParamServer/blob/master/ParamBus.hpp) | By its name, shared command or transport code (not described in the README) |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/ParamServer/blob/master/CMakeLists.txt) | CMake build file for the module |

## Good to know

- It only fits projects built on LibXR and XRobot. Another framework would need its own server that accepts the same text commands.
- Tuning is not automatic: each module needs its own command parser and update logic. The README leaves the code that changes the parameters as a placeholder.
- Parameter key names must be identical on the server and in the YAML file the GUI reads.
- The example command `module param_1 1.0` omits the parent group `param_struct_1`. The README does not say how equal names in different groups are told apart, so check `GUI.py` or use unique names.
- The TCP port takes effect only at the first registration, so later `ParamServer` instances cannot change it. The README gives no default port and does not say where to set the server address in the GUI.
- The README sample is not copy-ready: the dirty flag is declared as `params_is_changed_` but used as `params_changed_`, and `Config` lacks the `motor.speed_kp` field that `show` prints.
- The README gives no build command, no GUI launch command, no screenshots and no test results, and it does not mention any access control on the TCP server.
- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- Created 2025-11-19, last changed 2026-05-02, now archived, so do not expect fixes. The README names no successor.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
