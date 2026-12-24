# Vanguard vision group recruiting tasks: ROS 2 and OpenCV exercises, July 2023

<!-- source: https://github.com/CodeAlanqian/vision-recruit-task-2023-7 -->
<!-- section: team-admin/recruiting -->
<!-- about: Vanguard's 2023 vision recruiting tasks: five ROS 2 and OpenCV warm-ups and a three-week C++ armor plate detection test with footage, but no solution code. -->

Task sheets the Vanguard team's vision group used to test new recruits in summer 2023. Five warm-up exercises lead to a three-week test: detect armor plates and their color in supplied footage. It holds assignments and footage only, with no solution code.

[Repository](https://github.com/CodeAlanqian/vision-recruit-task-2023-7) · VANGUARD (South China Normal University, Foshan Campus) · 2023 · license: not stated · last change 2023-07-30

## What you need

- Ubuntu 22.04 (the task assumes a virtual machine)
- ROS 2 (distribution not named)
- OpenCV 4
- C++ for the armor plate test; C++ or Python for the warm-ups, C++ preferred
- A computer camera for warm-up tasks 4 and 5

## Build and run

1. Copy `vision_task.tar` to the Ubuntu 22.04 machine and unpack it with a Linux command, for example `tar -xf vision_task.tar`.
2. Play the footage with the ROS 2 bag player. The README writes `rosbag play`; the ROS 2 form is `ros2 bag play <bag folder>`.
3. Write your own C++ node that takes the images, boxes each armor plate and labels its color.
4. Optional advanced task: recognize the number on each armor plate and label it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CodeAlanqian/vision-recruit-task-2023-7/blob/main/README.md) | All five warm-up tasks, the armor plate test, dates and submission rules |
| [`vision_task.tar`](https://github.com/CodeAlanqian/vision-recruit-task-2023-7/blob/main/vision_task.tar) | Archived video footage for the armor plate test, played back as a ROS 2 bag |
| [`ArmorDetection.png`](https://github.com/CodeAlanqian/vision-recruit-task-2023-7/blob/main/ArmorDetection.png) | Image file, named after the armor plate detection test |
| Two Markdown files with Chinese names | Separate sheets for the warm-up tasks and the armor plate test, both linked from the README |

## Good to know

- Warm-ups 1 to 3: publish the current time on a topic; convert a point between two 2D coordinate frames with a service; recognize an object in a picture with OpenCV.
- Warm-ups 4 and 5: one node publishes camera images and a second recognizes objects in them; then add a service that returns object coordinates and compare topics with services for real-time use.
- The test ran from August 1 to August 21, 2023, so three weeks is the intended length.
- Recruits submitted a personal GitHub repository with code, a demo video and a README covering the process, problems and fixes. The link was posted in a QQ group.
- There is no reference solution, scoring rubric or accuracy target, so a team reusing the test must write its own grading criteria.
- The README does not give the bag's topic names, image size, frame rate or length. Inspect the unpacked bag before planning around it.
- The test stops at detection and color. The README explains that real auto-aim sends the plate's angle relative to the barrel to an embedded controller, but recruits are not asked to do that.
- No license is stated. The repository was created and last changed on July 30, 2023. The README does not name the team's university.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
