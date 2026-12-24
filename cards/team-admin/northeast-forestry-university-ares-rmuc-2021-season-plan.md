# Northeast Forestry University Ares: RMUC 2021 season plan

<!-- source: https://bbs.robomaster.com/article/7672 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2021 season plan from Northeast Forestry University's Ares team, with robot plans, coin economy math, recruit training and design review rules. -->

Season plan by the Ares team of Northeast Forestry University (Harbin) for RMUC 2021, dated November 2020. It covers goals, plans for every robot, training, tools, budget and sponsorship. It records plans, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/25/125017gmoxllmmm173bbzq.attach/%E4%B8%9C%E5%8C%97%E6%9E%97%E4%B8%9A%E5%A4%A7%E5%AD%A6%20Ares%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/7672) · 52 pages · Ares, Northeast Forestry University · 2021

## Key points

- Coin budget per match: 900 coins of natural income, 225 from three small ores and 600 from two large ores, 1725 in total. Natural income should cover ammo for two or three infantry, perhaps with some left over, but not every robot at full fire. The engineer's ore count is therefore treated as critical to winning.
- Per coin spent, the team finds that 42 mm projectiles damage the outpost and base more than infantry or drone fire. Its two priorities are therefore hero lob shot accuracy and engineer speed in collecting and exchanging ore.
- Infantry: Snail 2305 friction wheel motors replace the M3510 to save gimbal weight. Targets are 20-25 Hz without jams and stable 10, 15 and 30 m/s. The chassis moves from one-piece or welded aluminum to riveted aluminum square tube and carbon fiber plate.
- Sentry: upper and lower 360-degree gimbals, with four Snail motors in total. The chassis works within a 30 W limit and a 200 J buffer. Planned behavior includes irregular movement, dodging when hit, turning the barrel toward the struck plate, target motion prediction and data sharing with other robots.
- Hero: the team admits its 2020 top-fed hero had poor accuracy and mobility, and the magazine limited gimbal elevation. The 2021 design feeds from below, puts the friction wheels level with the pitch motor, uses concave wheels and has no barrel. Jams in the long feed tube are expected.
- Engineer: carrying one ore at a time from the small resource island is easy but slow; storing three before the trip is harder but more efficient. The team also considers servo claws in place of pneumatic rescue hooks, and a rescue card that extends from the bottom.
- Drone: six rotors replace four because the motors strained at over 10 kg, which hurt flight time and stability. The specification is a 1104 mm wheelbase, DJI E2000 Pro propulsion, A3 flight controller with Guidance, six TB47D batteries, and a 15 kg weight limit.
- Radar station and dart: the radar plan uses YOLOv4 and a Jetson TX2, with a dataset adapted from one shared on the forum. The first dart is 3D-printed in PLA, with an OpenMV camera finding the green guide light and an electromagnet moving the tail fin.
- Embedded self-study order: remote control, open-loop M3508, PID then cascade PID, gimbal, full robot, vision integration, power limit, referee system. Vision recruits follow a six-week OpenCV course with four graded tasks, ending in rotated armor plate detection.
- Management: members log goal, steps and completion in a shared outline (Mubu) before each weekly meeting. Purchases need group leader approval and a DingTalk form with payment proof, then project manager review.
- Design reviews take 1-2 days. Reviewers need at least a year of competition experience and a major role in a whole-robot design. Applicants submit purpose, feasibility, reasoning and full schematics, code or assembly drawings, and the project manager files a report.
- The team had 25 members (6 mechanical, 12 embedded, 5 vision, 2 operations) and 41 recruits from an internal contest. The goal was a top-16 finish, with top 32 as the minimum. The publicity budget was 3700 yuan, and brand partner sponsorship started at 40,000 yuan.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Season goals and team-building plan |
| 6-7 | Rule changes and coin economy analysis |
| 7-9 | Infantry plan |
| 9-11 | Sentry plan |
| 11-13 | Hero plan |
| 13-16 | Engineer plan |
| 16-18 | Drone plan and specifications |
| 18-19 | Radar station plan |
| 20-21 | Dart plan |
| 22-24 | Team roles and structure |
| 26-29 | Parts inventory, tools, members and funding |
| 29-32 | Collaboration and progress tracking tools |
| 33-36 | Learning links by group |
| 36-40 | Training for mechanical, embedded and vision recruits |
| 41-47 | Purchasing, cost control, publicity and sponsorship |
| 48-50 | Safety, meeting and design review rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
