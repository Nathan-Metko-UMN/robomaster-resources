# Ares captain's notes and technical report on the 2014 DJI RoboMaster summer camp (Team Phenix)

<!-- source: https://bbs.robomaster.com/article/97 -->
<!-- section: events/history -->
<!-- about: Captain's notes and report from the 2014 DJI summer camp: gimbal and chassis control, early auto-aim, cannon robot, ammo loader and lessons from losing. -->

Forum write-up from February 2015 by the captain of team Ares: control tips, a strategy letter to teammates, and the report of his 2014 summer camp team, Phenix. It covers a manual shooter robot, an automatic cannon robot and an ammo loader. Very old: rules, robots and parts have since changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/27/165456jlad8wcl42976jlc.attach/%E3%80%90%E5%88%86%E4%BA%AB%E3%80%91%E3%80%90Ares%E3%80%912014%E5%A4%8F%E4%BB%A4%E8%90%A5%E6%AF%94%E8%B5%9B%E5%BF%83%E5%BE%97%E4%BB%A5%E5%8F%8A%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/97) · 26 pages · Ares (2014 camp team: Phenix) · 2015

## Key points

- Camp format: each team had four robots, three manual shooters and one fully automatic cannon robot. Destroying the enemy base was the only way to win. DJI supplied the chassis, gimbal, shooter and circuit boards; teams wrote the control and auto-aim.
- Strategy from his camp matches: rushing the enemy base as soon as the match started won more often than other plans. He also tells teammates to put muzzle speed, damage and accuracy first, and to practice driving often.
- The top three teams shared three changes: locked yaw axis, relocated first-person camera, and larger friction wheels. The author says these simple changes beat his team's auto-aim work, and blames his team's result on settling for the stock design.
- Gimbal control used an outer position loop (encoder) and an inner speed loop (MPU6050 gyro). Too soft a tune shakes at speed; too stiff a tune heats the motors. He advises locking the yaw axis, since collisions could trip its motor's overcurrent protection and disable it mid-match.
- His PID trick is a variable gain: KP = error squared / coefficient + base value. The response stays gentle near the target and grows quickly for large errors.
- Auto-aim ran OpenCV on a tablet, using color and contour detection plus a learning step, and sent target X,Y over serial. The 60 ms cycle was about twice that of a PC, and aiming stuttered whatever the PID values.
- Feeding the vision error into the remote-control command worked much better than driving the gimbal motors directly from it.
- Large friction wheels raise muzzle speed, but the rubber rings were hard to size: too tight and they snap, too loose and they fly off, causing jams or burnt ESCs. He suggests gluing them to the wheel.
- The cannon robot fired golf balls with roughly five times the shooter's damage (two hits to kill instead of ten) but was inaccurate because its pitch axis would not hold. The team fixed the pitch axis with zip ties and used the robot for defense.
- The ammo loader sat on the field to save robot weight. Its magnet and reed switch trigger failed because the three chassis differed in height, so an operator triggered it remotely. The author concludes that carrying the loader on the robot is better.
- Chassis advice for mecanum wheels: cap speed slightly above the point where wheels start to slip, and smooth the speed command so sudden starts and stops do not upset the aim.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Control basics and variable-gain PID formula |
| 4 | HIP4082 full-bridge DC motor driver schematic |
| 5 | Advice on learning CAN |
| 6 | Mecanum chassis formula and wheel numbering |
| 8-10 | Strategy letter to teammates |
| 14 | Camp rules and robot line-up |
| 15-16 | Shooter robot assembly, wiring and chassis control |
| 17-18 | Gimbal dual-loop control and tuning |
| 18-19 | Shooter and ammo feed |
| 19-20 | Auto-aim setup, benefits and drawbacks |
| 21-23 | Cannon robot logic, pitch fix and ultrasonic obstacle avoidance |
| 23 | Field-placed ammo loader and why it fell short |
| 24-25 | Lessons learned and teamwork |
| 26 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
