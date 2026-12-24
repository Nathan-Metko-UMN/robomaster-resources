# RM2018 High School Winter Camp Technical Report, Group 6 (Infantry for the Versus Match)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: Beginner infantry build report from a 2018 high school winter camp, with magazine sizing, gimbal changes and simple motor and shooter fixes. -->

Short report by a high school group (five members named) at the RoboMaster 2018 winter camp on the infantry robot they built, with tasks scheduled from the 2nd to the 6th of the month. It is old and beginner level, so check any rule-related choice against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155734iqi9kjxhhivx7s95.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-6%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 12 pages · RM2018 High School Winter Camp, Group 6 · 2018

## Key points

- Chassis: two-layer 3 mm carbon fiber plate. The lower layer carries the motors and supports the battery; the upper layer holds the referee system and gimbal, with a slot that keeps the battery in place. Guards protect all four wheels, and armor plates sit as low as possible to be harder to hit.
- Gimbal: the first version was two motor mounts in a U shape, which restricted the turret's tilt range. The second version angled the pitch motor mount to gain tilt and cut lightening holes in the fiberglass plate.
- Magazine: the first streamlined design was dropped because it was too large to 3D print easily and space between the gimbal and the rear light bar was limited. The second uses flat carbon fiber plates with mortise-and-tenon joints.
- Magazine sizing: a cardboard mock-up showed that 200 projectiles take up about 900 cubic cm, so the group designed for 200 to 250. The upper half is shifted sideways to take load off the feeder motor opening and reduce jams.
- Assembly mistake: the joint slots were cut without enough clearance, so the magazine plates would not fit together. The group enlarged every slot and fixed the plates with hot glue.
- Pitch motor offline: the group checked the motor ID, wiring and each cable. Along the way, shorts from loose conductors burned a motor board and a development board capacitor, so both were replaced. The new motor was swapped last, because being new it had long been ruled out as the fault.
- Chassis code: the supplied demo code did not initialize the PID for the four chassis motors in chassis-only mode, so the chassis did not run properly. The fix was to add this in chassis_pid_param_init(void).
- Shooter fixes: slow the feeder motor when continuous fire fails, lower friction wheel speed when excess muzzle speed costs health, and swap any two of the three ESC motor wires if a friction wheel spins backward.
- Schedule: the robot was finished in the early morning of match day for both matches. A planned mode to spin the chassis independently of the gimbal, to take fewer armor hits, was dropped for lack of time.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Work schedule and design goals |
| 2-4 | Robot model and two-layer chassis |
| 4-5 | Gimbal versions |
| 5-7 | Magazine design, sizing and fit problem |
| 8-9 | Operator controls and tuning |
| 10 | Pitch motor fault finding |
| 11 | Chassis code fix |
| 12 | Shooter fixes and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
