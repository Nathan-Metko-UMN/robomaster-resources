# Flex_Mc_Chassis: telescoping mecanum chassis firmware, Actor Thinker, season 2026

<!-- source: https://github.com/ActorThinker/Flex_Mc_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: Damiao H7 firmware for a step-climbing telescoping mecanum chassis with 3508 wheels and two Unitree GO-M8010-6 leg motors, with motor setup steps. -->

C firmware for a mecanum chassis with two motor-driven rear legs, written by team Actor Thinker (Hebei University of Science and Technology) for the new season's terrain. As of 2025-11-29 it climbed steps, still needing optimization, and could also cross rough road.

[Repository](https://github.com/ActorThinker/Flex_Mc_Chassis) · C · Actor Thinker (Hebei University of Science and Technology) · 2026 · license: not stated · last change 2025-12-14

## What you need

- Damiao H7 controller board (the only board supported in the README)
- 3508 wheel motors
- Two Unitree GO-M8010-6 leg joint motors, IDs 1 (left) and 2 (right)
- Unitree RS-485 to USB communication module, for motor reset, ID and limit setup
- Unitree motor debugging assistant (PC program)
- 24 V supply with XT30, and XT30 (2+2) cable to the motor, for bench setup
- Keil MDK project folder and STM32CubeMX `.ioc` file are included; tool versions not stated

## Build and run

1. Fold the rear legs before every power-up, including bench work. Check that each Unitree motor's green light blinks slowly; any other pattern means a fault, so cut power and reset it.
2. Bench wiring: RS-485 to USB module into the PC, 24 V on XT30, XT30 (2+2) to the motor. Open the Unitree assistant, pick the serial port and start debugging.
3. Set IDs (new motors ship as 0): query the ID, enter the new one and apply it. Use 1 for left, 2 for right. Then run automatic guidance and restore motor mode.
4. Reset a faulty motor: query the ID, run automatic guidance, then restore motor mode. Confirm the slow green blink.
5. Find joint limits: enter the motor ID, set mode to 1 and all other values to 0. Record rotor position fully folded and fully extended (or at the hard stop).
6. Put those two rotor positions into `Task_Init.h` as the position limits for that motor.
7. Connect the left leg motor to UART2 and the right leg motor to UART3.
8. To change joint gains, edit the `Joint_Init` arguments in `Start_Task` and make the same change in the watchdog callback in `WatchDog_Task.c`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ActorThinker/Flex_Mc_Chassis/blob/main/README.md) | Chinese guide: naming, joint motor control, motor reset, ID and limit setup, warnings |
| [`Task/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/Task) | By its name, the application tasks; not described in the README |
| [`Unitree/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/Unitree) | Unitree's official motor API and structs, including `modify_data` and `extract_data` |
| [`Flex_Mc_Chassis_Unitree_H7.ioc`](https://github.com/ActorThinker/Flex_Mc_Chassis/blob/main/Flex_Mc_Chassis_Unitree_H7.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/MDK-ARM) | Keil MDK project folder |
| [`FDCAN/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/FDCAN) | By its name, CAN FD bus code |
| [`IMU/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/IMU) | By its name, inertial sensor code |
| [`RM_LIB/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/RM_LIB) | By its name, a RoboMaster support library; contents not described |
| [`Core/`](https://github.com/ActorThinker/Flex_Mc_Chassis/tree/main/Core) | STM32CubeMX generated application core |

## Good to know

- Joint limits in the code fit only this chassis. They differ for every robot and motor, so measure your own before enabling the legs.
- The README suggests a rear leg initial position 0.10 (position feedback units) above the folded state.
- Unitree motors reply once per command sent, so the code starts the serial receive right after each transmit.
- `modify_data` clamps and packs commands: `K_P` and `K_W` to 0 to 25.599, torque to +/-127.99 Nm (motor side). `extract_data` checks the header and CRC, then unpacks feedback.
- Naming: `Back` is motor feedback and `Exp` is the target value; both cover only the 3508 wheel motors. Leg motor feedback has its own struct. `Rx` and `Tx` suffixes mark receive and send structs.
- Change tuning parameters in small steps, never more than 1.00 at a time.
- The Unitree motors heat up considerably. They have overtemperature protection, but the author still advises against long powered debugging sessions.
- Not covered in the README: build and flash steps, operator controls, mechanical drawings, leg geometry, step height and test data. A port to the RoboMaster C board was planned, not included.
- No license is stated, so reuse terms are unclear; ask the team. The Unitree motor manual v1.2 is included as a PDF. Last repository change: 2025-12-14.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
