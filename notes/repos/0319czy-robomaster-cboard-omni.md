# robomaster-cboard-omni: four-omni-wheel chassis firmware for the RoboMaster C board

<!-- source: https://github.com/0319czy/robomaster-cboard-omni -->
<!-- section: embedded/chassis-control -->
<!-- about: PlatformIO and STM32 HAL firmware for a RoboMaster C board chassis with four omni wheels, M3508 motors and SBUS remote, with 30 ms direction prediction while spinning and 100 Hz logging. -->

STM32 HAL firmware, built with PlatformIO, that drives a chassis with four omni wheels from an SBUS remote. It translates, spins both ways, and holds a travel direction while spinning. Published by GitHub user 0319czy; team not stated. It covers the chassis only and has run on real hardware.

[Repository](https://github.com/0319czy/robomaster-cboard-omni) · C · license: not stated · last change 2026-11-19

## What you need

- RoboMaster C board (STM32F407IGH6, 12 MHz HSE, 168 MHz system clock)
- 4 x M3508 motors with C620 ESCs on CAN1 (PD0/PD1, 1 Mbps)
- Four omni wheels, 150 mm outer diameter
- SBUS remote receiver on USART3 PC11 (inverted, 100 kbit/s, 8E2)
- BMI088 IMU on the C board, over SPI1
- Debug probe for flashing; its serial number goes in a local config
- PlatformIO with the STM32Cube HAL framework
- Python 3.10 for the PC tools (capture tools also used on Linux with Python 3.12)

## Build and run

1. Create and activate a Python environment: `python3 -m venv .venv`, then `source .venv/bin/activate`.
2. Install the PC tools: `pip install -r requirements.txt`.
3. Run the project's verification script: `bash tools/verify.sh`.
4. To build the firmware directly, run `pio run -e cboard_chassis`.
5. Set motor IDs to match the layout: ID1 rear left, ID2 front left, ID3 front right, ID4 rear right.
6. Before flashing, set your own debug probe serial number as described in `docs/build-and-flash.md`. The README does not give the flash command itself.
7. Read `docs/operation.md` for remote controls and parameters. The right stick's turn input changes the reference heading; switch SB starts spinning and keeps that heading.

## Where things are

| Path | What is there |
|---|---|
| `docs/build-and-flash.md` | Build, flashing, probe setup, and which firmware version was tested on the board |
| `docs/operation.md` | Remote control operation and parameters |
| `docs/architecture.md` | Module structure and code conventions |
| `docs/telemetry.md` | 100 Hz synchronized logging and offline analysis |
| `docs/known-limitations.md` | Known limits |
| [`HANDOFF.md`](https://github.com/0319czy/robomaster-cboard-omni/blob/main/HANDOFF.md) | Current handover notes |
| [`src/`](https://github.com/0319czy/robomaster-cboard-omni/tree/main/src) | HAL peripheral code, remote mapping, wheel mixing, speed loop, recorder |
| [`include/`](https://github.com/0319czy/robomaster-cboard-omni/tree/main/include) | Module interfaces, unit conventions, central parameters |
| [`tools/`](https://github.com/0319czy/robomaster-cboard-omni/tree/main/tools) | Flashing, read-only capture, offline analysis, plotting |
| [`tests/`](https://github.com/0319czy/robomaster-cboard-omni/tree/main/tests) | Regression tests for control logic and the recorder that run on a PC |
| [`platformio.ini`](https://github.com/0319czy/robomaster-cboard-omni/blob/main/platformio.ini) | PlatformIO project configuration |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/0319czy/robomaster-cboard-omni/blob/main/THIRD_PARTY_NOTICES.md) | Notes on third-party dependencies and earlier components |

## Good to know

- While spinning, the firmware uses gyro angular rate to predict 30 ms ahead and correct the translation direction for lag.
- Without prediction, a counterclockwise run showed about 35 ms of equivalent translation lag. With 30 ms prediction, a clockwise run showed about -3.8 degrees of direction error, estimated from encoders.
- Those two runs spun in opposite directions, so the README says they are not a strict A/B comparison. The real ground path has not been measured with external positioning.
- The on-board recorder was checked at 1000 frames in 9.99 s (100 Hz), with a sampled control period of 2 ms.
- The chassis half-length of 150 mm and half-width of 160 mm are approximate and not calibrated. For another robot, check these along with wheel diameter, motor IDs and remote mapping.
- The cleaned-up source in the repository and the firmware verified on the board are distinguished as separate versions. Read `docs/build-and-flash.md` before assuming the published code is what was tested.
- There is no CubeMX `.ioc` file, so pin and peripheral changes must be made in code.
- No project license has been chosen, so reuse terms are not stated. Third-party parts are covered in `THIRD_PARTY_NOTICES.md`.
- The README does not mention power limit control, referee system data, a gimbal or a shooter. `web/` is an old serial control page prototype, and raw logs are not in the public repository.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
