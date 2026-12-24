# Robowarrior 2023 embedded control code (Wuhan University of Technology)

<!-- source: https://github.com/HakiMeow/RM -->
<!-- section: embedded/robot-code -->
<!-- about: Partial 2023 C control code from Wuhan University of Technology for hero, infantry and wheel-legged infantry, with hero firing logic and sentry serial packet formats documented. -->

Partial C embedded control code from the Robowarrior team for the 2023 season, with folders for hero, infantry and wheel-legged infantry. The README marks remote driving, gimbal control and single and burst fire as done; auto-aim, power limit and referee system communication are still open.

[Repository](https://github.com/HakiMeow/RM) · C · Robowarrior (Wuhan University of Technology) · 2023 · license: not stated · last change 2024-08-02

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HakiMeow/RM/blob/main/README.md) | Task checklist, hero firing sequence, sentry serial packet tables, links to a control block diagram on boardmix.cn and a Zhihu article on power limiting |
| [`Hero/`](https://github.com/HakiMeow/RM/tree/main/Hero) | Hero folder; the README describes the hero firing state machine and relay control of gimbal power |
| [`Infantry/`](https://github.com/HakiMeow/RM/tree/main/Infantry) | Infantry folder |
| [`Wheel_Leg_Infantry/`](https://github.com/HakiMeow/RM/tree/main/Wheel_Leg_Infantry) | Wheel-legged infantry folder; not described in the README |
| [`rm_vision/`](https://github.com/HakiMeow/RM/tree/main/rm_vision) | Vision folder, judging by its name; not described in the README |
| [`AI/`](https://github.com/HakiMeow/RM/tree/main/AI) | Not described in the README; may be the sentry code, but check the contents |
| Folder with a Chinese name (last in the list) | Circuit wiring diagrams, according to the folder name |

## Good to know

- The README gives no main controller, motor models, toolchain, build steps or flashing steps. Look for project files inside each robot folder before planning any reuse.
- Hero firing: moving the remote switch from middle to up starts the friction wheels. At full speed, the feeder runs until a microswitch detects a loaded projectile. A fire command turns the feeder motor 36 degrees, and loading restarts after a delay.
- Hero fire command is the remote switch moved down or a mouse click. Holding the switch down for a period selects burst fire.
- Sentry receive packet, 24 bytes: start byte 0x5A, five floats (vx_set, vy_set, wz_set, yaw_add, pitch_add), 1-byte mode, 2-byte CRC. The table labels the CRC as u8 but gives it 2 bytes, so check the code.
- Sentry send packet, 15 bytes: start byte 0x5A, three floats (vx, vy, wz) for chassis odometry, 2-byte CRC. Receiving chassis motion commands and sending odometry are both marked done.
- Unchecked in the README: gimbal commands from the onboard computer, auto-aim, keyboard and mouse control, power limit allocation, referee system communication, and the sentry's control mode selection and automatic control API.
- Spinning is only partly done. Open items include gyro drift calibration, slip ring installation, a smooth exit, a period of no response after exit, and feedforward on the gimbal yaw motor.
- The README says the code for three robot types was identical when written and would be split later. It may be out of date: the repository last changed on 2024-08-02, while the task list dates from March 2023, before an April 21-23 competition in Shanghai.
- No license is stated. Ask the authors before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
