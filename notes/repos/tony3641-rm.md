# RM: block-stacking robot firmware and design report, Team 14, RoboMaster Summer Camp 2018

<!-- source: https://github.com/tony3641/RM -->
<!-- section: embedded/robot-code -->
<!-- about: C firmware and design report for Team 14's block-stacking mecanum robot at the RoboMaster 2018 summer camp, with C++ solvers for filling an 8x8 block grid. -->

C firmware and a long design report for a mecanum robot that grips, stores and places blocks, built by seven people of Team 14 at the RoboMaster 2018 summer camp. It is a camp project, not a RoboMaster competition robot. The report covers mechanics, control, color-based vision, path-filling algorithms and a phone app.

[Repository](https://github.com/tony3641/RM) · C · 2018 · license: not stated · last change 2018-09-24

## What you need

- 4x 3508 motors with encoders (chassis, mecanum wheels)
- 2x 2006 motors (lift arm)
- 1x 2006 motor (gripper)
- 1x 3508 motor and a photoelectric (laser) sensor (storage conveyor)
- Manifold onboard computer, linked to the main controller by UART (vision)
- OpenCV and Kotlin (vision)
- Android phone plus a PC running an HTTP server (block layout app)
- Main controller model: not stated

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tony3641/RM/blob/master/README.md) | Full design report in Chinese: requirements, control choices, algorithm versions with C++ source, timing tables, lessons learned |
| [`User/`](https://github.com/tony3641/RM/tree/master/User) | Not described in the README; by its name, probably the application source code |
| [`Inc/`](https://github.com/tony3641/RM/tree/master/Inc) | Not described in the README; by its name, probably the C header files |
| [`Project/`](https://github.com/tony3641/RM/tree/master/Project) | Not described in the README; by its name, probably the IDE project files |
| [`Doc/`](https://github.com/tony3641/RM/tree/master/Doc) | Not described in the README; by its name, probably documentation |
| [`images/`](https://github.com/tony3641/RM/tree/master/images) | By its name, probably the pictures used in the report |

## Good to know

- No build, flash or wiring instructions are given, and neither the main controller nor the toolchain is named. Expect to work these out from `Project/`.
- Gripper: the team compared open-loop stall, PID with a low-pass filter, and PID with an enlarged target. They chose low-current open-loop stall because rigid blocks gained little from the other two.
- Chassis uses closed-loop PID on wheel speed, with the stick reading as input, for a more linear feel. The lift arm is a parallel four-bar linkage held in position by PID, with rubber bands offsetting gravity.
- Conveyor friction made PID settle early, and integral action took about 5 s to correct the error. They planned a larger integral term to force overshoot, and redesigned the storage bay with slide grooves to keep the plates level.
- The algorithm fills an 8x8 grid with eight paths: each of four colors has four points, joined in two pairs. Version 1.0 is brute-force search; 2.0 and 2.1 use dynamic programming over the boundary between filled and empty cells.
- In 14 tests with a 60 s limit, Version 1.0 failed to finish 5. Version 2.1 finished all, 13 of them in about 3.7 to 4.2 s and one in 18.1 s. Version 2.0 is similarly fast but can return paths with closed loops.
- Version 2.1 is the one they ported. Version 2.2 only counts solutions and does not output a layout. The solver needs about 1 GB of memory, so the phone app sends the job to a PC over HTTP.
- The README links `RM-Final.zip`, `deepdark-cv.zip` and `breathless-server.zip`, but none is in the top-level file list. The firmware, vision and server downloads may therefore be missing.
- No license is stated. Related repositories: `tony3641/RM_Rewrite` (alpha framework, author asks for debugging help) and `tony3641/RM_Block_Assistant` (phone app). Frame is 480 mm x 500 mm.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
