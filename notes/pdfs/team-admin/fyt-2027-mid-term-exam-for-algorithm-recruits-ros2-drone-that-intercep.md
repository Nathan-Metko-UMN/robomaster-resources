# FYT 2027 mid-term exam for algorithm recruits: ROS2 drone that intercepts darts

<!-- source: https://github.com/xiongchengjun217115/robomaster_mid_exam -->
<!-- section: team-admin/training -->
<!-- about: Four-page ROS2 trainee exam: simulate a drone, track a dart with a Kalman filter, and intercept it. -->

A 4-page mid-term task sheet that a team labeled FYT gave its algorithm trainees for the 2027 season. Trainees write ROS2 packages that simulate a drone, track a dart from noisy radar station data, and fly the drone into its path. School is not stated.

[Chinese PDF](https://raw.githubusercontent.com/xiongchengjun217115/robomaster_mid_exam/main/FYT27%E8%B5%9B%E5%AD%A3%E7%AE%97%E6%B3%95%E4%B8%AD%E6%9C%9F%E8%80%83%E6%A0%B8%E4%BB%BB%E5%8A%A1%E4%B9%A6.pdf) · [Repo](https://github.com/xiongchengjun217115/robomaster_mid_exam) · 4 pages · FYT (school not stated) · 2027

## Key points

- The exam is built on a 2027 rule change: the sheet says drones were redesigned and can now actively block enemy darts and projectiles. That makes it a ready-made training project for the new drone role.
- Trainees get finished dart and radar station simulators, which they may not modify. They add a position action to a partly provided interface package and write four more: drone simulator, dart solver, drone controller and a launch/config package.
- The dart simulator publishes the true dart state, but trainee nodes may not subscribe to it, because a real match never provides it. Only the radar station topic is allowed; it is noisy, irregularly timed and in a rotated frame.
- The drone simulator is a five-state machine: idle, taking off, flying, landing, low battery. Takeoff works only from idle; velocity and position commands work only while flying; landing works only while flying near the point above the takeoff spot.
- Failure cases are specified: speed commands are clamped to a maximum, stale speed commands expire into a hover, and exceeding the flight time limit makes the drone fall, then respawn at the takeoff point.
- The dart solver needs a C++ Kalman filter template class that depends only on Eigen3. It converts radar station data to the world frame with tf2, then publishes the estimated dart state at a fixed rate.
- The controller must run on its own and attempt as many interceptions as it can, but finishing each flight without a low-battery crash comes first.
- Delivery rules: one launch command starts everything, each node has its own YAML file, and the README needs a node graph, startup steps and notes on how each package and its key functions work.
- Grading covers code quality, completion and finish time, with most weight on code quality, independent thinking and understanding. Trainees submit online, then explain their code in person. Unfinished work can still be presented. The result affects entry to the next training stage.
- Browser chat AI is allowed for questions, but agent tools such as Codex or Claude Code may not generate the whole code. Large blocks that look AI-written get a low score.
- The extracted text is missing most numbers, including launch angle and speed, maximum drone speed, flight time limit and frame offsets. Check the PDF itself for these values.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task overview, package list, dart and radar station simulators |
| 2 | Custom interfaces and the drone state machine rules |
| 3 | Drone topic/service table, Kalman filter solver, controller, launch package |
| 4 | README requirements, grading, in-person review, AI tool policy |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
