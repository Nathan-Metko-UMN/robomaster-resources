# DragoPass 2026 summer training project: brief for a mecanum car with gimbal

<!-- source: https://github.com/RM-DragoPass-EC-Group/RM-Training-2026-Summer-Project -->
<!-- section: team-admin/training -->
<!-- about: DragoPass brief for 2026 recruits: groups of 7 build a remote-controlled mecanum car with gimbal in 3 stages; requirements, parts list and interview topics, no code. -->

A project brief that team DragoPass gave its RM2026 summer recruits. Groups of 7 build a small remote-controlled mecanum wheel car with a gimbal in three stages. It holds requirements, a parts list and interview topics only, with no code, CAD or schematics listed.

[Repository](https://github.com/RM-DragoPass-EC-Group/RM-Training-2026-Summer-Project) · DragoPass (The Chinese University of Hong Kong, Shenzhen) · 2026 · license: not stated · last change 2026-07-14

## What you need

- 1 C board as main controller
- 1 minimal STM32F401 board as chassis motor driver controller
- 4 chassis motors (model not stated)
- 2 ZDT42 stepper motors
- 1 wireless USB serial module for remote control
- 1 battery and 1 charger (models not stated)
- Jumper wires and assorted cables

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-DragoPass-EC-Group/RM-Training-2026-Summer-Project/blob/main/README.md) | The whole brief in Chinese: three stages, parts list, demo date, interview topics |

## Good to know

- Stage 1: assemble and wire the chassis, write the F401 motor driver, link the C board to the F401, and drive straight at a set speed with PID. Remote control is not needed yet.
- Stage 2: add the gimbal structure and its wiring, set up the wireless serial remote link, and write the chassis kinematics so the car translates in all directions and rotates under remote control.
- Stage 3: add CAN communication on the C board and gimbal motor control, so the operator can move chassis and gimbal at the same time.
- Fixed split of work: the F401 only runs the chassis motor driver modules. The C board handles all other control, including the remote link.
- Each group has 3 embedded control, 2 hardware and 2 mechanical members. Embedded control work must be managed on GitHub.
- The final demo was set for the morning of July 23. Project completion is one part of the team entry decision, but each person's actual work counts more.
- Interviews are face to face, with theory questions drawn from a question bank. Topics: C basics, interrupts and callbacks, state machines and RTOS, communication protocols, and the recruit's own project code. The bank is not in the README.
- Missing from the README: build steps, wiring diagrams, chassis motor model, battery voltage, dimensions, and numeric targets for speed or accuracy. A team reusing the brief must supply these.
- No license is stated. The attachments folder has a Chinese name and its full contents were not checked; the README links one file in it, a spreadsheet of group assignments.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
