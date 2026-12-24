# SRML: shared STM32 embedded middleware library, SCUT RobotLab (South China Tiger), 2021

<!-- source: https://github.com/scutrobotlab/srml -->
<!-- section: embedded/frameworks -->
<!-- about: STM32 middleware library from South China University of Technology with drivers, protocols, function modules and a debug terminal, selected through one config file. -->

A middleware layer for STM32 robot firmware from South China University of Technology's RobotLab. It collects the lab's low-level code, communication protocols, device drivers, function modules and a debug terminal behind one header. It is a library, not complete firmware for any one robot.

[Repository](https://github.com/scutrobotlab/srml) · C · SouthChinaTiger (South China University of Technology) · 2021 · license: GPL-3.0 · last change 2021-05-06

## What you need

- STM32 main controller (exact chip or board not stated in the README)
- STM32CubeIDE or Keil MDK
- Git, to add the library as a submodule

## Build and run

1. In your STM32 project, add the library: `git submodule add https://github.com/scutrobotlab/srml.git`
2. Copy `srml_config_template.h` into your own code folder and rename it `srml_config.h`.
3. Edit `srml_config.h` to define which modules are compiled.
4. STM32CubeIDE: add the SRML folder to both the source locations and the include paths.
5. Keil MDK: add the library files to the project following the folder structure. The README links `https://github.com/scutrobotlab/21_Project_Template.git` for this case.
6. Include `srml.h` in your code, then build.
7. When cloning a project that already uses SRML, run `git submodule update --init --recursive`.
8. To update the library, run `git pull origin master` inside `srml/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/srml/blob/main/README.md) | Purpose, setup steps and Git submodule workflow (Chinese) |
| [`srml.h`](https://github.com/scutrobotlab/srml/blob/main/srml.h) | The single header your project includes |
| [`srml_config_template.h`](https://github.com/scutrobotlab/srml/blob/main/srml_config_template.h) | Template for the config file that selects which modules compile |
| [`Drivers/`](https://github.com/scutrobotlab/srml/tree/main/Drivers) | Driver code; contents not listed in the material read |
| [`Middlewares/`](https://github.com/scutrobotlab/srml/tree/main/Middlewares) | Middleware code; contents not listed in the material read |
| [`CHANGELOG.md`](https://github.com/scutrobotlab/srml/blob/main/CHANGELOG.md) | Version history |
| [`LICENSE`](https://github.com/scutrobotlab/srml/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Modules are switched on or off with preprocessor macros, so a project can compile only the parts it needs.
- The library is meant to hold reusable code. Game-specific robot logic belongs in your own project, built on top of it.
- The README does not list the individual modules, supported motors or sensors, STM32 families, or any test results. Check `Drivers/` and `Middlewares/` before committing to it.
- There is no example program in the top-level file list and the README shows no API usage. The README links the `21_Project_Template` repository for Keil MDK projects.
- The index lists it as V2.2. The repository was created and last changed on the same day, 2021-05-06, so expect no maintenance here.
- The README suggests a future redesign around publish-subscribe messaging, naming ROS2, PX4, Apollo and DJI's RoboMaster 2020 AI robot as examples. This is a proposal, not a described feature.
- Lab rules worth copying: each module has a named maintainer, code is tested before release, and anyone refactoring a module first reads the old code and asks teammates what they need. Changes are pushed to the `dev` branch; updates are pulled from `master`.
- Licensed GPL-3.0. Read the terms before combining it with code you plan to distribute.
- The README jokingly renames the project "Shit Rubbish Mountain Library", and the root contains `shit_mountain.cpp` and `shit_mountain.h`. Their purpose is not explained.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
