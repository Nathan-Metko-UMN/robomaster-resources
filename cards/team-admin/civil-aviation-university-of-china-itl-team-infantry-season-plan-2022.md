# Civil Aviation University of China (ITL team) infantry season plan, 2022

<!-- source: https://bbs.robomaster.com/article/8787 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-year team's 2022 plan for one mecanum infantry: control board split, slip ring wiring, PID code, power rune steps, schedule and budget. -->

A 28-page 2022 season plan from the ITL team at Civil Aviation University of China, a first-year team building one mecanum infantry for the 3v3, 1v1, racing and smart-shooting events. It relies on 2022 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202201/10/120024xcas1low4871lluc.attach/中国民航大学%2B%20因特雷%2B步兵竞速与智能射击%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8787) · 28 pages · ITL, Civil Aviation University of China · 2022

## Key points

- The team skipped swerve because the 2022 rules restricted it. It chose a mecanum chassis and made weight reduction and better use of the power limit its main goals.
- Independent suspension did not absorb enough for the new field, so they planned an adaptive linkage suspension based on Shanghai Jiao Tong University's open-source design, after also studying a second school's version.
- Control is split over three boards: chassis, gimbal plus shooter, and one that decodes the remote and referee data. Commands go out at 60 Hz and control loops run at 50 Hz.
- They measured about 1 ms delay for 100 bytes over serial at 115200 bps, and judged that enough for their 10 to 20 byte messages at 60 Hz. Check this figure: 100 bytes at that rate should take nearer 9 ms.
- Slip ring: first choice was a 15-wire unit (9 signal, 6 power), with 10 A for the shooter supply and 2 A for signals. They later looked at a custom 12-wire design with 3 power circuits, one CAN and a 4-pin aviation plug for the referee system.
- The gimbal uses cascaded position and speed PID, with short C code for the PID and encoder wrap-around. Some lines use index 0 where the motor group index seems intended, so do not copy the code unchecked.
- Attitude sensing uses the C board's BMI088 or a homemade IMU. The text explains sensor fusion and calibration: fit an ellipsoid to accelerometer and magnetometer data, and remove gyro zero offset.
- Vision uses a MindVision SUA133 camera and a Jetson NX mounted in the chassis to keep the gimbal light. The plan was classic OpenCV first, then OpenCV combined with a YOLO-type network.
- Power rune steps: threshold, pick the target blade by its contour hierarchy, fit the circle center by least squares, fit a sine curve to filtered speed for the large rune, then solve range and angle with PnP and a drop model.
- Budget lines in the plan (currency not stated, presumably RMB): 7,000 mechanical, 18,000 electronics and hardware, 2,000 tools, 10,000 travel, 2,000 other. Spending to date was 50,306, and the first robot's machined parts cost 4,900.
- The team began organizing in November 2020 and had its first robot mechanically complete in August 2021. It reports near-breakups, money shortages and weak school support; it had 8 undergraduates and 6 graduate students.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and overall technical choices |
| 4 | Mechanical design section |
| 5-8 | Hardware: board split, chassis math, slip ring choice |
| 9-12 | Software: cascaded PID and encoder code |
| 12-14 | IMU fusion and calibration |
| 15-16 | Camera, lens and Jetson selection |
| 17 | Auto-aim flow |
| 18-19 | Power rune detection and prediction |
| 20 | Test checklist |
| 20-21 | Schedule, August 2021 to January 2022 |
| 21-23 | Roles and headcount |
| 23-24 | Team history and culture |
| 25-26 | Budget and funding sources |
| 26-27 | Open-source references and what they took from each |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
