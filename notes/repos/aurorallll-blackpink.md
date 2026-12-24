# BlackPink: two-arm engineer robot firmware, 3SE (Southeast University), 2023

<!-- source: https://github.com/AURORALLLL/BlackPink -->
<!-- section: embedded/engineer-control -->
<!-- about: Two-board STM32 firmware for 3SE's 2023 two-arm engineer, with manual and automatic ore pickup, transfer, storage and exchange; no build instructions. -->

C firmware for the 2023 engineer of team 3SE, Southeast University. One arm catches ore and a second arm exchanges it, with manual and automatic sequences. The code is split into two projects, one per STM32 board. The README covers hardware and operator modes but not building.

[Repository](https://github.com/AURORALLLL/BlackPink) · C · 3SE (Southeast University) · 2023 · license: MIT · last change 2024-09-07

## What you need

- Master board: STM32F427IIH6 (A board)
- Servant board: STM32F407IGH6TR (C board), linked to the master by UART
- DJI GM3508 x8 on CAN: 4 chassis, 2 lift, 2 platform
- DJI GM6020 x2 (catching-arm pitch) and GM2006 x3 (2 catching-arm extension, 1 exchange-arm roll), all on CAN
- Damiao DMJ4310 x2 on CAN: exchange-arm pitch, left and right
- LK MG4005 on RS485: exchange-arm yaw
- Haitai DMR4315 on RS485: gimbal
- WitMotion WT931 gyro on UART: gimbal
- WitMotion JY_ME02 encoders x2 on CAN: platform left and right

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AURORALLLL/BlackPink/blob/main/README.md) | Motor, sensor and bus list for each board, code layers, operator modes, and a worked example of picking ore from the large resource island |
| [`Engineering_BlackPink_23_Master/`](https://github.com/AURORALLLL/BlackPink/tree/main/Engineering_BlackPink_23_Master) | Firmware project for the master A board: gimbal, both arms and the platform |
| [`Engineering_BlackPink_23_Servant/`](https://github.com/AURORALLLL/BlackPink/tree/main/Engineering_BlackPink_23_Servant) | Firmware project for the servant C board: four chassis motors and two lift motors |
| [`LICENSE`](https://github.com/AURORALLLL/BlackPink/blob/main/LICENSE) | MIT license text |

## Good to know

- The README gives no build, flash or wiring steps and names no IDE, toolchain or RTOS. Check the project files in the two firmware folders first.
- Code has three layers: BSP for peripheral functions, Motion for the actions a task performs, and Task for the tasks themselves.
- There are four operator modes: each of the two arms has a pickup mode and an exchange mode. Spinning is listed in every mode except catching-arm exchange.
- Automatic sequences include catching ore in the air, passing ore from the catching arm to the exchange arm, storing and retrieving ore on the robot, and holding ore clear while driving.
- Automatic sequences check mechanism state and can wait for an operator key press at set points. A separate key forces the next pose if a mechanism sticks.
- Manual pickup uses four platform height levels: initial, ground ore, small resource island, large resource island. One key steps up, one steps down, and others extend, fine-tune and retract.
- Exchange-arm exchange mode fine-tunes lift, platform, gimbal and arm pitch, roll and yaw, and can move along the suction cup direction. Catching-arm exchange mode fine-tunes only lift and extension. No vision or custom controller input is described.
- The top level has no CAD, schematics or key map file, and the README gives no test results. Key functions are described only as example keys A to E. The README links one Bilibili video (BV1Fp4y1n7fM).
- MIT license: reuse and changes are allowed if the copyright and license notice are kept. The last repository change was 2024-09-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
