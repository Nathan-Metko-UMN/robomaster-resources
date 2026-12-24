# ICRA 2018 RoboMaster AI Challenge rules v1.0, Chinese translation by Xi'an Jiaotong University

<!-- source: https://bbs.robomaster.com/article/3877 -->
<!-- section: rules/rmua -->
<!-- about: Unofficial Chinese translation of the 2018 ICRA RoboMaster AI Challenge rules, with robot limits, field layout, HP penalties and the scoring formula. -->

Unofficial Chinese translation (December 2017) of the English v1.0 rules for the ICRA 2018 RoboMaster AI Challenge, made by Xi'an Jiaotong University's RoboMaster team. It covers the 2018 event only, so use it as history, not as current rules. English readers should look for the original.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201712/14/201633joycjupyguj1uu1d.attach/ICRA2018%E8%A7%84%E5%88%99%E7%BF%BB%E8%AF%91%EF%BC%88%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6%E7%89%88%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/3877) · 17 pages · Xi'an Jiaotong University RoboMaster team (Duxing) · 2018

## Key points

- Format: a team brings one or two fully autonomous robots against two official AI robots on a 5 x 8 m field. Each team plays four rounds and only its best score counts.
- A round has 120 s of setup, 20 s of referee system check and 180 s of play. Manual control is allowed only in setup; after a remote start command, the team may only watch its own video feed or ask for an emergency stop, which scores zero.
- Robot limits: 20 kg including battery but without the referee system, 600 x 600 x 500 mm at the start, 700 x 700 x 600 mm extended. Power must come from DJI lithium batteries, at most 200 Wh and 30 V per robot.
- Each robot starts with 2000 HP and loses 50 HP per 17 mm hit. Robots are preloaded with 200 projectiles each. Staying 5 s in the bonus zone raises the whole team's damage by 50%.
- Muzzle speed limit is 20 m/s. A shot above 20 but below 22 m/s costs 10% of maximum HP, 22 to below 24 m/s costs 20%, and 24 m/s or more costs 40%. Firing faster than 10 shots per second costs 10% each time it is detected.
- Score = a*X + b*Y - c*Z: X is HP taken from the AI robots, Y is seconds left when both are destroyed (otherwise 0), Z is HP the team lost. For N robots, a = 6/(4+N), b = 75/(4+N), c = 2/(1+N).
- Check the first worked example: two robots win in 50 s and lose 2150 HP. The document prints 2941.6, but its own formula gives about 4191.7. The other two examples are correct: 3500 for one robot winning in 150 s, and 1400 for two robots that run out of time.
- One laser sight per robot is allowed, under 35 mW and under 5 degrees of spread. Sensors must not cover armor plates, and LEDs must not shine on them. Teams may run their own Wi-Fi, with access points only on robots or in the assigned area; the organizer does not guarantee it will be stable.
- Fouls end the round at once with a score of zero. They include a robot out of control, entering the field without approval, a robot moving before its team has left, and switching to manual control after the round starts.
- Teams have 1 to 10 students. Top technical proposals won a standard robot kit listed at 8500 USD, the next grade won a referee system, and the best technical reports won 1000 USD for travel.
- The translators say the text has flaws and that the official original decides.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Format, schedule, team makeup and sponsorship |
| 6-7 | Power, Wi-Fi, laser, sensor, size and weight limits |
| 7-9 | Referee system modules and HP penalties |
| 10-13 | Field layout, start zones, bonus zone, obstacles, fence |
| 13 | 17 mm projectile specification |
| 14 | Inspection and round procedure |
| 15-16 | Scoring formula and three worked examples |
| 16 | Fouls and penalties |
| 17 | Translators' note |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
