# Lansan: low-cost omni wheel infantry robot for recruit training (team not stated, 2026)

<!-- source: https://github.com/buke18/robomaster-soldier-robot -->
<!-- section: mechanical/infantry -->
<!-- about: Omni wheel training infantry robot costing about 900 to 1500 RMB, with CAD, custom STM32 boards, FreeRTOS firmware and an assembly manual. -->

A complete small infantry robot with four main areas released: 3D-printed structure, custom circuit boards, firmware and assembly manual. The author, a RoboMaster veteran, says it was tested on a real machine. It is meant for recruit training, campus freshman contests and hobby builds.

[Repository](https://github.com/buke18/robomaster-soldier-robot) · 2026 · license: GPL-3.0; README asks for non-commercial use · last change 2026-06-17

## What you need

- Chassis: 520 DC motors with encoders, omni wheels
- Gimbal pitch and yaw: 4310 brushless motors on custom FOC driver boards
- Shooter: 1806 brushless motors with polyurethane-coated friction wheels, ESCs with PWM input
- Feeder wheel: TT gear motor driven by a TB6612
- Gimbal and chassis main controllers: STM32F407VET6
- Remote, shooter, referee and FOC boards: STM32F103C8T6; a separate power distribution board supplies all modules
- FOC board parts: DRV8313 driver, INA240 current sensing, AS5600 magnetic angle sensor
- Sensors: BMI055 IMU, IST8310 magnetometer, BMP280 barometer; radio: NRF2401 modules
- SolidWorks for the full CAD (STL files also offered); STM32 HAL and FreeRTOS for the firmware

## Build and run

1. Open the repository's GitHub Releases page. The hardware files are split into four parts under four tags; the README also points there for the other downloads.
2. Extract the CAD archive with its folder structure unchanged, otherwise textures and resources may fail to load.
3. 3D print the frame and connectors from the STL files. Order the wheel outer plates and armor outer plates as PCBs; the author used JLCPCB.
4. Order the custom boards from the PCB source files and buy parts from the bill of materials in the release.
5. Assemble the robot using the assembly manual PDF in the repository root.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/buke18/robomaster-soldier-robot/blob/main/README.md) | Overview in Chinese: motor choices, the role of each board, download links |
| Assembly manual PDF (Chinese file name) | Mechanical assembly guide, indexed as 28 pages |
| Flowchart PDF (Chinese file name) | Flowchart; contents are not described in the README |
| Seven board PDFs dated 2026-04-13 (Chinese file names except 'foc') | One each for FOC motor driver, gimbal controller, ten-axis sensor, shooter, chassis controller, referee system and remote |
| GitHub Releases (not in the file tree) | CAD, schematics, PCB sources, bill of materials and code, according to the README |
| [`LICENSE`](https://github.com/buke18/robomaster-soldier-robot/blob/main/LICENSE) | GPL-3.0 text |

## Good to know

- The author puts the total cost of a copy at about 900 to 1500 RMB.
- This is a training robot. It uses hobby motors, its own 2.4 GHz remote and a homemade referee board, so do not assume it meets official competition rules.
- Hits are detected by microswitches at the four corners of each armor plate. The referee board counts hits and sends them to the remote; a computer-side program helps track health.
- The remote has two NRF2401 modules: one sends control commands, the other receives referee data. The gimbal and chassis controllers each receive commands by radio. The stick controls are modeled on FPV drones.
- The FOC driver code has current, speed and position loops. The default mode is position plus speed. Gimbal motors talk to the main controllers over a serial link.
- The README describes no auto-aim, camera or onboard computer.
- The repository tree holds only PDFs, the README and the license. Source code and CAD cannot be browsed online and must be downloaded from Releases.
- The README gives no flashing, wiring or tuning steps, no toolchain versions, and no figures for muzzle speed, robot speed or weight.
- The license file is GPL-3.0, but the README limits use to study, exchange and non-commercial purposes and asks for credit. Ask the author if this matters to you.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
