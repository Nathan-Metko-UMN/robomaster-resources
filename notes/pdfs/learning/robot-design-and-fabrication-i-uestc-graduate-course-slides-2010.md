# Robot Design and Fabrication (I): UESTC graduate course slides, 2010

<!-- source: https://bbs.robomaster.com/article/335 -->
<!-- section: learning/robotics-courses -->
<!-- about: 2010 UESTC course slides on competition robot design: locomotion, structure, motors, sensors, power, uC/OS-II, and point-to-point and PID path control. -->

Lecture slides dated May 2010 for a graduate elective at UESTC's mechanical and electronic engineering school. They cover competition robots, mainly line followers and Robocon machines. They predate RoboMaster, so the contest rules, chips and software are outdated; the control math still holds.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/17/164457d0wwgiml044wlm3l.attach/%E3%80%8A%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%88%B6%E4%BD%9C%E3%80%8B%28I%29.pdf) · [Forum post](https://bbs.robomaster.com/article/335) · 130 pages · University of Electronic Science and Technology of China (UESTC)

## Key points

- Go-to-goal control law: v = k_rho*rho, w = k_alpha*alpha + k_beta*beta. The slides give the stability conditions as k_rho >= 0, k_beta <= 0, k_alpha - k_rho >= 0, plus a stricter set that keeps the robot from reversing direction near the target.
- Line tracking: build the line AX+BY+C=0 from the current and target points, use the signed distance to it as the error, and feed that to an incremental PID that sets turning rate while forward speed stays constant.
- To reach a point from any pose, the robot first turns quickly while moving slowly, then drives fast with little turning. Feedback control handles the first part; strong PID plus weak feedback handles the second.
- Whole-field positioning integrates gyro angle and encoder distance into (X, Y, theta). Because impacts during the task can upset this estimate, color-mark sensors follow a line on straight sections to correct it.
- Obstacle avoidance pairs a curved mechanical rail with touch switches at its end and a potential-field algorithm that pushes the robot away more strongly as it gets closer.
- Example control stack: an LPC2290 ARM7 board running uC/OS-II sends commands over CAN to Maxon EPOS drivers, one per driven omni wheel. Position data arrives over UART.
- Power advice: use separate batteries for motors and control, since drive noise can reset the CPU. Choose cells that handle high surge current, add a low-voltage alarm, and watch battery weight.
- Structure advice for a line follower: a bent hard-aluminum base plate is strong, quick to make and cheap. Check that flexing cannot jam mechanisms, place the center of mass to avoid tipping in fast turns, and plan how all four wheels stay on the ground.
- The line-follower project runs 10 weeks with a milestone every two weeks: concept, structure and circuit design, assembly and debugging, field improvement, then track evaluation.
- Many slides are only a title and a picture, including the 2D and Pro/E drawings and the 2008 and 2009 Robocon relay and power circuits. Most of the locomotion section (pages 20-34) is already in English.

## Where to look

| Pages | Topic |
|---|---|
| 4-18 | What a robot is, robot types, course goals |
| 20-34 | Locomotion: wheels, tracks, legs (in English) |
| 37-47 | Competition robot design and contest examples |
| 48-54 | Project schedule, concept and structure design |
| 55-58 | 2D and Pro/E drawing examples |
| 60-65 | Choosing a controller chip, I/O and isolation |
| 66-74 | DC motors, PWM, H-bridge and relay circuits |
| 75-87 | Line sensors and line-following logic |
| 89-92 | Power module advice and Robocon examples |
| 94-109 | ARM7 and porting uC/OS-II |
| 110-114 | Positioning, line correction, obstacle avoidance |
| 115-118 | Control system, EPOS drivers, omni wheels |
| 119-123 | Go-to-goal feedback law and stability |
| 124-128 | PID line tracking and combined strategy |
| 129 | Full control system block diagram |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
