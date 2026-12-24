# Xiamen University RCS: 2023 Hero Robot Technical Report (bottom-fed, pusher-fired)

<!-- source: https://bbs.robomaster.com/article/9376 -->
<!-- section: mechanical/hero -->
<!-- about: Xiamen University's 2023 hero robot report: bottom-fed pusher shooter, carbon fiber chassis, in-house boards, and an honest list of failures and fixes. -->

Technical report by Xiamen University's RCS team on its 2023-season hero robot, published July 2023. It covers mechanics, in-house circuit boards, firmware and a frank review of match results. The test record section holds only template text, so there is no test data. Check current rules before reusing numbers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202307/16/130644ojcj0ksfj4sccfuf.attach/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RCS%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9376) · 31 pages · RCS, Xiamen University · 2023

## Key points

- Layout: mecanum hero of 630 x 525 x 585 mm and 25 kg, with a 450 mm track, gimbal pitch from -15 to 55 degrees and 96 large projectiles on board. Listed performance is 2.0 m/s driving, 9.8 m/s muzzle speed and 60 mm spread at 5 m.
- Ammo feed: projectiles rise from the feeder wheel straight through the slip ring to a hard stop at the pitch axis. A 2006 motor then gears a fiberglass pusher that sends one ball into the friction wheels and blocks the next. There is no barrel.
- Jams came from gaps where acrylic tubes joined; widening the upper path helped. The team still lists rough joints between parts as a jam risk in its final review.
- A microswitch closes the loop on the feeder motor, replacing open-loop angle control. At high pitch the switch was sometimes not pressed and the robot double-fired, so a second switch was added.
- Feeder wheel mounting took three tries: a printed wheel wore and slipped on the 3508 shaft, a long through-bolt then snapped, and a machined wheel held by an expansion sleeve finally worked.
- Pitch uses gears to lower the motor and shield it from shock, with a constant-force coil spring balancing the front-heavy gimbal. In matches, gear backlash made fine pitch adjustment hard and hurt lob shots at the outpost.
- Accuracy was good within 10 m but erratic beyond it. The team blames the worn stop that holds the ball before firing, as well as the pitch backlash.
- Chassis: three layers of slotted carbon fiber plate, with the armor supports carrying load. It handled slopes and drops well, but was slow to repair, and bearings added under the body to clear steps sat too low and caused a failed climb.
- Other regrets: the slip ring was too big and heavy, the low video link was blocked by structures when aiming up, and the power limit left the robot slower than rival heroes.
- Electronics: stackable 40 x 20 mm boards. The power chain is an LTC2946 monitor, LT4356 surge stopper (up to 80 V) and LT8653S buck converter giving 5 V and 3.3 V at 2 A; the main controller uses an STM32F405.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Goals, comparison with other teams' heroes, target numbers and core parameters |
| 7-9 | Chassis: suspension, wheel units, three-layer carbon fiber structure |
| 9-11 | Gimbal pitch drive, gravity compensation, ammo feed and shooter |
| 11-13 | Materials, sensor placement, board protection and stress analysis |
| 14-20 | In-house electronics: power tree, power, control and motor modules, part choices |
| 20-22 | Software environment, code layout and HAL changes |
| 22-24 | Chassis modes, power limiting, gimbal and shooter control |
| 25-27 | Version history and table of problems and fixes |
| 28-30 | Match performance review and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
