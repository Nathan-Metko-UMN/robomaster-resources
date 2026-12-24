# RMUA 2023-2024 Elite Competition drone simulator: sample usage guide (RoboMaster organizers)

<!-- source: https://bbs.robomaster.com/article/9607 -->
<!-- section: autonomy/simulation -->
<!-- about: Organizer guide to installing and controlling the RMUA 2023-2024 Elite Competition drone simulator through ROS Noetic, with topics, axes and calibration board sizes. -->

Three-page setup guide from the RMUA organizers, dated 2024-02-07, for the sample drone simulator and field model released before the 2023-2024 AI Challenge Elite Competition. It is tied to that season's course and to ROS Noetic, so check newer releases before relying on it.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/RM2023/RMUA%202023-2024%20%E7%B2%BE%E8%8B%B1%E8%B5%9B%E6%A8%A1%E6%8B%9F%E5%99%A8%E6%A0%B7%E4%BE%8B%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/9607) · 3 pages · RoboMaster Organizing Committee · 2024

## Key points

- Two downloads are offered: a field model that can be imported into a simulator such as Gazebo, and a ready-to-run Linux simulator built on that model. Both are given as wget links in the PDF; we have not tested whether they still work.
- The simulator talks to your code through ROS nodes: it publishes drone attitude, IMU and camera images, and accepts control commands. Topic names and the settings file folder point to AirSim as the base.
- It simulates moving obstacles in real time and adds a side wind when the drone enters the zone from frame 8 to frame 0.
- Passing through task frames and scoring are not implemented, so a team that wants scored practice runs has to add that logic itself.
- Axes: X points forward from the drone's starting attitude, Y right and Z down, with the start at (0, 0, 0.8). This differs from the real competition field frame, so convert coordinates before reusing waypoints.
- Setup: install ROS Noetic desktop-full and catkin tools, unzip the simulator, copy settings.json to ~/Documents/AirSim, start roscore, then run RMUA.sh in a second terminal. Source devel/setup.bash to load the custom message types, then use rqt to view topics and control the drone.
- Sensor topics cover a downward camera, a left and right stereo RGB pair, the IMU, ground-truth pose and motor PWM. PWM motor order is 0 front right, 1 rear left, 2 front left, 3 rear right.
- Three command levels are available: raw rotor PWM, body-frame velocity, and angular rate plus thrust. This lets a team test anything from a low-level controller to a simple velocity planner.
- Camera calibration targets are included in the simulator: a chessboard with 8 x 11 inner corners and 20 mm squares, and a 6 x 6 AprilGrid with 88 mm tags and 26.4 mm small squares.
- The organizers say the sample is only for early practice. Real prop sizes and textures follow the official competition, so do not tune vision only on the simulator's look.

## Where to look

| Pages | Topic |
|---|---|
| 1 | What the simulator does and leaves out, axes, field model link, ROS install |
| 1-2 | Simulator download, setup and launch commands |
| 2-3 | ROS topics for cameras, IMU, ground truth and motor PWM |
| 3 | Control command topics and calibration board sizes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
