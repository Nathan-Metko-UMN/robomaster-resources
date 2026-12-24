# Supercap V2: V2.1 supercapacitor controller with TI C2000 and GaN FETs

<!-- source: https://github.com/lvy-Xie/supercap_v2 -->
<!-- section: electrical/supercapacitors -->
<!-- about: V2.1 supercapacitor controller with TI C2000, GaN four-switch buck-boost, full board files and average-current firmware; no test results published. -->

Supercapacitor controller for RoboMaster robots, built around a bidirectional four-switch buck-boost stage. It includes V2.1 board files and average-current firmware. The author warns that the current content does not mean full-unit validation is complete. No team is named.

[Repository](https://github.com/lvy-Xie/supercap_v2) · C · license: not stated · last change 2026-11-04

## What you need

- V2.1 controller board: TI C2000 main controller, GaN half bridges, 4-layer PCB
- Parts from the BOM: 73 line items with LCSC part numbers
- JLCEDA Pro (EasyEDA Pro) to open the `.epro2` board project
- TI Code Composer Studio (version not stated)
- TI C2000 toolchain, C2000Ware and SysConfig (versions not stated)
- Supercapacitor bank (size and voltage not stated in the README)

## Build and run

1. Read `hardware/README.md` for the file list, checksums and board ordering steps, then order the board from the 4-layer Gerber package and the BOM.
2. Install Code Composer Studio, the C2000 toolchain, C2000Ware and SysConfig, and set the dependency paths for your machine.
3. Import the average-current project, the folder under `software/` that contains `main.c`, into Code Composer Studio.
4. To build by script instead, open a shell in that project folder and run `sh tools/build.sh`. Set `CCS_ROOT` and `C2000WARE_ROOT` if your install paths differ.
5. Read the debugging notes in the project's `docs/` folder and use the sampling calibration tools in `tools/` before relying on the measurements.

## Where things are

| Path | What is there |
|---|---|
| `hardware/README.md` | Hardware file list, checksums and board ordering process |
| `hardware/schematic/` | V2.1 schematic PDF |
| `hardware/pcb/` | JLCEDA Pro project and 4-layer Gerber package with drill and flying-probe test files |
| `hardware/bom/` | Bill of materials, 73 line items with LCSC numbers |
| `hardware/mechanical/` | STEP 3D model |
| `software/README.md` | Software overview; the average-current project sits in a subfolder with a Chinese name |
| `Codes/includes/control_cla.h` | In the average-current project: current control, power control and PWM allocation |
| `Codes/cla_tasks.cla` | In the average-current project: CLA tasks and periodic control calculations |
| `Codes/supercap.c` | In the average-current project: start/stop supervision and background services |
| `Codes/cla_adc.c` | In the average-current project: ADC, DMA and CLA data path |
| `c2000.syscfg` | In the average-current project: source of the static peripheral configuration |
| docs/, tests/, tools/ | In the average-current project: debugging notes, host-side tests, build and calibration tools |

## Good to know

- The GitHub description says peak-current control, but the firmware provided uses average-current control. The peak-current folder holds only a README.
- The feedback signal is capacitor current converted from samples. Current regulation and voltage limiting set the PWM of both half bridges, and a separate path controls input power.
- Sampling conversion and control math run on the CLA, the C2000's control co-processor. The CPU handles startup, start/stop supervision, background calibration and telemetry.
- The README gives no voltage, current, power, capacitance or efficiency figures and no test results. Electrical and control parameters are listed as future work.
- A module or connector on the schematic may not be enabled in firmware. The board has a CAN interface, but the communication protocol is not documented yet.
- Old parameters and calibration records remain in the project files, and their match to board versions is not documented. Check them against your own board before applying power.
- Some tests depend on audio tools that are not in the repository, so the test entry point may not run as supplied.
- The README does not name the exact C2000 part or give flashing steps. No prebuilt firmware is included. Check the schematic and `targetConfigs/`.
- No license is stated. Ask the author about reuse terms before building on the design.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
