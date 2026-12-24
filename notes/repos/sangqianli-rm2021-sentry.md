# RM2021_Sentry: dual-gimbal rail sentry firmware, RobotPilots (Shenzhen University), 2021

<!-- source: https://github.com/Sangqianli/RM2021_Sentry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 C firmware and technical documents for RobotPilots' 2021 dual-gimbal rail sentry, with one-remote control, auto-aim firing logic and dual-loop PID rail driving. -->

STM32F407 C firmware for a rail-running sentry with an upper and a lower gimbal, by the RobotPilots team of Shenzhen University for season 2021. It covers gimbal control, auto-aim firing logic and chassis rail driving, with technical documents in the doc folder.

[Repository](https://github.com/Sangqianli/RM2021_Sentry) · C · RobotPilots (Shenzhen University) · 2021 · license: Apache-2.0 · last change 2021-09-21

## What you need

- Main controller: STM32F407VET6
- 1000-line incremental encoder for the rail chassis
- Microswitches for the rail chassis
- Windows 10
- Keil MDK5 and STM32CubeMX
- Zigbee wireless debugging module with its PC program
- J-Link (the team built its own) and J-Scope
- EventRecorder component

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Sangqianli/RM2021_Sentry/blob/main/README.md) | Overview in Chinese, with pictures of the software architecture, program logic, hardware wiring and auto-aim firing logic |
| [`leader/`](https://github.com/Sangqianli/RM2021_Sentry/tree/main/leader) | Code for the upper gimbal |
| [`master/`](https://github.com/Sangqianli/RM2021_Sentry/tree/main/master) | Code for the lower gimbal |
| [`doc/`](https://github.com/Sangqianli/RM2021_Sentry/tree/main/doc) | Technical documents on dual-gimbal control, auto-aim firing and rail driving |
| [`LICENSE`](https://github.com/Sangqianli/RM2021_Sentry/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- There are two separate code folders: `leader` is the upper gimbal and `master` is the lower gimbal. The names are easy to confuse.
- One remote controls both gimbals, which simplifies debugging and pre-match inspection.
- If the communication link or one main controller program fails, the other gimbal is designed to keep working.
- The rail chassis uses dual-loop PID with the encoder and microswitches. The team reports a steady full-rail round trip of 4.2 to 4.5 s.
- The README gives no build, flashing, wiring-check or calibration steps. It names only the tools, MDK5 and STM32CubeMX.
- The README does not list motors, ESCs, the referee system interface, or the onboard computer and vision software used for auto-aim.
- The design is for a sentry that travels on a rail. A sentry that drives on the ground would need different chassis control.
- The team's stated future work is closer integration of vision and control, plus more sensors covering more directions, to improve rail driving and hit performance.
- License is Apache-2.0. The last recorded change was 2021-09-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
