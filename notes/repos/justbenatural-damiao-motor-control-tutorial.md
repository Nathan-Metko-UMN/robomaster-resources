# Damiao Motor Control Tutorial: beginner notes on DM joint motors and a 3-axis arm

<!-- source: https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial -->
<!-- section: embedded/tutorials -->
<!-- about: Chinese beginner notes on Damiao DM-J4310-2EC and DM-J4340-2EC motors under Ubuntu 22.04, from protocol basics to keyboard control of a three-axis arm. -->

Personal study notes in Chinese on driving Damiao DM-J4310-2EC and DM-J4340-2EC motors from Ubuntu 22.04. They run from motor and protocol basics to keyboard control of a three-axis arm. One author wrote them; no RoboMaster team, robot or season is named.

[Repository](https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial) · Makefile · license: MIT · last change 2026-06-10

## What you need

- Damiao DM-J4310-2EC motor
- Damiao DM-J4340-2EC motor
- Ubuntu 22.04 computer
- Three-axis arm for the advanced chapters
- ROS2 for the integration part named in the GitHub description (version not stated)

## Build and run

1. Clone the notes: `git clone https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial.git`
2. Enter the folder: `cd Damiao_Motor_Control_Tutorial`
3. Read the chapters in the README order: motor basics, communication protocols, robot kinematics, URDF, end pose calculation, then the two three-axis arm chapters.
4. For the first motor test, lower the speed and torque, as the README advises, to avoid arm collisions or a runaway motor.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial/blob/main/README.md) | Overview, reading order with links to seven chapters, safety note |
| [`example/`](https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial/tree/main/example) | Example folder; the README does not describe its contents |
| [`LICENSE`](https://github.com/JustBeNatural/Damiao_Motor_Control_Tutorial/blob/main/LICENSE) | MIT License text |

## Good to know

- The README gives no build, wiring, motor ID or SDK install steps. Its quick start only clones the repository and enters the folder.
- Four other top-level folders have Chinese names: basic knowledge (five chapters), basic usage tutorials, advanced usage tutorials (two chapters) and a bug log.
- The two advanced chapters cover a keyboard control program for a three-axis arm and coordinated control of several motors on that arm.
- The README's folder tree omits `example/`, the basic usage tutorials and the bug log, although all three are in the repository.
- The GitHub description also promises PC software use, SDK use and ROS2 integration. The README only says the protocol chapter explains how PC software, SDK, protocol and motor relate; it never mentions ROS2.
- This is not official Damiao documentation. The author warns that motor model, firmware, SDK version and wiring can differ, so check against the official documents.
- The arm is a general learning project. The README mentions no RoboMaster engineer robot, referee system or custom controller.
- MIT license. Created 2026-06-08 and last changed 2026-06-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
