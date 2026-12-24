# Breeze: Zephyr RTOS embedded framework, RobotPilots (Shenzhen University)

<!-- source: https://github.com/RobotPilots-SZU/breeze -->
<!-- section: embedded/frameworks -->
<!-- about: Zephyr RTOS firmware framework from RobotPilots (Shenzhen University) with added board ports, drivers and samples, set up through West by Nix, script or manual steps. -->

Embedded development framework by the RobotPilots team, built on Zephyr RTOS. It adds board ports and drivers, and sets up a West workspace for writing robot firmware. The README covers setup only; it names no robot type and does not say how complete the code is.

[Repository](https://github.com/RobotPilots-SZU/breeze) · C · RobotPilots (Shenzhen University) · license: not stated · last change 2026-12-20

## What you need

- Linux recommended; on Windows use WSL, a virtual machine or dual boot
- Zephyr RTOS and its modules, fetched by West
- Zephyr SDK toolchain `arm-zephyr-eabi`
- Python 3 with a virtual environment, plus West
- Manual setup: apt packages including cmake, ninja-build, device-tree-compiler, dfu-util, openocd, gdb-multiarch
- Nix, only for the Nix setup route
- VSCode is the editor used in the README

## Build and run

1. Nix route: `nix run github:RobotPilots-SZU/breeze#init -- workspace-folder-name`, then `direnv allow` or `nix develop` to enter the environment.
2. Script route: `curl https://raw.githubusercontent.com/RobotPilots-SZU/breeze/refs/heads/main/scripts/breeze-init.sh | bash`. It also installs the toolchain. Then go to the `source env.sh` step.
3. Manual route: install the apt packages listed in the README, run `mkdir breeze-workspace && cd breeze-workspace`, then `python -m venv .venv && source .venv/bin/activate` and `pip install west`.
4. Manual: `west init -m https://github.com/RobotPilots-SZU/breeze.git .`, then `west update`. Repeat the update if some repositories fail to download.
5. Manual: `west packages pip --install`, repeated if packages fail, then `west sdk install --install-dir breeze-sdk/toolchain --toolchains arm-zephyr-eabi`.
6. Manual: `cp breeze/scripts/env.sh env.sh`.
7. Script and manual routes: run `source env.sh` in the workspace, and again in every new terminal.
8. Open an application with `code breeze-app/[app-folder]`, replacing `[app-folder]` with your project folder.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RobotPilots-SZU/breeze/blob/main/README.md) | Three setup routes and the workspace layout, in Chinese |
| [`samples/`](https://github.com/RobotPilots-SZU/breeze/tree/main/samples) | Sample code; contents not described in the README |
| [`boards/`](https://github.com/RobotPilots-SZU/breeze/tree/main/boards) | Board ports added on top of Zephyr; check here for your main controller |
| [`drivers/`](https://github.com/RobotPilots-SZU/breeze/tree/main/drivers) | Additional device drivers |
| [`dts/`](https://github.com/RobotPilots-SZU/breeze/tree/main/dts) | Devicetree files, judging by the name |
| [`lib/`](https://github.com/RobotPilots-SZU/breeze/tree/main/lib) | Libraries; contents not described |
| [`include/`](https://github.com/RobotPilots-SZU/breeze/tree/main/include) | Header files, judging by the name |
| [`west.yml`](https://github.com/RobotPilots-SZU/breeze/blob/main/west.yml) | West manifest that defines the repositories to fetch |
| [`west-lock.yml`](https://github.com/RobotPilots-SZU/breeze/blob/main/west-lock.yml) | Appears to be a lock file for the West manifest |
| [`scripts/`](https://github.com/RobotPilots-SZU/breeze/tree/main/scripts) | Includes `breeze-init.sh` (automatic setup) and `env.sh` (terminal environment) |
| [`flake.nix`](https://github.com/RobotPilots-SZU/breeze/blob/main/flake.nix) | Nix flake for the Nix setup route |

## Good to know

- No license is stated. Ask the team about terms before reusing or redistributing the code.
- The README does not list supported boards, motors or sensors. Inspect `boards/`, `drivers/` and `dts/` to see whether your hardware is covered.
- The README gives no build, flash or debug commands and does not explain the samples. After setup you will need the Zephyr documentation.
- Breeze is the West manifest repository, so `west init` should point at it. The workspace separates `breeze` (framework), `breeze-sdk` (Zephyr and modules) and `breeze-app` (your applications).
- The README warns that `west update` pulls many repositories and that the Python packages have complex dependencies. It advises running both commands several times.
- The README states no Zephyr version. Check `west.yml` and `west-lock.yml` for the revisions used.
- The README reports no test results, performance figures or use on a competition robot.
- The repository was created on 2025-08-03 and last changed on 2026-12-20.

## Known problems and fixes

- **After west update, STM32H723 board (damiao_mc02) fails before main() and hangs in an endless loop** Newer Zephyr (commit 2a304a4) requires the CPUFREQ_BOOST option byte above 520 MHz, and it is unset from the factory. The repo now pins Zephyr v4.5.0, which avoids this; take care with later versions. ([issue 57](https://github.com/RobotPilots-SZU/breeze/issues/57))
- **How to run the damiao_mc02 board on newer Zephyr without setting CPUFREQ_BOOST** Reporter's workaround in damiao_mc02.dts: drop from 550 to 520 MHz. In &pll set mul-n = <260> (was 275), keep div-m 12, div-p 1, div-q 2, div-r 2; in &rcc set clock-frequency = <DT_FREQ_M(520)>. HCLK becomes 260 MHz, APB 130 MHz. ([issue 57](https://github.com/RobotPilots-SZU/breeze/issues/57))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
