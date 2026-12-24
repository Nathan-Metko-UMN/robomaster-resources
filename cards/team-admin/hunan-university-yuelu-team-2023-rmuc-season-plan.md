# Hunan University Yuelu Team: 2023 RMUC Season Plan

<!-- source: https://bbs.robomaster.com/article/9425 -->
<!-- section: team-admin/season-plans -->
<!-- about: Hunan University Yuelu team's 2023 season plan, with robot design choices, supercapacitor lessons, training, publicity and sponsorship tiers. -->

The 58-page 2023 season plan of Hunan University's Yuelu team, covering every robot, shared technical work, training, publicity and sponsorship. It is a plan with few test results, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/09/120246bf7qx7ox9d729dva.attach/%E6%B9%96%E5%8D%97%E5%A4%A7%E5%AD%A6-%E8%B7%83%E9%B9%BF-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9425) · 58 pages · Yuelu, Hunan University · 2023

## Key points

- Goal: reach the regional top eight and qualify for nationals; the fallback is simply getting out of the group stage, which the team had never done in four seasons. It blames earlier over-ambitious goals and a core of only 4 to 5 people.
- Management was flattened: project managers inside each technical group were removed and group leads assign work directly. The team concluded that its delays came from low motivation, not from missing tools or poor coordination.
- Engineer: mecanum replaces last season's swerve chassis, because locking the swerve wheels turned the body slightly during small sideways moves. It uses electric rack-and-pinion extension and a suction cup, and aims for ore exchange up to level 3.
- Engineer lift: a two-stage rope-driven design. The sideways-moving platform rises from 300 to 600 mm, locks to stage one, then stage two lifts both. Sideways travel works only from 600 to 1000 mm, which covers the exchange station's 700 mm minimum.
- Sentry: two gimbals with shooters, fed from below because a large magazine on the gimbal would overload its motors. Two boards share state over CAN so one gimbal holds fire when the other blocks its line. Navigation fuses a prebuilt map with LiDAR and camera data.
- Balancing infantry: a five-bar wheel-legged design inspired by Harbin Engineering University. Virtual model control simplifies the leg dynamics, LQR handles balance, and PID handles turning and leg adaptation. It also plans a low-health strategy to avoid tipping over on death.
- Supercapacitors: the pack changes from ten 50 F cells to nine 60 F cells (2.7 V each), rated 24.3 V and charged to about 23.6 V. The old pack never reached its rated voltage because there was no boost charging.
- The first in-house supercapacitor controller went through five versions from about August to December 2022. One small fault often scrapped the whole board, so the next version splits control and power onto stacked boards.
- Operator link: remote control dropouts were traced to receiver placement, with carbon fiber plate affecting the 2.4 GHz signal. The plan is to send control data over the video link, and to speed up the slow custom UI with DMA and better data structures.
- Auto-aim: a network finds the four armor plate corners directly, replacing a network plus classical processing that was sensitive to light and tuning. PnP and a Kalman filter follow. Against spinning robots, the gimbal holds on the center and times its shots.
- Recruiting drew 314 people to the chat group and 104 applications. First-year students were the largest group, and few people applied for mechanical. The embedded group's points system for earning membership was well received, and the team may extend it to the vision and mechanical groups.
- Sponsorship was a first attempt, aiming for over 100,000 yuan. Tiers are title sponsor (50,000 yuan and up), general sponsor (20,000 to 30,000) and partner (10,000 to 20,000), each with its own listed benefits, such as logo placement and campus publicity.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Season goals and management changes |
| 5-7 | Team culture problems and fixes |
| 8-12 | Rule analysis and infantry |
| 12-14 | Balancing infantry |
| 14-17 | Sentry |
| 18-21 | Hero |
| 21-26 | Engineer: ore handling, lift and chassis choices |
| 27-29 | Dart decision and radar station |
| 29-32 | Drone |
| 32-34 | Operator controls, video link and custom UI |
| 35-37 | Hardware, embedded and vision groundwork |
| 37-42 | Team structure, recruiting and training |
| 43-45 | Resources, collaboration tools and cost control |
| 46-52 | Publicity plan |
| 52-56 | Sponsorship plan and tiers |
| 57-58 | Attendance, task and lab rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
