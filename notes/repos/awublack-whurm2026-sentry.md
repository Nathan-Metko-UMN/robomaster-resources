# WHURM2026_sentry: C board sentry firmware, Luojia_Fox (Wuhan University), 2026

<!-- source: https://github.com/awublack/WHURM2026_sentry -->
<!-- section: embedded/robot-code -->
<!-- about: C board firmware for Wuhan University's 2026 sentries, based on StandardRobot++, with code for a dual-yaw sentry, an older infantry-based sentry and a sliding mode controller. -->

Embedded control firmware in C for the sentry robots of team Luojia_Fox, Wuhan University. It adapts the StandardRobot++ framework and adds code for a new dual-yaw sentry and an older sentry converted from the official infantry. The README does not say how complete or tested it is.

[Repository](https://github.com/awublack/WHURM2026_sentry) · C · Luojia Fox (Wuhan University) · 2026 · license: MIT · last change 2025-11-18

## What you need

- DJI RoboMaster C board (main controller)
- Keil5 (MDK-ARM) as the IDE for debugging and environment setup
- VS Code as the code editor, with the extensions recommended in `.vscode/`

## Build and run

1. Open the repository in VS Code, type `@recommended` in the Extensions page, and install the listed plugins.
2. Edit code in VS Code only. The README warns strongly against editing in Keil5.
3. Use the Keil5 project in `MDK-ARM/` for the embedded debugging work. The README gives no build or flash steps.

## Where things are

| Path | What is there |
|---|---|
| [`README1.md`](https://github.com/awublack/WHURM2026_sentry/blob/main/README1.md) | Details of the StandardRobot++ base framework; the main README sends readers here |
| [`application/`](https://github.com/awublack/WHURM2026_sentry/tree/main/application) | By its name, the robot application code; contents not listed in the README |
| [`components/`](https://github.com/awublack/WHURM2026_sentry/tree/main/components) | Reusable modules; the README says components such as a sliding mode controller (SMC) were added |
| [`bsp/`](https://github.com/awublack/WHURM2026_sentry/tree/main/bsp) | By its name, the board support code |
| [`MDK-ARM/`](https://github.com/awublack/WHURM2026_sentry/tree/main/MDK-ARM) | Keil5 project folder |
| [`standard_robot.ioc`](https://github.com/awublack/WHURM2026_sentry/blob/main/standard_robot.ioc) | STM32CubeMX project file for pin and peripheral setup |
| `doc/API.md` | Module interface standard; code that conflicts with it should be changed to match |
| `doc/LOG.md` | Development log with ideas and experience from team members |
| `doc/TODO.md` | Planned work |
| `doc/questions.md` | List of known problems |
| `doc/reference.md` | Main reference material and open-source code the framework draws on |
| `doc/appendix.md` | Extra detail that supplements the README |

## Good to know

- Two sentry designs are covered: a new one with two yaw axes and an older one modified from the official infantry. The README does not explain how to select between them.
- The README has no build, flash, wiring or calibration instructions. Check `README1.md` and `doc/` first; their contents were not reviewed for this note.
- Motors, sensors, chassis type, CAN IDs and the link to an onboard computer are not stated in the README, so adapting it to another robot means reading the code.
- No test results or performance figures are given for the sliding mode controller or for either sentry.
- The authors describe it as perhaps not the best C board framework, but the easiest to get started with. That is their own claim. The README is in Chinese.
- The repository is MIT licensed. The README credits StandardRobot++, which it links to the name Polar Bear, and other teams' open-source code, listed in `doc/reference.md`.
- To report a problem, the README asks you to add it to `doc/questions.md` and contact the person responsible. Fixes can be sent as pull requests.
- GitHub lists the last change as 2025-11-18, early in the 2026 season, so later work by the team is not included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
