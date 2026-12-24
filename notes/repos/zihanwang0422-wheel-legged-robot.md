# wheel-legged-robot: STM32H723 firmware and build notes for Damiao's balancing robot

<!-- source: https://github.com/zihanwang0422/wheel-legged-robot -->
<!-- section: embedded/balance-control -->
<!-- about: STM32H723 firmware and build notes for Damiao's open wheel-legged robot with four DM4310 joints, two hub motors and PS2 gamepad control. -->

One builder's copy of Damiao's open wheel-legged robot, with notes on wiring, motor zeroing, flashing and gamepad driving. It uses four DM4310 joint motors, two hub motors and a DM-MC02 board. It balances, drives and turns; posture control does not work with the 3D-printed legs. No RoboMaster team is named.

[Repository](https://github.com/zihanwang0422/wheel-legged-robot) · C · license: MIT · last change 2026-03-30

## What you need

- DM-MC02 development board (STM32H723)
- 4 DM4310 joint motors
- 2 Damiao hub motors (README calls them "DM60")
- PS2 gamepad and receiver
- ST-Link programmer
- 24 V supply for the board; the robot carries a lithium battery
- 3D-printed structural parts
- Keil MDK 5
- STM32CubeProgrammer; STM32CubeMX only to change the setup, since the README says its project is already configured

## Build and run

1. Print the parts from the cloud drive link in the README. The author changed the hub motor part dimensions.
2. Wire the robot from the diagrams in the README and the wiring diagram folder.
3. Connect the PS2 receiver: CLK to PE13, CS to PE9, CMD to PA2, DAT to PA0, VCC to SBUS 3.3V, GND to SBUS GND.
4. Build the project in Keil MDK 5 to get a HEX file. If the compiler reports errors, change the compiler version in Options for Target.
5. Connect the ST-Link and flash the HEX with STM32CubeProgrammer. Power the board from either the ST-Link VCC or 24 V, not both.
6. Zero the motors: open the debug assistant, move the motors to the zero position in the README photo, and send `z`.
7. Hold the robot by hand and press START. Push the left stick up to enter standing balance.
8. Drive with the right stick: up is forward, left turns counterclockwise, right turns clockwise. SELECT zeroes the roll angle.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zihanwang0422/wheel-legged-robot/blob/main/README.md) | Main guide in Chinese: wiring, zeroing, flashing, CAN examples, gamepad controls |
| [`DM-balanceV1/`](https://github.com/zihanwang0422/wheel-legged-robot/tree/main/DM-balanceV1) | By its name, the balancing robot firmware project; its contents were not listed |
| [`simulation/`](https://github.com/zihanwang0422/wheel-legged-robot/tree/main/simulation) | Simulation files; the README does not describe them |
| [`README.assets/`](https://github.com/zihanwang0422/wheel-legged-robot/tree/main/README.assets) | Images used by the README, including wiring and zero position pictures |
| [`readme_cn.md`](https://github.com/zihanwang0422/wheel-legged-robot/blob/main/readme_cn.md) | Second readme, marked as Chinese; its text was not reviewed |
| [`LICENSE`](https://github.com/zihanwang0422/wheel-legged-robot/blob/main/LICENSE) | MIT license |

## Good to know

- Posture control does not work with the 3D-printed legs. The README says the program for the machined version can do it.
- The battery is heavy, so a person must support the robot during startup.
- The README gives backward motion as left stick down, while forward is right stick up. This may be a typo; test it with the wheels off the ground.
- The long code listings are single-motor DM4310 examples, not the balance controller. One main.c reads motor registers over FDCAN at 1 Mbit/s, the other sends MIT mode commands from the TIM3 interrupt.
- The register-reading main.c never starts TIM3 or calls `dm_motor_init()`, so it looks incomplete as printed. The MIT mode main.c does both.
- The example sets motor ID 0x01, position limit 12.5, speed limit 30, torque limit 10, kp 0, kd 1 and a speed target of 1.0, so expect the motor to turn. Check these values against your own motors.
- Chinese comments in the README code are corrupted. Control theory is not explained; the README links to a Zhihu article on RoboMaster balancing infantry control and to Damiao's documents.
- The design comes from Damiao's Gitee repository `kit-miao/wheel-legged`. Compare with it first, since this README does not list what was changed in the firmware.
- The README gives no full bill of materials, robot mass, speed or balance test results, and mentions no gimbal, shooter or referee system. The license is MIT.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
