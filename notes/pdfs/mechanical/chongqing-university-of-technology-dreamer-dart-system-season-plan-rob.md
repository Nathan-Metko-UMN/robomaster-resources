# Chongqing University of Technology DREAMER: Dart System Season Plan, RoboMaster 2022

<!-- source: https://bbs.robomaster.com/article/8755 -->
<!-- section: mechanical/dart -->
<!-- about: 2022 dart season plan from Chongqing University of Technology: friction wheel launcher concept, fixes for jams and recoil, trajectory estimates, parts list and budget, without test results. -->

Season plan for the dart and dart launcher by team DREAMER, Chongqing University of Technology, dated December 2021 for the 2022 season. It is an early plan: the first prototype was unfinished and there are no flight test results. Dart rules may have changed since, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/20/221337e412r0zvk117vro3.attach/%E9%87%8D%E5%BA%86%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20%E5%A3%AB%E7%BB%A7%20DREAMER%20%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8755) · 39 pages · DREAMER, Chongqing University of Technology · 2022

## Key points

- The 2022 rules raised the dart limit from 150 g to 220 g and from 200x120x80 to 250x150x150 (mm implied). The team planned to use the margin for a stronger body that survives impacts and for more freedom in shaping the dart.
- Problems admitted from the 2021 launcher: too little launch power, so short range and poor accuracy; jams that could not be cleared in time during a match; and recoil so strong that only 1 of the 2 loaded darts could be fired.
- Jam fix: the gravity-drop loader is replaced by 4 darts in a line, pushed by a motor along a needle-roller slide into the friction wheels. The goal is to fire all 4 within 15 s.
- Recoil fix: a rectangular base with more ground contact area. The fixed base is held to the sliding platform by electromagnets, and a turntable bearing with an angle scale between the two bases sets yaw.
- Friction wheels were chosen over springs and rubber bands, whose force was judged uneven. Page 6 describes 3-4 wheel sets, but page 9 says testing starts with 2 at adjustable spacing. Wheels are 60 mm, driven by M3508 motors without gearboxes. A first gear-driven version could not reach the needed speed.
- Drag-free aiming estimate at 15 m/s: a 25 degree launch reaches the outpost about 1.09 m below the armor plate, while 45 degrees passes above it. The team concludes that 15 m/s is enough and that adjusting the launcher angle will give a hit.
- Recheck the math before reusing it. The sine and cosine labels are swapped in the 25 degree case, the 45 degree height difference (5.21 m) does not fit the listed rise and fall, and the wheel speed is printed as 477 while 15 m/s on a 60 mm wheel needs about 4,800 rpm.
- Dart body targets: center of mass about 2/5 of the length from the nose, ahead of the center of pressure and not too close to it. Mass was checked in SolidWorks and airflow in ANSYS; the plots are shown, but no drag or stability figures are given in the text.
- Electronics: RoboMaster Type A board, C610 ESC with M2006, C620 ESC with M3508, PM02 power module and a GP2Y0A21YKF infrared distance sensor. Motors run on CAN, and the launch door state is read from the referee system over UART.
- PID tuning uses either live serial waveforms or MATLAB: record motor input and output, fit a transfer function with System Identification, then run PID Tuner. They note that the C620 closes the speed loop itself under PWM, but under CAN the microcontroller must do it.
- Listed costs add up to about 7,100 RMB by our sum, including 3,100 for travel. Larger items are 980 for 16 custom printed dart parts, 600 for 6 friction wheels, 640 for a TB48S battery and 598 for 2 M3508 motors. Planned funding is 5,000 from the school and 3,000 from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Rule changes, 2021 failures and planned fixes |
| 5-7 | Launcher structure and friction wheel concept |
| 7-9 | Trajectory estimates and wheel choice |
| 9-12 | Dart body design, center of mass and airflow analysis |
| 13-15 | Hardware diagram, board list and distance sensor |
| 16-18 | Software structure, CAN and PID tuning with MATLAB |
| 18-22 | Generic PID theory, operating logic and motor control |
| 23 | Mechanical test plan |
| 23-32 | Generic software testing and CI text, safe to skip |
| 32-33 | Schedule from September to the regional |
| 33-35 | Roles and team building |
| 35-37 | Budget and funding |
| 37-38 | References, including other teams' open-source darts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
