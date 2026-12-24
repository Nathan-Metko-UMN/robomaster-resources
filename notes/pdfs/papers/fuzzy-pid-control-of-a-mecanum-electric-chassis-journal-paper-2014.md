# Fuzzy PID control of a mecanum electric chassis (journal paper, 2014)

<!-- source: https://bbs.robomaster.com/article/234 -->
<!-- section: papers/control -->
<!-- about: Journal paper that adds a chassis-level fuzzy PID loop to a mecanum vehicle to stop drift, with test numbers against wheel-only PI control. -->

A 2014 Journal of Mechanical Engineering paper from the Chinese Academy of Agricultural Mechanization Sciences, shared in a RoboMaster post on chassis control in 2015. It covers an industrial four-wheel mecanum vehicle, not a RoboMaster robot, and does not discuss a power limit.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/10/100553ommj1knrut4h8ml8.attach/%E6%A8%A1%E7%B3%8APID%E6%8E%A7%E5%88%B6%E5%9C%A8%E4%B8%87%E5%90%91%E7%94%B5%E5%8A%A8%E5%BA%95%E7%9B%98%E4%B8%8A%E7%9A%84%E5%BA%94%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/234) · 7 pages

## Key points

- Problem: the first version ran a separate PI speed loop on each wheel. Each wheel tracked well alone, but random errors built up between wheels and the chassis drifted off course.
- Fix: close the loop on the whole chassis. A planner turns the joystick signal into target X speed, Y speed and yaw rate, a PID controller works on those, and a parameter distributor splits the output over the four motors.
- The inner loops stay: each motor controller still runs its own speed and current PI loops, so the fuzzy PID sits on top of them as an outer layer.
- The fuzzy block takes two inputs, the size of the error and the size of its rate of change, and outputs Kp, Ki and Kd online. It uses Mamdani inference and centroid defuzzification, then scaling factors.
- Hardware: AC induction motors, Curtis 1236 controllers in speed mode, a Cortex-M3 LPC1766 main controller, CAN through a CTM8251T module, and wheel encoders.
- Straight-line test at 0.5 m/s (0.35 m/s on each axis): speed rise time fell from 4.7 s to 2.8 s, mean speed error from 0.038 to 0.021 m/s, and mean yaw rate error from 0.56 to 0.29 deg/s.
- Circle test at 0.707 m/s and 25 deg/s: speed rise time fell from 5 s to 3.3 s, mean speed error from 0.027 to 0.018 m/s, and mean yaw rate error from 0.73 to 0.42 deg/s.
- Tests ran on dry, flat asphalt 12 m wide and 70 m long, with one strong disturbance deliberately added in each run. The authors report quick recovery but give no recovery time in the text.
- Limits: the text has no fuzzy rule table, membership functions or gain values, so it cannot be copied directly. The baseline had no chassis-level loop, so the gain from fuzzy tuning over a fixed-gain outer PID is not shown.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Chinese and English abstracts, introduction |
| 2-3 | Mecanum wheel kinematics and the simplified model |
| 3 | Hardware, drift problem, control structure and fuzzy PID design |
| 4 | Software flow, test setup, straight-line results |
| 4-5 | Circle test results and response curves |
| 5-6 | Conclusions and references (the rest of page 6 is an unrelated thesis summary) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
