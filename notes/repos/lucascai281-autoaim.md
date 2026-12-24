# autoaim: ROS 2 auto-aim recruit assignment, Hello World (Zhejiang University), 2026

<!-- source: https://github.com/LucasCai281/autoaim -->
<!-- section: vision/tutorials -->
<!-- about: ROS 2 Humble auto-aim recruit assignment from Hello World (Zhejiang University), with blanks for armor plate detection, pose solving, prediction and visualization. -->

Simplified ROS 2 auto-aim framework used as the main recruiting assignment of the Hello World vision group. It splits armor plate detection, pose solving, motion prediction and result display into packages with spaces for the recruit to fill in. It is a teaching framework, not a complete robot auto-aim system.

[Repository](https://github.com/LucasCai281/autoaim) · C++ · Hello World (Zhejiang University) · 2026 · license: not stated · last change 2025-12-18

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- ros-humble-camera-info-manager
- ros-humble-image-transport packages
- rviz2 or Foxglove to view the image topics
- Test data archive bag.7z (not in the top-level file list)

## Build and run

1. Install the dependencies: `sudo apt-get install ros-humble-camera-info-manager` and `sudo apt-get install ros-humble-image-transport*`.
2. Run `colcon build` in the workspace root. If dependencies are still reported missing after installing them, delete the `build` and `install` folders and build again.
3. Extract `bag.7z` into the workspace root to get `bag/easy`, `bag/normal` and `bag/hard`.
4. Set `BAG_NAME` in `replay.sh` to the bag you want, then run `bash replay.sh`.
5. Fill in the blanks in the four task packages, following the README inside each one.
6. Subscribe to `autoaim/result_visualization/result_image` in rviz2 or Foxglove to check the final result.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LucasCai281/autoaim/blob/main/README.md) | Setup, task list, test bag descriptions and submission rules |
| `src/autoaim_interfaces` | Custom ROS 2 messages shared by the packages |
| `src/autoaim_detector` | Task 1: find armor plates in the image and publish detections |
| `src/autoaim_locator` | Task 2: solve armor plate pose in the camera frame |
| `src/autoaim_predictor` | Task 3: choose a plate, track it and predict its pose |
| `src/autoaim_result_visualization` | Task 4: draw the predicted pose back onto the image |
| [`replay.sh`](https://github.com/LucasCai281/autoaim/blob/main/replay.sh) | Plays back a test bag; set BAG_NAME here |
| [`record.sh`](https://github.com/LucasCai281/autoaim/blob/main/record.sh) | Records test data to a bag |

## Good to know

- The README says spaces are left for the recruit's own code, so do not expect a finished auto-aim. It does not say whether this copy contains any completed solutions.
- The exercise depends on the test bags, but `bag.7z` is not in the top-level file list and the README gives no download link. Without it you must record your own data.
- Three difficulty levels: easy is one robot moving without rotation; normal is one robot moving and rotating; hard is several robots with different numbers, all moving and rotating, with one plate to predict and mark on each.
- The bags hold compressed images from a Hikrobot CS01610UC industrial camera plus the camera intrinsics. Images are decompressed when read back.
- The README describes work on recorded video only. It mentions no gimbal control, serial link, trajectory compensation or firing logic.
- The final visualization is the main basis for grading. Recruits must also submit a document covering approach, algorithms, implementation details, setup and how to run it.
- Recruits may change the framework, including topics, messages and packages. For deep learning detection, the README says recruits can ask the group chat owner for a set of already labeled data.
- No license is stated. The repository was created and last changed on 2025-12-18, and the README gives no accuracy or speed figures.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
