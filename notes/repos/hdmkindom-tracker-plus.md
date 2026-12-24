# tracker_plus: ROS 2 auto-aim with yaw-acceleration EKF and rune ballistics

<!-- source: https://github.com/hdmkindom/tracker_plus -->
<!-- section: vision/prediction-ballistics -->
<!-- about: ROS 2 auto-aim code based on the rv 2024 release, with a yaw-acceleration EKF, adaptive noise, rune ballistics and a bag recorder; rune results are weak and build steps are missing. -->

Onboard-computer auto-aim code in C++ for armor plates and the power rune, modified from the 2024 "rv" open-source release. It changes the tracker filter, ballistics, serial packets, timing and bag recording. Team and robot type are not named. The author is positive about the new armor filter but reports weak rune results.

[Repository](https://github.com/hdmkindom/tracker_plus) · C++ · license: not stated · last change 2025-05-25

## What you need

- ROS 2 (version not stated)
- Hikrobot camera, inferred from `hik_camera_node.cpp` and `MvCameraControl.h` in the index files (model not stated)
- Embedded controller on a USB serial (ACM) link, with firmware matching this repository's modified rv 2024 packets

## Build and run

1. Measure the values the README lists as important: firing delay from operator key press to projectile leaving the muzzle, camera intrinsics, and the odom-to-camera transform.
2. Look at `start_rv.sh` for the normal start and `debug_rv.sh` for the debug start (purpose judged from the names). The README says the shell scripts find ACM and USB devices with a regular expression.
3. For automatic start, use `auto.sh`, which checks whether an `armor_tracker` process exists. Allow plenty of time in its section that waits for processes to start, or the tracker is killed before it is up.
4. To log data, use the bag recorder. It runs without the embedded controller and records until stopped.
5. When checking the visualization markers, the armor plate currently observed is green and the others are red.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/hdmkindom/tracker_plus/blob/master/readme.md) | Chinese change log against the rv 2024 code, open tasks and values to measure |
| [`src/`](https://github.com/hdmkindom/tracker_plus/tree/master/src) | Current source, 200 files; the subfolders below are inferred from matching paths in `.history/` |
| [`src/rm_auto_aim/armor_detector/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_auto_aim/armor_detector) | Armor plate detector and number classifier, with label file in `model/` |
| [`src/rm_auto_aim/armor_tracker/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_auto_aim/armor_tracker) | Armor tracker node; the process that `auto.sh` watches |
| [`src/rm_auto_aim/armor_solve/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_auto_aim/armor_solve) | Armor aiming solver node |
| [`src/rm_buff/buff_detector/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_buff/buff_detector) | Power rune detector |
| `src/rm_buff/buff_solve/` | Power rune aiming solver node |
| [`src/rm_buff/buff_executor/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_buff/buff_executor) | Rune trajectory solver, `BuffSolveTrajectory.cpp` and `.hpp` |
| [`src/rm_auto_record/`](https://github.com/hdmkindom/tracker_plus/tree/master/src/rm_auto_record) | Standalone bag recorder node |
| [`auto.sh`](https://github.com/hdmkindom/tracker_plus/blob/master/auto.sh) | Automatic start script that checks for the tracker process |
| [`start_rv.sh`](https://github.com/hdmkindom/tracker_plus/blob/master/start_rv.sh) | Start script |
| [`debug_rv.sh`](https://github.com/hdmkindom/tracker_plus/blob/master/debug_rv.sh) | Debug start script |

## Good to know

- The README gives no build steps, dependency list, ROS 2 version or hardware list. It is a change log that assumes you already know the rv 2024 code.
- The EKF yaw model was changed from constant speed to constant acceleration. A constant-jerk version came first, by the author's own misunderstanding, and was replaced because it was too sensitive to noise and converged too slowly.
- Process noise adapts to the filter innovation (`x_pri - x_post`), with separate terms for xyz (indices 0 to 5) and yaw (6 to 8). The author calls it good so far but still under study. Measurement noise is not adaptive; the author says it can be set very low.
- Rune results are weak: the author reports little visible effect from detector training. A direct detector-to-solver link was tried, but its callback never fired for an unknown reason, so the detector, tracker, solver chain was restored.
- Ballistics is its own package. It adds rune support based on the rv 2024 example C file, plus a one-direction model without air drag that uses the flight time from the previous solution.
- Detector, tracker and solver times are summed through one shared message header and passed to the solver to reduce delay error. No latency, hit rate or accuracy figures are given.
- Serial compatibility is unclear. The README first says the embedded side needs no change, but later says two outgoing packets and one incoming packet were modified and `packet.v_yaw` became `packet.id`, which carries the detected target ID.
- Still open in the task list: merging the interface packages, a received flag to switch between armor and rune, removing unused xyz packet fields, and three selectable processing modes.
- No license is stated. 370 of the 582 listed files are editor history or clangd index files in `.history/` and `.cache/`, so read `src/` instead. Last change was 2025-05-25.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
