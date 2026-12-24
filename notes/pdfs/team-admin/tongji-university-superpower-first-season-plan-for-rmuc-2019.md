# Tongji University SuperPower: first season plan for RMUC 2019

<!-- source: https://bbs.robomaster.com/article/5137 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tongji SuperPower's RMUC 2019 season plan with measurable targets per robot, a budget, weekly training plans, review steps and sponsorship results. -->

Season plan by Tongji University's SuperPower team for RMUC 2019, dated November 2018. It covers goals per robot, staffing, budget, training, reviews and sponsorship. It is old: motors, field and rules have changed since, so the management parts have aged best.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/30/185413sl4jjwl1m496mjl6.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6SuperPower%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/5137) · 48 pages · SuperPower, Tongji University · 2019

## Key points

- Budget: about 218,000 yuan. Official DJI parts take 88,641, consumables and robot parts 54,300, tools 17,589, and travel to the regional and finals 57,755. Funding listed: about 190,000 from the school, 10,000 through advisors, and 50,000 plus free parts from sponsor ADI (contract not yet signed).
- Infantry shooter: open-loop friction wheels lost speed during bursts and made the trajectory unstable. The plan is closed-loop speed control with added speed sensing, aiming for 25 ± 0.5 m/s with no speed loss at 10 rounds/s, and no misses on a large armor plate from a fixed point at 6 m.
- Infantry gimbal targets: largest-angle response within 100 ms and overshoot within 5%. Sudden chassis stops while twisting shook the gimbal, so they plan smooth reversals. They also want to cancel sideways drift by double-integrating acceleration from the gimbal's gyro unit.
- Hero: move to M3510 motors with speed feedback, aiming for 16 ± 0.5 m/s at 1 round/s. Other plans are a recoil damper, 30 degrees of upward pitch for lob shots, and supercapacitors to hold 2 m/s or more under a tighter chassis power limit.
- Engineer: the pole-hugging climb onto the resource island was unstable and hard to operate, and the tow hook often came loose. Targets are a 30 s climb, a 20 s ammo box pickup five times in a row, a 10 s tow connection and a 10 s ammo transfer to the hero.
- Drone and sentry: both get a bottom ammo feed to shorten the path and reduce jams, with a target of 20 rounds/s. The drone gimbal drops from three axes to two, under 3 kg with 500 rounds. The sentry chassis goes from four driven wheels to two, under 3 kg and mounted on the rail in 10 s.
- Schedule: training October to mid-November, development and design to the end of December, machining and assembly before Spring Festival, then tuning from early March. Mechanical designs freeze in early March, and full-robot tests run through March and April.
- People: the match roster has 35 student places, 28 of them technical. The 54 technical members (27 mechanical, 20 embedded control, 7 vision) compete for these, and weak performers can be swapped out. Another 86 first-years on a separate campus train as a reserve. Lab members must come in at least 3 evenings a week.
- Training is laid out week by week: 12 weeks of SolidWorks for first-years, 5 weeks for older mechanical recruits, 4 to 5 weeks of STM32, CAN, PID and IMU work for embedded control, and 6 weeks of OpenCV for vision, with an armor plate detection demo as homework.
- Reviews: mechanical models pass three checks before purchasing, for function, then layout, then machining difficulty and cost. Embedded control and vision narrow ideas to one or two through simulation, then test on hardware. An advisor approves the purchase list every Tuesday.
- Sponsorship: emails to more than 30 companies brought 3 replies, and the team held talks with 7 companies in November. ADI agreed to sponsor. The plan lists 12 sponsor benefits, such as naming rights, logos on robots and uniforms, and up to 5 days' use of a robot with DJI's consent.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Views on the competition and what members gain |
| 7-10 | Infantry: improvements, targets, staffing and cost |
| 10-12 | Hero: improvements, targets, staffing and cost |
| 13-15 | Engineer: island climb, ammo pickup, towing |
| 15-17 | Drone: gimbal, ammo feed, frame, positioning |
| 17-19 | Sentry: chassis, ammo feed, whole-robot tracking |
| 19-21 | Schedule, headcount and budget table |
| 22-24 | Team structure, roles and staffing |
| 25-28 | Document platform and 12-volume handover set |
| 29-34 | Skill levels and week-by-week training plans |
| 35-40 | Robot life cycle, reviews, progress tracking, tests |
| 41-44 | Funding, tools, people and official parts inventory |
| 45-47 | Publicity plan, sponsor benefits and timeline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
