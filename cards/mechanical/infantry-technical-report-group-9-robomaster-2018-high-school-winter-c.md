# Infantry technical report, Group 9, RoboMaster 2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: Short high school winter camp report on an infantry robot, with practical fixes for suspension, magazine, firing rate and aim problems. -->

A 10-page report by student Group 9 on the infantry robot they built for the match event at the RoboMaster 2018 high school winter camp. It is old and short, and follows camp rules (no reloading during a match), so use it for lessons learned, not as a current design.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155800gfzuar3gmceeke4i.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-9%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 10 pages · Group 9, RoboMaster 2018 high school winter camp · 2018

## Key points

- The design started from a trial drive of the official robot: it struggled on the second half of steep slopes, and the video link and muzzle shook too much for accurate shooting. Climbing ability and stability became the main goals.
- The chassis has independent suspension on all four wheels, meant to keep the wheels gripping on slopes and to reduce body and gimbal shake.
- The first suspension was too stiff, so the mecanum wheels did not sit level at full load. Two suspension units also broke after a side hit on an obstacle. Moving the suspension to a new position largely fixed this.
- The gimbal is mounted between the two chassis plates to lower the center of gravity. Its bracket is only slightly taller than the referee system, which leaves more room for the magazine.
- Reloading was not allowed in matches, so the team built a magazine for up to 900 projectiles. They cut the match load to about 400 because of gimbal motor load and robot agility.
- The magazine was made of cut acrylic sheet joined with hot glue. It broke from impacts during a match, and the halftime repair was drilled holes, zip ties and more hot glue.
- The robot sometimes lost health for no clear reason in testing. The team traced it to firing too fast, which they describe as exceeding a power limit, and fixed it by adjusting the feeder wheel speed.
- Shots landed far from the laser aiming point. The team blamed the friction wheels and corrected it by adjusting the left and right wheel speeds.
- The software uses the organizer's library on CMSIS-OS, with separate gimbal and chassis tasks. Both use PID; gimbal tuning took much longer than chassis tuning, and no gain values are given.
- Looking back, the team would use a bottom-loading ammo feed and add vision assistance, both left out for lack of time. They would also have members try work outside their specialty.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Project plan and stages |
| 4 | Design goals: slopes, shake, magazine size |
| 5-7 | Chassis, gimbal and magazine design |
| 7-8 | Failures found and fixes |
| 8-9 | Software tasks, gimbal and chassis PID |
| 10 | What the team would change |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
