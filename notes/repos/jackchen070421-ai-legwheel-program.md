# AI-LegWheel-Program: wheel-legged balancing infantry chassis firmware (team not stated)

<!-- source: https://github.com/JackChen070421/AI-LegWheel-Program -->
<!-- section: embedded/balance-control -->
<!-- about: Unfinished wheel-legged balancing infantry chassis firmware for DM-MC02 (STM32H723) with LQR, VMC and LESO at 1 kHz, plus MATLAB gain design files. -->

STM32H723 chassis firmware and MATLAB LQR files for a two-leg, two-wheel balancing infantry. The author adapts code from an older robot to a new one, using a repository laid out for AI coding agents. Unfinished: no gimbal or gas springs are fitted, and the active LQR gains are unconfirmed.

[Repository](https://github.com/JackChen070421/AI-LegWheel-Program) · C · license: not stated · last change 2026-10-27

## What you need

- Main controller: DM-MC02 (STM32H723VGTx)
- Joint motors: 4 x DM-8009P (exact variant and reduction ratio unconfirmed)
- Wheel motors: 2 x M3508 with C620 ESCs
- IMU: DM IMU or N100 (firmware supports both; the one on the robot is unconfirmed)
- Remote: ET16S with SBUS receiver
- Debug: wireless DAPLink or ST-Link, plus VOFA for live plots
- Power: battery, relay, then power distribution board
- Software: Keil MDK with FreeRTOS firmware
- MATLAB/Simulink for the LQR design files

## Build and run

1. Read `docs/02-architecture/environment.md` for the toolchain versions, installation and self-check.
2. Open `firmware/LegWheel/MDK-ARM/LegWheel.uvprojx` in Keil and build. The output is `MDK-ARM/LegWheel/LegWheel.hex`.
3. Do not regenerate code from the CubeMX `.ioc`. It is older than `freertos.c`, and regenerating would overwrite user code.
4. Before powering the motors, settle which LQR gain set is active, using `docs/00-plan/todo/01-k-matrix.md` and `docs/03-theory/k-matrix.md`.
5. Check mass, wheel track and other values against `docs/04-parameters/parameters.md`, which the project treats as its single source of truth.
6. Flash with wireless DAPLink or ST-Link. The README says detailed flashing steps are still to be written.
7. Watch the 13 VOFA channels at 115200 baud while debugging.

## Where things are

| Path | What is there |
|---|---|
| `firmware/LegWheel/` | Chassis firmware, Keil project |
| `simulation/chassis-lqr/` | MATLAB/Simulink files for the LQR gains |
| `docs/02-architecture/system.md` | Hardware, control and communication structure |
| `docs/02-architecture/build-and-flash.md` | Build and flash notes |
| `docs/02-architecture/environment.md` | Toolchain requirements and versions |
| `docs/02-architecture/hardware-overview.md` | Older description of structure and wiring |
| `docs/03-theory/k-matrix.md` | Draft notes on the three LQR gain candidates |
| `docs/04-parameters/parameters.md` | Parameter register |
| `docs/00-plan/open-questions.md` | List of 16 top-priority open questions |
| [`AGENTS.md`](https://github.com/JackChen070421/AI-LegWheel-Program/blob/main/AGENTS.md) | Entry point and rules for AI coding agents |
| [`shortcut.md`](https://github.com/JackChen070421/AI-LegWheel-Program/blob/main/shortcut.md) | Git and GitHub workflow rules |
| [`CHANGELOG.md`](https://github.com/JackChen070421/AI-LegWheel-Program/blob/main/CHANGELOG.md) | Change and rollback record |

## Good to know

- Three candidate LQR gain sets are in the repository and the README does not know which one takes effect. Resolve this before running the robot.
- The control task runs at 1 kHz: IMU navigation, observer, chassis controller, motor output. It uses a 4x10 gain matrix computed in real time from 40x6 fitted coefficients, plus VMC, LESO and a quaternion EKF.
- States are NORMAL, RECOVERING, JUMPING, JOINT_DEBUG, ESTOP, STEP_UP and SPIN. The README gives no test results for any of them.
- Chassis mass is given as 14.3 kg and each wheel as 0.55 kg, both reported verbally. The basis of the 14.3 kg figure, a 0.788 versus 1.067 mismatch and the wheel track definition are open issues.
- The gimbal exists only as code skeletons (`Cloud`, `board_comm`). `BOARD_COMM_GIMBAL_PRESENT=0`, so the board-to-board link receives but does not send.
- CAN1 carries the joints, CAN2 the wheels with room reserved for a gimbal, and CAN3 the board-to-board link. The emergency stop and state mapping are still listed as open top-priority items.
- The Keil build was confirmed by the author on 2026-10-19. CMake is not used. The README does not report the new robot balancing or driving.
- The `researchs/` reference folder is cited often but is not in the top-level listing, and large files are git-ignored. Expect to find the DM-MC02 and other vendor files elsewhere.
- No license is stated. The README cites 2023 balancing infantry material from Shanghai Jiao Tong University as study-only, with no commercial use without permission, and also lists Shanhai Mecha chassis and gimbal code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
