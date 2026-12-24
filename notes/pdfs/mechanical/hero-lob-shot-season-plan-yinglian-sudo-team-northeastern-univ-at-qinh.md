# Hero Lob Shot Season Plan, Yinglian sudo team (Northeastern Univ. at Qinhuangdao), 2022

<!-- source: https://bbs.robomaster.com/article/8753 -->
<!-- section: mechanical/hero -->
<!-- about: 2022 season plan for a lob shot hero: jam fixes, slip ring, gravity-compensated gimbal, mecanum wheel redesign, and trajectory math with air drag. -->

Season plan dated December 2021 by the Yinglian sudo team for the 2022 hero lob shot single event. It covers hero mechanics, electronics, firmware, aiming math, testing and staffing. These are plans, not results, and later seasons may have changed the event rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/175755u6cur2culrrm6nel.attach/%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%88%86%E6%A0%A1%E8%8B%B1%E8%81%94sudo%E6%88%98%E9%98%9F%E8%8B%B1%E9%9B%84%E5%90%8A%E5%B0%84%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8753) · 23 pages · Yinglian sudo, Northeastern University at Qinhuangdao · 2022

## Key points

- Event rules as the team read them: 2 min 30 s, preloaded 42 mm projectiles, the hero must stay in its own sniper point, the radar station may help with aiming, and at least two hits are needed to qualify for an award.
- Jams: dimpled 42 mm projectiles catch at corners, and their inertia pushes them into friction wheels not yet up to speed. Planned fix: small guide bearings at corners, plus a stiff hard stop with a microswitch before the wheels that also confirms each shot.
- The previous hero had no yaw slip ring, so its gimbal was limited to ±90°. Cables tore easily when it went past the limit, and the robot could not spin to avoid hits. The 2022 design adds a slip ring.
- The old gimbal's center of mass sat ahead of the pitch axis, so it drooped without power and loaded the pitch motor heavily. One gimbal motor failed within a few days of competition.
- Gimbal fix: a gooseneck layout that keeps mass near the yaw axis, plus gravity compensation adapted from another team's open-source design, so the motor needs little torque to hold any angle.
- New mecanum wheel module, based on a Dongguan University of Technology open-source design: motor partly recessed into the wheel, 2 bearings instead of 3, and harder-wearing PU rollers. The team says a practiced person can swap a 3508 motor in about 10 minutes.
- Electronics: DJI Type A board (STM32F427IIH6), supercapacitor power module, balancing board, chassis power distribution board, and a custom slip ring adapter board. Listed risks: current sensing delay, balancing board heat, and thin slip ring board traces that carry little current.
- Firmware was bare metal with a timer interrupt as the main loop; a move to an RTOS was planned for this season. Motors use CAN1 and CAN2, the onboard computer uses UART, and communication cables run in flexible conduit inside planned channels.
- Aiming: iterate pitch until the height error at the target is near zero (about 10 iterations), with horizontal air drag added and its coefficient tuned by hand. A Kalman filter on position and velocity predicts moving targets. Armor plate detection uses YOLOv5 and YOLOX, deployed with TensorRT.
- Test plan: use retired robots split into chassis, gimbal and shooter. Run the loaded chassis on bumpy road and ramp jumps, shake the gimbal on a moving platform, and log jam rate and muzzle speed variation to choose friction wheel speed. No results are given.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Lob shot event rules and goals |
| 5-7 | Mechanical problems and planned fixes |
| 7-9 | Electronics, board list and risks |
| 9-10 | Controller choice, communication links, firmware |
| 10-11 | Vision approach for armor plates and power rune |
| 11-15 | Trajectory model with drag, Kalman filter, figures |
| 15 | Test plan |
| 16 | Schedule, October to winter break |
| 17-20 | Staffing, recruiting, training, team events |
| 21 | Budget (mostly blank) |
| 22 | Reference on gravity compensation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
