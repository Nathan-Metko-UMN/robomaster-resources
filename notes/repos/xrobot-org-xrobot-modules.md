# xrobot-modules: official module index for the XRobot C++ firmware framework

<!-- source: https://github.com/xrobot-org/xrobot-modules -->
<!-- section: embedded/drivers -->
<!-- about: Official package index for the XRobot C++ firmware framework, listing 33 modules and 2 board packages, with the `xrobot` commands to find and add them. -->

A package index, not firmware. Its `index.yaml` lists the module and board support package (BSP) repositories that the `xrobot` command-line tool can find and fetch. Published by xrobot-org and not tied to one robot type. The index entry counts 33 modules and 2 board packages.

[Repository](https://github.com/xrobot-org/xrobot-modules) · license: not stated · last change 2026-12-02

## What you need

- `xrobot` command-line tool (version not stated)
- An XRobot BSP project to add modules to
- Only if you publish a module to the index: a repository in the XRobot 1.0 module layout

## Build and run

1. For a new BSP, run `xrobot init`. It writes this index into `Modules/sources.yaml` with priority 0.
2. For an existing BSP, run in its root: `xrobot source add-source https://xrobot.work/xrobot-modules/index.yaml --priority 0`
3. List what is available: `xrobot source list --type module` and `xrobot source list --type bsp`
4. Look up one module: `xrobot source get xrobot-org/BlinkLED`
5. Add a module, for example `xrobot module add xrobot-org/BlinkLED@dev`. The README does not explain the `@dev` suffix.
6. Run `xrobot setup` after adding modules.

## Where things are

| Path | What is there |
|---|---|
| [`index.yaml`](https://github.com/xrobot-org/xrobot-modules/blob/master/index.yaml) | The index itself: `modules` lists module repositories, `bsps` lists board package repositories |
| [`README.md`](https://github.com/xrobot-org/xrobot-modules/blob/master/README.md) | Commands for using the index and rules for adding a module, in Chinese and English |
| [`.github/`](https://github.com/xrobot-org/xrobot-modules/tree/master/.github) | GitHub configuration; contents not shown in the file list |

## Good to know

- There is no driver code here. Each module lives in its own repository, so check code quality, supported boards and license there.
- The library's index entry names BMI088, ICM42688 and IST8310 sensors, Madgwick AHRS, CAN IMUs, R9DS and I6X receivers, and INA228. The README does not list the modules.
- The README does not explain how to install the `xrobot` tool, which boards the 2 BSPs support, or how to build and flash firmware.
- To add a module, open a pull request that appends its repository URL to `modules` in `index.yaml`. The GitHub URL gives the package its `owner/Repo` name.
- A module needs a main header `Repo.hpp` that declares a plain class `Repo` and holds a `MODULE MANIFEST V2` block. Its CI must call the shared workflow `xrobot-org/XRobot/.github/workflows/module-ci.yml`.
- An entry can also be a mapping with `id`, `repo` and `status` (`community`, `verified` or `official`). The last two statuses require `tested_ref` and `tested_libxr`.
- Module creation guide: https://xrobot.work/docs/proj_man/proj-man-create-mod. Index format: https://xrobot.work/docs/proj_man/proj-man-source-man.
- No license is stated for this repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
