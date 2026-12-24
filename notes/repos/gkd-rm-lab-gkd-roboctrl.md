# GKD.RoboCtrl: C++23 async robot control program for Linux, GKD (UCAS)

<!-- source: https://github.com/GKD-RM-Lab/GKD.RoboCtrl -->
<!-- section: embedded/frameworks -->
<!-- about: Single-threaded C++23 and Asio robot control program for Linux by GKD, with CAN, serial and network IO, motor drivers, and hero, infantry and sentry configs. -->

Embedded control program that runs on a Linux computer and talks to motors and sensors over CAN, serial, UDP and TCP. Written by team GKD (University of Chinese Academy of Sciences) as the successor to its older threaded code. Has configs for hero, infantry and sentry; features ported from GKD_Control are untested on robots.

[Repository](https://github.com/GKD-RM-Lab/GKD.RoboCtrl) · C++ · GKD (University of Chinese Academy of Sciences) · license: not stated · last change 2026-09-19

## What you need

- Linux computer with SocketCAN interfaces (README example uses `can0`)
- C++23 compiler
- xmake (build file is `xmake.lua`)
- Asio, used for coroutines
- Motors with drivers: DJI, J6006, M9025
- Git submodules (`.gitmodules` is present)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/README.md) | Chinese overview of object management, async tasks, IO, parsers, devices and motors, with short code samples |
| [`docs/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/docs) | Developer documentation; `docs/README.md` is the entry point written for coding agents |
| [`configs/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/configs) | Robot configuration files (YAML for hero, infantry and sentry) |
| [`include/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/include) | Headers; `include/io/base.hpp` holds the IO bases and parser units, `device/motor/base.hpp` the motor base class |
| [`src/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/src) | Source files |
| [`examples/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/examples) | Example code |
| [`tests/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/tests) | Tests |
| [`tools/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/tools) | Helper tools; contents not described in the README |
| [`xmake.lua`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/xmake.lua) | Build definition |
| [`start.sh`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/start.sh) | Start script; the README does not explain it |
| [`.devcontainer/`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/.devcontainer) | Development container setup |
| [`AGENTS.md`](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/AGENTS.md) | Instructions for coding agents |

## Good to know

- The README gives no build, install, configuration or start steps. Begin with `xmake.lua`, `start.sh`, `.devcontainer/` and `docs/`; generated docs are at https://gkd-rm-lab.github.io/GKD.RoboCtrl/.
- The project's docs say features ported from GKD_Control have not been tested on robots. The README gives no measured results such as loop rate or latency.
- All work runs as coroutines on one thread, which avoids locks. Tasks are submitted with `roboctrl::spawn` or `roboctrl::post` and started with `roboctrl::run`. A blocking call would stall every other task.
- Motors, CAN buses and similar objects are built from an `info_type` through `roboctrl::init()`, then fetched by key, e.g. `roboctrl::get<can_io>("can0")`. Singletons inherit `singleton_base<T>` and are fetched with `roboctrl::get<T>()`.
- CAN and serial dispatch received data by key (CAN ID for CAN); UDP passes on every message. Callbacks can be plain functions or coroutines. Keyed links need data serialized first and a key given on send.
- Packet parsers are built by chaining units in `combined_parser`: `fixed_data` matches set bytes, `nbytes<N>` reads N bytes, `struct_data<T>` fills a struct, and `other_all` takes the rest.
- Devices inherit from `device_base` and call `tick()` on each report. A device with no report within its set timeout counts as offline.
- Control modules hold non-owning `motor_base*` pointers, so the motor type is named only once at setup. Bind them after the motor object is initialized. `set_motor<T>()` remains for older code.
- No license is stated, so ask the team before copying code. The repository was created 2025-10-30 and last changed 2026-09-19. The README is in Chinese and names no season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
