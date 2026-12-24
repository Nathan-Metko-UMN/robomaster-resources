# coppeliasim_infantry: infantry and power rune simulation, SCUT RobotLab, 2020

<!-- source: https://github.com/scutrobotlab/coppeliasim_infantry -->
<!-- section: autonomy/simulation -->
<!-- about: Windows FreeRTOS project from SCUT RobotLab that drives a CoppeliaSim infantry model and simulates the power rune for auto-aim testing (2020). -->

Visual Studio project from SCUT RobotLab that controls a CoppeliaSim (V-REP) infantry model from FreeRTOS tasks on Windows. It also simulates the power rune, with motion control and hit detection, so auto-aim can be tested without the real rune. The README is short and has no setup guide.

[Repository](https://github.com/scutrobotlab/coppeliasim_infantry) · C · SouthChinaTiger (South China University of Technology) · 2020 · license: Apache-2.0 · last change 2020-09-19

## What you need

- Windows PC (Win32 project)
- Visual Studio (version not stated)
- CoppeliaSim, formerly V-REP (version not stated)
- FreeRTOS, included in the repository
- SRML, the team's middleware library (PID, filters, DR16 receiver), included
- Serial port link, if you connect a separate vision program (inferred from the serial wrapper)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/coppeliasim_infantry/blob/master/README.md) | Purpose, layered file structure and a control flow picture (Chinese) |
| [`infantry_rune.ttt`](https://github.com/scutrobotlab/coppeliasim_infantry/blob/master/infantry_rune.ttt) | CoppeliaSim scene; the name indicates infantry plus power rune |
| [`WIN32.sln`](https://github.com/scutrobotlab/coppeliasim_infantry/blob/master/WIN32.sln) | Visual Studio solution to open first |
| [`main.c`](https://github.com/scutrobotlab/coppeliasim_infantry/blob/master/main.c) | Program entry point |
| [`Usr/`](https://github.com/scutrobotlab/coppeliasim_infantry/tree/master/Usr) | 66 files; by its name, likely the user layer: infantry modules, rune modules, tasks and system setup |
| [`SRML/`](https://github.com/scutrobotlab/coppeliasim_infantry/tree/master/SRML) | Middleware library: PID, filters, DR16 receiver |
| [`FreeRTOSConfig.h`](https://github.com/scutrobotlab/coppeliasim_infantry/blob/master/FreeRTOSConfig.h) | FreeRTOS configuration |
| [`FreeRTOS/`](https://github.com/scutrobotlab/coppeliasim_infantry/tree/master/FreeRTOS) | 957 files of the operating system, including stock demos and vendor drivers; mostly safe to skip |

## Good to know

- The README gives no build or start steps: no Visual Studio or CoppeliaSim version, no serial port settings, and no order for starting the scene and the program.
- Stated uses: check mechanical modules, check embedded control algorithms, set dynamics parameters to study performance, and test rune auto-aim, semi-automatic aim and assisted shooting with the vision group.
- The README says the rune module works the same as the official rune referee system. Created in September 2020, so compare its motion and hit rules with the current rulebook before relying on it.
- To add, remove or change modules, the README says you only need to edit the tasks in UserTask.
- Code has three layers: user modules and tasks, a middle layer (serial port, simulator interface, SRML), and FreeRTOS. The simulator interface wraps the V-REP Remote API so user code does not call it directly.
- The README reports no measurements, such as simulation accuracy, loop rate or a comparison with a real robot.
- The repository was created and last changed on the same day, 2020-09-19, so expect no maintenance.
- License is Apache-2.0. The bundled FreeRTOS folder also contains third-party vendor drivers, at least one with its own EULA file.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
