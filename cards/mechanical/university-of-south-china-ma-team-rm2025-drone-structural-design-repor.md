# University of South China MA Team: RM2025 Drone Structural Design Report

<!-- source: https://bbs.robomaster.com/article/803903 -->
<!-- section: mechanical/drone -->
<!-- about: Short report on a 12.9 kg RM2025 drone with six TB48S batteries, X6 Plus power units and a two-axis gimbal, with the reasons for each choice. -->

Short 3-page report from the MA team at the University of South China on the frame and gimbal choices for its RM2025 drone, which the team calls its first real one. It relies on 2025 rules (1500-round allowance, 13 kg limit), so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/da11bf2397ea49f68138448f71e47d611756486147210/RM2025-%E5%8D%97%E5%8D%8E%E5%A4%A7%E5%AD%A6%20-MA%E6%88%98%E9%98%9F-%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803903) · 3 pages · MA Team, University of South China · 2025

## Key points

- Final drone: 12.9 kg against a 13 kg limit, 1504 x 1504 x 785 mm, in an X4 layout with four Hobbywing X6 Plus power units. Flight control is a DJI A3 with Guidance sensors.
- Rule driver: the 2025 rules dropped mid-match reloading and allowed 1500 projectiles, so the team put endurance and thrust-to-weight ratio first. It still wanted full-match hover after a cooldown was added for the national finals.
- Batteries: six TB48S packs. The team's packs were worn to about 3 bars of battery life, and it judged that four could be over-discharged and make flight unreliable.
- The power units were first picked on a tight budget for a four-battery drone. They later proved unable to give long endurance at low weight, so the team stripped the motor housings; the method is in a separate linked post.
- Propeller guards: a quick-release split guard would have made repairs easier, but the team chose a lighter one-piece guard to save weight.
- Gimbal: two axes instead of three. Other teams' experience suggested a third axis helps manual aiming more than auto-aim, and two axes weigh less. The onboard computer and gimbal board sit at the tail for balance.
- Gimbal hardware: GM6020 on yaw (-90 to +35 deg), DM4310 on pitch (-35 to +35 deg), two M3508 motors for the shooter and an M2006 on the feeder wheel.
- Ammo feed: the team kept a tangential-feed feeder wheel because it considered feeding from below through the center immature and was concerned about weight.
- The review is thin: it says spinning in flight and altitude loss were solved or worked around before matches, but gives no causes, fixes or test data.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Rule background, requirements, frame, battery, guard and feed choices |
| 1-2 | Two-axis versus three-axis gimbal reasoning |
| 2 | Parameter table, power unit choice, problems and outlook |
| 2-3 | Links to other teams' open-source drones and the X6 Plus motor mount removal post |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
