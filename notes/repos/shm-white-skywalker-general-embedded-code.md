# SkyWalker: Zephyr control framework for a dual-board swerve sentry (XTYF, NUAA)

<!-- source: https://github.com/SHM-white/SkyWalker_General_Embedded_Code -->
<!-- section: embedded/frameworks -->
<!-- about: Zephyr C++20 firmware for a sentry on two DM MC02 boards, with dual-yaw gimbal, four-wheel swerve chassis, shooter, motor-free samples and staged bring-up projects. -->

C++20 and C firmware on Zephyr RTOS from team XTYF (Nanjing University of Aeronautics and Astronautics). Two DM MC02 boards run a sentry with a dual-yaw gimbal, four-wheel swerve chassis and projectile shooter. It includes full applications, motor-free samples, tests and docs; the README does not state how complete it is.

[Repository](https://github.com/SHM-white/SkyWalker_General_Embedded_Code) · C++ · XTYF (Nanjing University of Aeronautics and Astronautics) · license: not stated · last change 2026-12-22

## What you need

- 2x DM MC02 main controllers (STM32H723), one for the gimbal and one for the chassis
- Gimbal motors: GM6020 small yaw, DM J4310 pitch, DM J4310 big yaw (driven by the chassis board)
- Shooter motors: 2x M3508 friction wheels, 1x M2006 feeder wheel
- Chassis motors: 4x GM6020 steering, 4x M3508 drive
- IMUs: onboard BMI088 on each board, plus a head IMU on CAN3 of the gimbal board
- DR16 receiver on UART5 (100000 baud, 8E1)
- Vision computer over USB CDC ACM; navigation link on USART1 at 921600 baud
- Referee system link on USART10 of the chassis board at 115200 baud
- Zephyr RTOS west workspace or the supplied dev container, plus a debug probe

## Build and run

1. Open the project in the dev container (`docs/getting-started/devcontainer.md`), or set up a west workspace with `docs/getting-started/quickstart.md`.
2. From the repository root, build the motor-free sample: `west build -p -b dm_mc02/stm32h723xx -d build/control samples/control`
3. Isolate motor power and connect a debug probe (`docs/getting-started/boards.md`), then run `west flash -d build/control`.
4. Check the sample console for `control sample passed`, then choose the next sample from `docs/getting-started/samples.md`.
5. For a real robot, work through the 21 staged projects in `samples/bringup/README.md`, then `docs/guides/vehicle-calibration.md`.
6. Before powering the full robot, unload the mechanisms, lift the wheels off the ground and have a way to cut power.
7. Read diagnostics from UART7 on each board (921600 baud, 8N1).
8. To browse the docs and source offline, run `bash docs/architecture-browser/run.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`applications/sentry_gimbal/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/applications/sentry_gimbal) | Gimbal board firmware (1 kHz): entry point, switch mapping, telemetry, optional .conf files |
| [`applications/sentry_chassis/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/applications/sentry_chassis) | Chassis board firmware (500 Hz): entry point, telemetry, optional .conf files |
| [`config/vehicle/installed/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/config/vehicle/installed) | Port assignments and build fragments for the installed robot |
| [`include/robotics/vehicle/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/include/robotics/vehicle) | Robot profiles: motor IDs, directions, zero points, limits |
| [`samples/bringup/README.md`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/blob/main/samples/bringup/README.md) | Index of 21 staged projects for bringing up the real robot |
| [`docs/applications/dual-controller.md`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/blob/main/docs/applications/dual-controller.md) | How the two boards split work, with timing |
| [`docs/protocols/interboard-v4.md`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/blob/main/docs/protocols/interboard-v4.md) | Byte table for the board-to-board protocol |
| [`docs/guides/motor-workflow.md`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/blob/main/docs/guides/motor-workflow.md) | Path of a motor command through the code |
| [`lib/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/lib) | Control loops, filters, matrix code, protocols, command service, diagnostics |
| [`drivers/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/drivers) | Motor, IMU, light and buzzer drivers |
| [`boards/`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/tree/main/boards) | Zephyr board definitions for DM MC02 and RoboMaster Type C, with OpenOCD configs |
| [`docs/api/README.md`](https://github.com/SHM-white/SkyWalker_General_Embedded_Code/blob/main/docs/api/README.md) | API manual index: motors, gimbal, chassis, referee, vision and more |

## Good to know

- No license is stated, so ask the authors about reuse terms before building on the code.
- The README is in Chinese, and many files in `docs/dev` have Chinese names. The README describes `docs` as current manuals and `docs/dev` as historical design records. `docs/datasheets` holds DJI and DM motor manuals.
- The gimbal board sends travel commands, big-yaw world rate and carrier heading. The chassis board returns execution feedback and referee data. Both exchange heartbeats and motor online status over a 1 Mbps UART link (protocol v4).
- Safety: the full gimbal application can enter autonomous navigation before it receives any remote control frame. The README warns that a software stop does not replace physical isolation.
- To adapt it to another robot, devicetree holds the physical devices, Kconfig selects features, and the vehicle profile holds motor IDs, directions, zero points and limits.
- Each motor CAN bus has one `CanBus` object. Axes stage their commands and the main thread sends them with one `commit()` per cycle. The system heap is set to 0 in the full applications.
- Units are rad, rad/s and m/s. DJI motor commands use amperes; DM motors in MIT mode use N·m.
- File names in `docs/dev` point to troubleshooting of big-yaw dropouts, sudden unwanted big-yaw rotation, spinning drift and an external IMU protocol mismatch. Their current status is not shown in the text read.
- The README gives no measured performance results and no Zephyr version. The repository was created 2026-08-22 and last changed 2026-12-22, so it may still be changing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
