# Xi'an University of Technology NEXT E: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9573 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from a low-budget team, with design targets for every robot, a budget of about 111,000 RMB, staffing, and lessons from a weak 2023 season. -->

Full-team season plan published December 2023 by NEXT E, a low-budget team at Xi'an University of Technology, for RMUC 2024. It covers every robot type, staffing, budget and publicity. These are plans, not test results, and they follow the 2024 rules, so check the current rules before reusing a number.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/173157ogjvazjdy1zubjqz.attach/%E8%A5%BF%E5%AE%89%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6NEXT%20E%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9573) · 72 pages · NEXT E, Xi'an University of Technology · 2024

## Key points

- Budget is about 111,000 RMB in total: sentry 22,623, engineer 19,718, drone 16,058, hero 13,051, test field 12,800, travel 10,000, radar station 6,000, power rune 5,388, dart 4,260, publicity 2,000. Most of it comes from the university's engineering training center.
- Mistakes admitted from 2023: the schedule slipped badly, the complete-form review was failed, and infantry and hero robots broke down mid-match because of careless assembly and wiring. The drone and engineer used a lot of resources without reaching basic function.
- Fixes chosen: weekly meetings per robot, cross-checks between groups, internal quizzes on the rules and build specs, longer high-load testing on a practice field, and funding first the robots that are sure to work.
- Infantry plan: a chassis mixing swerve and omni wheels, 350 x 350 mm wheelbase, 40 x 20 x 1 mm aluminum tube frame, and MGN9 rail suspension with 110 mm shocks. A 61816 deep-groove bearing replaces the crossed roller bearing to cut weight and cost.
- Infantry targets: over 20 Hz fire rate, spread within a small armor plate at 7 m, and stable auto-aim at 5 m using OpenCV light-bar matching, digit recognition and a constant-acceleration Kalman filter.
- The hero focuses on lob shots, with pitch of 45 degrees or more and a first attempt at a pneumatic shooter. The yaw drive moves from gears to a timing belt to remove backlash, and an added encoder on the feeder wheel targets double feeding. Semi-automatic control waits until hit rate reaches 70%.
- Engineer: a four-axis arm with a suction cup replaces the gripper, because 2024 moved the gold ore into tunnels angled at 10 degrees. The custom controller is a scaled-down arm powered by an 18650 battery. The plan has an ESP8266 sending data by Bluetooth, but that chip only supports Wi-Fi.
- Sentry: under 22 kg, 600 x 600 mm chassis, two stacked gimbals with 500 rounds each, and a Livox Mid-360 LiDAR for mapping and navigation. The team wants aimed fire instead of spraying, since the 2024 rules start the sentry with 400 rounds and make it buy more.
- Balancing infantry: a wheel-legged design with a five-bar linkage, LK 9025 wheel motors and Unitree GO1 joint motors. The stated goal is a hit rate of at least 95% on small armor plates at 5 m.
- Drone: under 15 kg, Hobbywing X6 motors, N3 flight controller, 500 rounds fired at 1,000 per minute. Dart: a spring-driven launcher, with a momentum wheel and OpenMV camera planned for guided darts. Radar station: basic functions only, with one vision member, for lack of money, people and experience.
- The team has over 60 members but only a little over 10 core members, mostly second-years, because third-years move to another campus. The minimum goal is to qualify for RMUC, and the stretch goal is a regional top 32. The plan lists duties and headcount for each role.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Team assessment, goals and management rules |
| 8-9 | Problems from the 2023 season and fixes |
| 9-11 | Reading of the 2024 rule changes |
| 11-15 | Infantry |
| 15-19 | Balancing infantry |
| 19-25 | Hero |
| 26-31 | Engineer |
| 31-34 | Sentry |
| 34-37 | Drone |
| 37-40 | Dart and dart launcher |
| 40-41 | Radar station |
| 41-44 | Custom controller and operator UI |
| 44-50 | Technology status and development targets |
| 50-58 | Team structure, roles and headcount |
| 58-64 | Resources, inventory and budget |
| 64-71 | Publicity and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
