# Engineer robot design and R&D management: SJTU Jiaolong 2019 engineer (RM2020 livestream 18)

<!-- source: https://bbs.robomaster.com/wiki/697214/7232 -->
<!-- section: mechanical/engineer -->
<!-- about: Livestream slides on the Jiaolong 2019 engineer robot: ammo box pickup, island climbing, pneumatics, suspension, and how the project was planned and tested. -->

Slides from an official RoboMaster livestream (April 2020) in which a member of the Jiaolong team explains its 2019 engineer robot. That robot collected ammo boxes, climbed the resource island and towed robots. Later seasons replaced these tasks, so use it for mechanisms and project method, not rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202004/14/142343u0sg9puu9190apea.attach/RM2020%20%E7%9B%B4%E6%92%AD%E5%B0%8F%E8%AE%B2%E5%A0%82%20%E7%AC%AC18%E6%9C%9F%20%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E7%9A%84%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E4%B8%8E%E7%A0%94%E5%8F%91%E7%AE%A1%E7%90%86.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7232) · 46 pages · Jiaolong, Shanghai Jiao Tong University · 2019

## Key points

- Reported results: first ammo box taken 8 s into the match, five boxes by 15 s, a record of 14 boxes in one round and a best average of 9 per round. Climbing onto or off the island took 5 s each way, and it could rescue three robots in a minute.
- Ammo pickup was its own project from 2 December to 20 January, with one lead, four mechanical and two embedded control members, building on an earlier gripper and lift. Design choices covered rails or sliding sleeves, air or electric drive, and E18-D80NK photoelectric or distance sensors.
- Pickup targets were measurable: five boxes below the island in 20 s, three on the island in 15 s, 40 boxes in a row without a failure, 0% missed below the island and under 10% on it. It also had to try working about 10 degrees off square, without being against the wall.
- Priorities changed by event. At regionals pickup came far ahead of rescue and climbing, which ranked about equal; at nationals climbing moved above rescue. Not tipping over and not losing wiring were treated as permanent hidden requirements.
- Island climbing time fell from 8 s at the regional to 5 s at nationals. The slides credit the support wheel design with a 3 s saving and ask for simple, reliable sensor placement and a structure that resists impact from every side.
- The climbing mechanism is chain driven and designed around flat plate parts. The preferred pivot is a shoulder bolt, plate, bearing, and a sleeve or very thin washer; chain stabilizers and washers keep the chain from coming off.
- Suspension was a trade-off. The self-adapting rigid chassis used at the regional damaged mechanisms, while the conventional spring chassis used at nationals disturbed pickup and climbing and damaged dampers. Combining both is listed as a third option.
- Pneumatics: add a constant-pressure valve at the air bottle, use 4-6 tubing, M5 or G1/4 fittings, and cylinders of 10, 16 or 20 bore. The slides note that no off-the-shelf part exists for the secondary air chamber.
- Frame advice: use large, thin-walled aluminum tube with no unnecessary members, keep the center of gravity low, and hold the frame accurate because distortion affects climbing. Tipping tests should be thorough and reflect the terrain the robot must cross.
- Management lessons: a project without precise numeric goals is a blind one, the BOM should reach every single part, and maintenance checklists must be strictly followed. Test intensity decides how many unexplained bugs appear in matches.
- The suggested workflow runs from training and match video study through requirement and competitor analysis, early tests of key technology, full CAD, assembly and tuning, to abuse testing. It assumes one to three core people who keep pushing.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Performance figures and yearly schedule |
| 8-11 | Ammo pickup project: team, targets, plan, test video |
| 12-14 | Choosing the climbing concept, supplying ammo while collecting, competitor comparison |
| 15-16 | Requirement ranking and analysis table |
| 18-19 | Pneumatic system and component choices |
| 20-21 | Chassis height and aluminum tube frame |
| 22-23 | Rotary and linear mechanisms |
| 24-26 | Ammo pickup mechanism, sensors and jam issues |
| 27-29 | Island climbing mechanism and speed gains |
| 30 | Rescue mechanism |
| 31 | Suspension trade-offs |
| 32 | Weight reduction with simulation |
| 34-39 | R&D management: goals, BOM, schedule, checklists, testing |
| 40 | Full robot development workflow |
| 41 | Open design questions for the 2020 engineer |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
