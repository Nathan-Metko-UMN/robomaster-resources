# rm3508_can_opensource: RM3508 / C620 CAN adapter board, ACTION Lab (Northeastern, China)

<!-- source: https://github.com/NEUACTION/rm3508_can_opensource -->
<!-- section: electrical/motor-drivers -->
<!-- about: STM32F405 CAN adapter board and firmware that runs 1 ms speed and position loops for RM3508 motors through C620 ESCs, with Altium design files. -->

STM32F405 firmware and board design files for a CAN adapter between a main controller and C620 ESCs. It closes speed and position loops for RM3508 motors on the board. By ACTION Lab, Northeastern University (China); the authors offer the code and schematic for reference only.

[Repository](https://github.com/NEUACTION/rm3508_can_opensource) · C · ACTION (Northeastern University, China) · license: Apache-2.0 · last change 2019-08-18

## What you need

- Adapter board with STM32F405 and CAN transceivers (schematic and PCB included)
- C620 ESC
- RM3508 motor
- Separate main controller with a CAN port
- Keil MDK-ARM (version not stated)
- Altium Designer or a compatible viewer for the board files

## Build and run

1. Build or obtain the board from the Altium schematic and PCB files in the top level.
2. Wire CAN2 to the C620 ESC CAN port and CAN1 to the main controller.
3. Clone the repository and compile the Keil project in `MDK-ARM/`.
4. In the motor setup loop, set `Driver[i].unitMode` to `SPEED_CONTROL_MODE`, `POSITION_CONTROL_MODE` or `HOMING_MODE` (sets the position zero). The README example has position mode active.
5. Tune the speed and position PID constants in `ctrl.h`, such as `VEL_KP_3508`, `VEL_KI_3508`, `POS_KP_3508` and `POS_KD_3508`.
6. Flash the program to the board.
7. On the main controller, add `elmo.h` and `elmo.c`, or write your own sender using the commands listed in `elmo.h`.
8. Test with `VelCtrl(CANx,8192*10)`. The README says the RM3508 should turn at 10 revolutions per second.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/NEUACTION/rm3508_can_opensource/blob/master/README.md) | Modes, wiring roles, motor setup code and first test command (Chinese) |
| [`Action_User/`](https://github.com/NEUACTION/rm3508_can_opensource/tree/master/Action_User) | Application code; the README points here for `elmo.h`, the command list for the main controller |
| [`MDK-ARM/`](https://github.com/NEUACTION/rm3508_can_opensource/tree/master/MDK-ARM) | Keil project folder |
| [`Libraries/`](https://github.com/NEUACTION/rm3508_can_opensource/tree/master/Libraries) | Supporting libraries for the firmware |
| Top-level .SchDoc and .PcbDoc files | Altium schematic and PCB of the CAN adapter board (file names contain Chinese) |
| [`image/`](https://github.com/NEUACTION/rm3508_can_opensource/tree/master/image) | Image folder |
| [`LICENSE`](https://github.com/NEUACTION/rm3508_can_opensource/blob/master/LICENSE) | Apache License 2.0 text |

## Good to know

- Control is a cascaded position and speed PID. Both loops run every 1 ms, with a ramp on the speed input and a deadband on each loop.
- The setup loop covers up to 8 motors and stops at the first entry whose type is not `RM_3508`.
- One rotor turn is 8192 encoder counts. In the setup code, a speed of 1000 equals about 122 rev/s at the rotor, so units there differ from the `VelCtrl` example, where 8192*10 means 10 rev/s.
- Example values: ramp up and down 1000, position-mode speed 50, homing speed -160, homing current 0.8. Check them against your mechanism before the first run.
- PID gains must be tuned for your load. The README gives no measured tracking, step response or load results.
- The README has no parts list. It tells readers to use the schematic and PCB, or to ask the authors on WeChat.
- Not stated: Keil version, flashing tool, supply voltage, CAN bit rate and CAN IDs. Look for these in the code and schematic.
- The license is Apache-2.0, but the README also asks users to contact the authors before commercial use.
- The last change was on 2019-08-18, four days after the repository was created.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
