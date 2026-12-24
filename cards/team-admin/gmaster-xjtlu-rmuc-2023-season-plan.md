# GMaster (XJTLU) RMUC 2023 Season Plan

<!-- source: https://bbs.robomaster.com/article/9228 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full RMUC 2023 season plan from XJTLU's GMaster team, covering robot plans, ROS2 control, training, budget and team rules. -->

A 156-page season plan by team GMaster for RMUC 2023, dated December 2022. It covers rule analysis, plans for every robot, staffing, training, budget and team rules. It is a plan, not a results report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/20/161914x24r741rmdjpxlyo.attach/%E8%A5%BF%E4%BA%A4%E5%88%A9%E7%89%A9%E6%B5%A6%E5%A4%A7%E5%AD%A6RoboMaster%202023%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9228) · 156 pages · GMaster, Xi'an Jiaotong-Liverpool University (XJTLU) · 2023

## Key points

- Starting point: top 8 at the 2022 regional, about CNY 140,000 to spend, and around 40 members, mostly first and second years because many students leave for Liverpool after year two. The 2023 goal is top 8 at the national finals, with top 16 as the minimum.
- Software shift: move from C on the RoboMaster C board to C++ with ROS2 and ROS2_Control, running control and vision together on one Intel NUC. Reasons given are lower delay, the same code in simulation and on the robot, and saving a PC and a C board.
- Wiring plan: replace point-to-point wiring with a ring layout to avoid single-point failures, use shielded twisted pair for CAN, and build shared USB-CAN, USB-Serial, CAN-GPIO/PWM and CAN-IMU modules for all robots.
- Sentry: the 750-round load rules out a top-fed gimbal, so they enlarge a semi-bottom-fed design. The chassis uses omni wheels with adaptive suspension; 700 mm and 600 mm sizes are compared, with tipping on slopes the main worry.
- Infantry: a wheel-legged balancing robot is the main bet, with a plain two-wheel balancer as fallback. The mecanum version targets 500 or more rounds, with the magazine moved off the pitch axis to keep the gimbal responsive.
- Hero lessons from 2022: yaw gears wore badly in matches, so they consider tougher gears with a stronger motor, or a timing belt. To stop jams in the bottom feed, they will polish the feed path walls and add bearings. The weak adaptive suspension is removed to save weight.
- Engineer: two-stage lift from 600 to 1000 mm, suction cup instead of a claw to gain catch height, and a timing-belt side shift to reach neighboring ores. Pages 66-70 compare the pros and cons of each mechanism option.
- Vision status: a YOLOv7-tiny detector with a MobileOne backbone runs at 84 FPS (FP32) and 90 FPS (FP16) with OpenVINO on a NUC. They admit filters were tuned by feel, and that the constant-velocity Kalman model does poorly on spinning targets.
- Work estimates: each robot section lists people, weeks and cost per module. Examples: wheel-legged chassis control, 2 people for 16 weeks; supercapacitor, 2 people, 16 weeks and 5,000 (likely CNY); radar station vision, 2-3 people, 12 weeks and 8,000.
- Cost savings: Unitree GO motors in place of A1 joint motors cut that cost by 60% with slightly lower performance. Fiberglass replaces some carbon plate under 4 mm, where they say carbon often costs over three times as much. They also aim to raise at least CNY 50,000 from sponsors.
- Progress control: weekly public progress checks against the original timeline, plus a permanent anonymous survey. Delays are sorted into workload problems (add people) and difficulty problems (cut the goal, change the lead or cancel).
- Training: mostly self-study with several rounds of tests, since most recruits start from zero. Embedded recruits learn C in weeks 1-5, then motors, CAN, PID, the referee system and FreeRTOS in weeks 6-9. All recruits must also pass a test on the match rules and team rules.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Goals, resources and progress tracking method |
| 11-22 | Analysis of 2023 rule and build-spec changes |
| 23-38 | Infantry plan: mechanical, embedded, vision |
| 38-51 | Sentry plan |
| 51-65 | Hero plan and fixes from 2022 |
| 65-86 | Engineer plan, with mechanism comparison on 66-70 |
| 86-94 | Dart system and radar station plans |
| 94-102 | Drone plan and operator interface tools |
| 103-107 | Mechanical know-how: plates, couplings, coaxial mecanum balancer |
| 107-113 | Embedded and vision technical status and next steps |
| 114-120 | Team structure and recruiting |
| 120-128 | Week-by-week training plans for each group |
| 129-137 | Inventory, collaboration tools, budget and cost control |
| 138-143 | Publicity calendar and sponsorship timeline |
| 144-155 | Team rules: reviews, testing, penalties, meetings, operators |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
