# Mambo: Zephyr RTOS module for robot embedded controllers (team not stated)

<!-- source: https://github.com/ttwards/mambo -->
<!-- section: embedded/frameworks -->
<!-- about: Zephyr RTOS module for RoboMaster A/C and DM MC02 boards, with devicetree-configured motor, chassis and sensor drivers, samples and a browser IDE option. -->

A Zephyr RTOS module for programming robot main controllers. Motors, chassis, sensors and communication links are described in devicetree, and the repository supplies matching drivers, protocol libraries, samples and an app template. It is a framework, not finished code for a specific robot.

[Repository](https://github.com/ttwards/mambo) · C · license: MIT per README badge; no license file seen · last change 2026-12-21 · **[Code tour](../code-tours/ttwards-mambo.md)**

## What you need

- Board: `robomaster_board_c`, `robomaster_board_a` or `dm_mc02`
- Debug probe: ST-Link, J-Link or CMSIS-DAP (J-Link is shown only for local flashing)
- Local build: Linux or WSL; commands are written for Ubuntu 22.04/24.04
- Python 3 virtual environment with `west`
- Zephyr source at the version pinned in `west.yml`
- Zephyr SDK with the `arm-zephyr-eabi` toolchain
- Browser route instead: desktop Chrome or Edge, no local toolchain
- Motors in the named samples: DJI M3508 (`dji_m3508_demo`) and the motor used by `dm_demo`

## Build and run

1. Quick route: open https://captainkaz.github.io/hajimi/ in Chrome or Edge to edit, build, flash and debug. On Windows, first bind an ST-Link to WinUSB with Zadig; CMSIS-DAP needs no driver.
2. Local route: install the apt packages listed in the README, then run `python3 -m venv .venv`, `source .venv/bin/activate` and `python3 -m pip install west`.
3. Create the workspace: `west init -m https://github.com/ttwards/mambo --mr master my-workspace`, `cd my-workspace`, `west update`.
4. Install dependencies: `python3 -m pip install -r zephyr/scripts/requirements.txt`, `west zephyr-export`, `west sdk install -t arm-zephyr-eabi`.
5. Build the M3508 sample: `cd mambo`, then `west build -b robomaster_board_c samples/motor/dji_m3508_demo`.
6. Flash with `west flash`, or choose the probe with `west flash --runner stlink` or `west flash --runner jlink`.
7. Other samples: `west build -b dm_mc02 samples/motor/dm_demo` or `west build -b robomaster_board_c samples/vcan/vcan_host_demo`.
8. Before contributing, run `./setup-precommit.sh`, then `pre-commit run --all-files`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md.eng`](https://github.com/ttwards/mambo/blob/master/README.md.eng) | English README |
| [`example.dts`](https://github.com/ttwards/mambo/blob/master/example.dts) | Example devicetree hardware description |
| [`samples/`](https://github.com/ttwards/mambo/tree/master/samples) | Buildable sample applications, including motor and VCAN demos |
| [`template/`](https://github.com/ttwards/mambo/tree/master/template) | Starting point for a new application |
| [`drivers/`](https://github.com/ttwards/mambo/tree/master/drivers) | Zephyr drivers for motors, chassis, sensors, VCAN and SBUS |
| `dts/bindings/` | Devicetree bindings for the drivers and modules |
| `lib/ares/` | ARES communication, protocols, IMU algorithms and board helpers |
| [`boards/`](https://github.com/ttwards/mambo/tree/master/boards) | Custom board definitions |
| `Documents/README.md` | Documentation entry point |
| `Documents/motor/architecture.md` | Motor subsystem design |
| `Documents/devicetree-reference.md` | Devicetree reference |
| `skills/mambo/` | AI agent skill with debugging scripts and references, including the DM-MC02 V1.1 manual |

## Good to know

- Motors, chassis, sensors and communication links are declared in devicetree, so expect to write a devicetree description of your own robot. Start from `example.dts` and `template/`.
- The browser IDE, HAJIMI, is a separate project: https://github.com/CaptainKAZ/hajimi. It offers incremental builds, GDB debugging, Perfetto tracing and live waveform/FFT plots. A beginner tutorial is archived here at `Documents/platform/web-ide-tutorial.md`.
- Use the local setup for other boards, the full test suite, or Kconfig and devicetree changes that fall outside the browser IDE's board SDK.
- License needs checking: the README has a badge linking to the MIT license, but GitHub reports no license and the top-level file list shows no LICENSE file.
- The README names no team or season and gives no measured results, such as control loop rates or robots that have run this code.
- The README does not list every supported motor or sensor. Check `drivers/`, `dts/bindings/` and `Documents/modules.md` for your parts.
- The README does not state the Zephyr version; look in `west.yml`. The SDK command installs only the ARM Cortex-M toolchain.
- The included AI agent skill explains in simple Chinese by default. Its stated rule is not to flash, write target memory, connect a probe or power actuators without authorization.
- The repository was last changed on 2026-12-21 and has GitHub Actions CI and a `tests/` folder.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
