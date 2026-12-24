# RM2023 engineer robot firmware, three versions, Storm (NCIST), season 2023

<!-- source: https://github.com/zh-LuoXuan/RM2023-EngnieerRobot -->
<!-- section: embedded/engineer-control -->
<!-- about: Storm's 2023 engineer robot firmware in C for test, regional and national versions, with a design write-up, test log and swerve fixes; no CAD or build steps. -->

C firmware and a design write-up for the 2023 engineer robot of team Storm, North China Institute of Science and Technology. It covers a rebuilt 2022 test robot, the regional robot and the redesigned national finals robot. Mechanisms get short text and pictures; boards and wiring appear only as pictures.

[Repository](https://github.com/zh-LuoXuan/RM2023-EngnieerRobot) · C · Storm (University of Emergency Management) · 2023 · license: not stated · last change 2025-03-02

## What you need

- Two main controller boards (main and secondary); MCU model not stated in the README
- Keil MDK
- ST-Link or J-Link debugger
- Four M2006 motors driving eight friction wheels (regional ore flipper only)
- Air pump, suction cups, solenoid valves and air cylinders, including a rotary cylinder for the rescue hook
- Photoelectric sensor in the gripper for catching falling ore
- Microswitches for gripper homing
- Gyroscope on the chassis

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zh-LuoXuan/RM2023-EngnieerRobot/blob/main/README.md) | Design write-up in Chinese: requirements, mechanisms, boards, control functions, test log, version history, solved problems |
| [`README/`](https://github.com/zh-LuoXuan/RM2023-EngnieerRobot/tree/main/README) | Folder beside the write-up, probably its pictures; contents not listed |
| Folder starting with 2022 (Chinese name) | Firmware for the 2022 engineer rebuilt as a test robot |
| First folder starting with 2023 (regional, Chinese name) | Firmware for the regional robot |
| Second folder starting with 2023 (national finals, Chinese name) | Firmware for the redesigned national finals robot |

## Good to know

- No build, flash or wiring instructions are given, and no CAD files are listed. The folder contents were not visible for this note, so check for a Keil project in each version first.
- The frame extends; there is no robot arm. The regional robot is described as suction cups plus an ore flipper, yet the version history lists a gripper. The national robot separates gripping from exchange, drops the flipper and extends with air cylinders on slide rails.
- Design targets: 0 to 500 mm reach and 0 to 1000 mm lift for pickup; 0 to 300 mm reach, 0 to 900 mm lift and 225 mm side travel each way for exchange. These are goals, not measured results.
- Swerve fix: wheels steered the wrong way because the 2022 code was too long for its task time slice and changed its direction flag several times. The team rederived the kinematics and rewrote the code; it worked on 2023-03-18.
- The README is inconsistent on the drive: the mechanical section shows a mecanum chassis, while the control section and test log describe swerve with steering and drive motors. Check the code of the version you want.
- Test log: the gripper reached 5 N and met the requirement. The pump and suction cups built vacuum too slowly and pulled too weakly. The ore flipper design failed its check on 2023-03-12.
- Ore exchange at levels 0 to 3 worked in tests on 2023-04-02 and 04-03 but was too slow. Mid-air catching was unstable with a drop height limit on 04-01; a 04-02 entry calls it stable, but that result sits in an exchange test row.
- Other fixes: gripper homing was preempted by other tasks until its task creation was moved; chassis yaw drift was treated with filtering or integration in software; a faulty microswitch was rewired and replaced.
- No license is stated, so ask the authors before reusing code. The test log ends on 2023-04-03 and the version history on 2023-04-04, so the README has no dated results for the later national robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
