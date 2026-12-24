# Hero-master: HLL hero robot firmware for the RoboMaster Type A board (2022 code, 2023 use)

<!-- source: https://github.com/ZQ-M/Hero-master -->
<!-- section: embedded/robot-code -->
<!-- about: Team HLL's hero firmware for the Type A board (2022 code, used in 2023), with a serial PID tuning shell and software power limiting; auto-aim, supercapacitor and UI are unfinished. -->

Embedded control firmware in C for team HLL's hero robot. It was written for 2022, then adapted for a 2023 provincial contest and the Central China invitational. Driving, gimbal control and software power limiting are marked done, with basic shooter speed setup; auto-aim, supercapacitor control and the operator UI are not.

[Repository](https://github.com/ZQ-M/Hero-master) · C · HLL (Jiangsu University of Science and Technology) · 2023 · license: not stated · last change 2023-06-08

## What you need

- RoboMaster Development Board Type A
- Chassis: 4x 3508 motors with C620 ESCs on CAN1
- Gimbal: 2x GM6020 motors on CAN2
- Shooter: 3508 feeder motor and 2 friction wheel motors; the README lists C610 ESCs on CAN2 but also C615 ESCs on timer 2, so check the code
- Ammo hatch servo on timer 2 (channels 1, 3 and 4 shared with the C615 ESCs)
- WT61C external gyroscope on serial port 6
- RoboMaster remote and receiver, through a signal inverter, on serial port 1
- Referee system on serial port 8; Intel NUC for auto-aim data on a serial port the README leaves as "x"
- Keil MDK5 and STM32CubeMX (versions not stated)

## Build and run

1. The README gives no build or flash steps. It names Keil MDK5 as the toolchain, so start from the project in `MDK-ARM/`.
2. Open `hero.ioc` in STM32CubeMX to check pins, CAN, serial ports and timers against your wiring.
3. After power-on, check that the green LED blinks twice per second, which means the system is running.
4. Read the 8-LED row: a lit LED means that module is online. Order: receiver, chassis motors, gimbal motors, feeder motor, NUC, referee system, supercapacitor, gyroscope.
5. Connect a serial terminal to serial port 3 and send `?` to list the shell commands, including those for PID tuning. Commands need no line ending. The authors recommend XCOM v2.8 or later.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZQ-M/Hero-master/blob/master/README.md) | Wiring list, LED meanings, remote and keyboard controls, done and to-do lists (Chinese) |
| [`hero.ioc`](https://github.com/ZQ-M/Hero-master/blob/master/hero.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/ZQ-M/Hero-master/tree/master/MDK-ARM) | Keil MDK project folder, by its standard name |
| [`User/`](https://github.com/ZQ-M/Hero-master/tree/master/User) | Probably the team's own code; contents not described in the README |
| [`RobotConfig/`](https://github.com/ZQ-M/Hero-master/tree/master/RobotConfig) | Probably robot settings, judging by the name; contents not described |
| [`Core/`](https://github.com/ZQ-M/Hero-master/tree/master/Core) | Standard CubeMX folder for startup and peripheral setup code |
| [`Drivers/`](https://github.com/ZQ-M/Hero-master/tree/master/Drivers) | Standard CubeMX folder for STM32 driver libraries |
| [`Middlewares/`](https://github.com/ZQ-M/Hero-master/tree/master/Middlewares) | Standard CubeMX folder for third-party middleware |

## Good to know

- Open problems listed: sending on serial port 8 is broken, so the operator UI does not work; the 42 mm single-shot stop needs work; the pitch limit is unreliable because the encoder belt slips.
- Auto-aim, the new supercapacitor and supercapacitor management are still on the to-do list, although a key (G), a serial link and status LEDs are assigned to them.
- Chassis power limiting is done purely in software. Fire-rate and muzzle-speed control from referee data is marked neither done nor open; the authors say that data is unreliable.
- Referee system parsing appears twice in the log, once as done and once as open. Test it before relying on it.
- The onboard gyroscope is not used. Attitude comes from the external WT61C, so another robot needs that part or a new driver.
- Kalman filtering of sensor data and low-pass or ramp filtering of remote and motor data are not done. The authors note steps and delay when slow data feeds faster loops.
- Keyboard: WASD drive, Shift speed up, Ctrl switch between follow and spinning, E friction wheels, R ammo hatch, left click continuous fire, right click three shots. The hatch function on the remote is disabled.
- The README calls this the final pre-competition version for 2023 and says it is not a public library. No license is stated, so ask the authors before reusing code.
- No PID values, test results, mechanical data or build instructions are given in the README. The last change was 2023-06-08.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
