# Qingdao University Future Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9568 -->
<!-- section: team-admin/season-plans -->
<!-- about: Qingdao University's 2024 RMUC season plan, with robot design choices, schedules, UI guidelines, a 205,299 RMB budget and links to other teams' designs. -->

78-page season plan by Qingdao University's Future team, dated December 2023, for RMUC 2024. It covers goals, all robot types, schedules, team roles, budget, publicity and sponsorship. It relies on 2024 rules, which later seasons changed, and it records plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/08/182148jbcnnavf87etv7fa.attach/%E9%9D%92%E5%B2%9B%E5%A4%A7%E5%AD%A6%E6%9C%AA%E6%9D%A5%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9568) · 78 pages · Future Team, Qingdao University (QDU) · 2024

## Key points

- The team has 71 people: 42 full members and 29 trainees. Fewer than 10 full members have match experience, so the captain and managers also lead the working groups. The goal is to enter the main RMUC event, reach the top 8 and qualify for the national finals.
- Admitted 2023 mistakes: goals were too hard and used up early time. The engineer arm's joint angles could not be computed, and it never took ore in a match. The sentry gimbal was badly balanced and could not aim. Chassis power control faults only showed up in matches.
- The team dropped its balancing infantry in 2023 because of motor and mechanical flaws and built a swerve infantry instead. The 2024 plan is one swerve and two mecanum infantry, with the magazine at the waist on the swerve robot and near the center on the mecanum ones to unload the pitch axis.
- Engineer plan: a six-axis arm with suction cups, because the middle gold ore sits about 300 mm inside the resource island and a gantry design struggles to reach it. It should store up to three ores and use a custom controller. The first pitch joint is named as the hardest motor choice.
- Sentry plan: a round chassis so it does not catch on walls, omni wheels, and one gimbal with two barrels. Software combines FAST-LIO, ORB-SLAM and an extended Kalman filter, with A* global planning, Navigation2 and a behavior tree.
- The sentry's 2D map reads ramps as obstacles. The planned workaround is to turn navigation off at a marked ramp point, drive a preset climb, confirm the height with the IMU, then switch maps and relocalize.
- Drone plan: a quadrotor, chosen over six rotors for cost, simplicity and flight time. It would use Hobbywing X6-Plus motors with 24-inch propellers, six TB47S batteries in series pairs, and an N3 flight controller, within a 15 kg limit and carrying 500 projectiles.
- Dart plan: a friction-wheel launcher with PID speed control and a pitch range of 25 to 45 degrees. Unguided darts come first. A guided dart with its own R818 computing board, IMU and camera is held as longer-term development.
- The custom UI section is reusable: split graphics into static, slow and fast refresh to save bandwidth, prefer shapes to raw numbers, use ring gauges, and keep the view clear. Green is the main color, cyan marks extra information and yellow marks warnings.
- The old supercapacitor control recharged the capacitors before feeding the chassis, so an empty bank left the robot almost unable to move. The new board will give basic driving priority and use a bidirectional buck-boost converter.
- The budget is 205,299 RMB. Travel and event costs are the largest item at 76,050. Robots: infantry 32,040, engineer 22,245, sentry 15,695, hero 15,660, radar station 10,109, dart 9,420, drone 6,780. The sponsorship target is over 80,000 RMB.
- Pages 60-65 list open-source designs from other Chinese teams by robot type, with Baidu Pan links and codes, plus GitHub links for radar, sentry navigation and ore exchange. We have not checked whether the links still work.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Goals, team size and 2023 problems |
| 8-12 | Task tracking, file server and meeting rules |
| 13-15 | Lessons from 2023 and 2024 rule analysis |
| 15-18 | Infantry plan, schedule and technical risks |
| 19-22 | Hero plan |
| 23-26 | Engineer plan and arm |
| 27-31 | Sentry plan, navigation and relocalization |
| 32-34 | Drone plan and part choices |
| 35-38 | Dart and dart launcher plan |
| 38-40 | Radar station plan |
| 41-44 | Custom UI design guidelines |
| 45-50 | Existing technology and planned development |
| 51-56 | Team roles and member requirements |
| 57-60 | Equipment inventory and budget |
| 60-65 | Links to other teams' open-source designs |
| 66-77 | Publicity plan and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
