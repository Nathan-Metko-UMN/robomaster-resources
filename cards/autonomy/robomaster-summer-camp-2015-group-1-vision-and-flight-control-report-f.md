# RoboMaster Summer Camp 2015, Group 1: Vision and Flight Control Report for a Ball-Carrying Drone

<!-- source: https://bbs.robomaster.com/article/2273 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Short outline of the thread structure, mission sequence and arm logic of an autonomous ball-carrying drone from the 2015 RoboMaster summer camp. -->

A 3-page outline by Group 1 of the 2015 RoboMaster university summer camp. It covers the software of an autonomous drone with an arm that grabs and drops balls. The task was a camp challenge, not a RoboMaster match, so it does not map to current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/07/173556qit15zdaxzddat5m.attach/%E5%A4%8F%E4%BB%A4%E8%90%A5%E7%AC%AC%E4%B8%80%E7%BB%84%E8%A7%86%E8%A7%89%E6%8A%A5%E5%91%8A%EF%BC%883%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/2273) · 3 pages · RoboMaster Summer Camp 2015, Group 1 · 2015

## Key points

- The program runs separate threads for control, camera reading, vision processing and the main mission sequence. The camera thread reads frames nonstop so vision functions always have data to use.
- Vision is split into independent functions: blue border, nine-square grid, basket and straight-line detection. Only the one needed for the current step is called, which the team says is efficient and limits interference between modules.
- The control thread runs PID at a fixed period on X, Y, Z and a fourth axis labeled C (probably heading), then sends commands to the flight controller board.
- IMU data is fused into a body coordinate frame and zeroed after power-on, so the drone has a reference relative to the field.
- Drop sequence: take off, lock height and heading, move right to find the edge, follow the line, stop near the grid, slide sideways to the red grid, lock on and drop the ball.
- Pickup sequence: slide to the line far from the edge, follow it, move right to find the edge again, find and lock on to the basket, correct heading and height, descend to 1 m, correct both again, then descend, grab and take off.
- The arm is a submodule of the flight controller, linked by a defined protocol. It does one practice grab at startup, then waits for commands. Its flowchart uses a touch switch at landing or a preset time as a trigger, and it reports back to the onboard computer when an action ends.
- For tuning, the team used a video link for remote debugging and a Qt desktop program for waveform plots and live parameter changes. The arm's parameters were tuned over a wireless link.
- The text gives no code, PID gains, detection algorithms, hardware models or test results. Use it as an architecture example only.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Arm control program flowchart |
| 2 | Flight control thread diagram, vision modules and PID axes |
| 3 | Written design notes: threads, mission sequence, debugging setup, arm protocol |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
