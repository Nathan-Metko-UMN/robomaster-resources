# Northeastern University at Qinhuangdao: engineer ore-mining season plan, RMUT 2022

<!-- source: https://bbs.robomaster.com/article/8753 -->
<!-- section: team-admin/season-plans -->
<!-- about: Short 2022 plan for an ore-mining engineer robot: all-electric first version, motor and CAN layout, schedule, and team rules. -->

Short season plan dated December 2021 from the Yinglian sudo team for the 2022 single-event engineer ore-mining contest. It was written before the first robot was fully assembled, so it is mostly plans, with no measured test data and no photos or drawings described in the text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/175754m3ekrgg5y5kkj229.attach/%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%88%86%E6%A0%A1%E8%8B%B1%E8%81%94sudo%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8753) · 16 pages · Yinglian sudo, Northeastern University at Qinhuangdao · 2022

## Key points

- Rule change behind the design: in 2022 the five ores on the large resource island no longer sat at fixed angles and depths. The robot must reach varied positions, pick ore off the ground, turn it, and present its code for scanning.
- The first version is electric wherever possible because the team expects better control. Parts would switch to pneumatics only if testing shows a need; the servo-linkage gripper is the named candidate for an air-powered replacement.
- Lift: four electric linear actuators with hinges, so the gripper can work at several angles. The team says actuator speed was sufficient in testing but gives no figures. An L298N board drives them.
- Ore turning is split in two: two 2006 motors with timing belt pulleys rotate the ore horizontally inside the robot, and gripper tilt handles vertical turning. The text assigns the tilt to servos, but the software table lists two 3508 motors.
- Other motors: four 3508 for the chassis, one 3508 to extend the gripper, two 3508 for the rescue claw and obstacle block pickup, and one 2006 for the revive card. Main controller is a RoboMaster Type A board.
- Control: position plus speed double-loop PID on the mechanisms, speed-only PID on the chassis. Motors are split over two CAN buses at 1 Mbps, with CAN1 on FIFO0 and CAN2 on FIFO1.
- Actuator extension is measured by counting encoder pulses with a timer in encoder mode (4x counting). Remote control data arrives through UART idle interrupt with double-buffered DMA.
- Schedule: first version assembled and able to do all mining functions before winter break; practice, tuning and second-version design over the break; second version built and tuned after term starts.
- The budget is thin: 3,000 for the first version without motors and electronics, and 15,000 for mechanical parts (currency not stated, presumably RMB). Travel, tools and funding amounts are blank.
- The team credits 2021 open-source engineer robots from Shanghai University of Engineering Science (lift and chassis) and Harbin Engineering University (lift) as its references.

## Where to look

| Pages | Topic |
|---|---|
| 4 | 2022 ore rule changes and what they demand |
| 5 | Mechanical concept and hardware diagram |
| 6 | Board list and failure risks |
| 6-7 | Motor, CAN and control table by function |
| 8 | Test approach |
| 9 | Schedule |
| 10 | Team roles |
| 10-13 | Recruiting, training and team building rules |
| 14 | Budget |
| 15 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
