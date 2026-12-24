# Zhejiang University HELLO WORLD: 2018 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/4033 -->
<!-- section: team-admin/season-plans -->
<!-- about: Zhejiang University's 2018 RMUC season plan, with robot targets, vision and control plans, member reviews, handover rules and budget totals. -->

17-page season plan by Zhejiang University's HELLO WORLD team for RMUC 2018, dated January 2018. It covers robot goals, group work, member review and resources. It is old: it relies on an early 2018 rule draft, and later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201801/22/090031oqqq9qpg6pxbpqgb.attach/%E6%B5%99%E6%B1%9F%E5%A4%A7%E5%AD%A6_HELLO%20WORLD%E6%88%98%E9%98%9F_RMDK-2018-IWXTK_%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/4033) · 17 pages · HELLO WORLD, Zhejiang University · 2018

## Key points

- Build order: the first infantry, hero and engineer come first, then get revised after testing. The first infantry costs about 10,000 yuan; three full infantry were due by the start of the next term.
- Infantry targets: at least 90% hit accuracy on the large power rune, up to 20 projectiles per second, and a stable gimbal. Basic functions come before vision and towing.
- Hero: must collect enough ammo within three minutes to become the main source of fire. The team chose not to climb the resource island by its pillars. Climbing stability was untested and the ammo pickup design was still open.
- Sentry: the rail drive and shooter were mostly designed, but the team admits some parts broke the build rules and that weight and size needed changes. Armor detection worked only in simulation so far.
- Engineer: tows other robots with electromagnets and collects ammo without climbing the island. The healing card mechanism was on hold until new rules explained it.
- Drone: a DJI Matrice 100 modified with the E1200 power system and 25 mm carbon tubes. It carries only its starting ammo because reloading is hard. Gimbal mounting, center of mass and stability were unresolved.
- Drone vision plan: Guidance sensors for positioning, an RGB camera for targets, and an Intel mini PC with Ubuntu 16.04 and ROS Kinetic. For the yellow guide line, HSV held up better than RGB in poor light.
- Embedded control uses STM32 boards. The team expected gimbal motor position control and chassis power control to be the hardest work before the new year. This group lagged because it had many new junior members.
- Member review: groups submit a progress report with project files every two weeks, and leaders grade members A, B or C. Repeated missed tasks without a good reason lead to a talk, then possible removal.
- Handover: each group writes a summary every 15 days with key code notes, problems and fixes. Unsolved problems are marked for the next team. The next captain is picked soon after the season ends.
- Budget: about 200,000 yuan from the school and college, plus about 80,000 yuan expected from sponsors. The detailed budget and business plan are in attachments, not in this PDF.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Team background and schedule |
| 4-7 | Goals and status for each robot and the supply station |
| 7-10 | Vision group: targets, guide line detection, drone |
| 11 | Embedded control and mechanical group plans |
| 12-13 | Team structure and roles |
| 13-14 | Knowledge handover and file sharing |
| 14-16 | Training hours, reviews and removal of members |
| 16-17 | Workspace, equipment, people and budget totals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
