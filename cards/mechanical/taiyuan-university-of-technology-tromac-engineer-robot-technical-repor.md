# Taiyuan University of Technology TRoMaC engineer robot technical report, RMUC 2022

<!-- source: https://bbs.robomaster.com/article/9135 -->
<!-- section: mechanical/engineer -->
<!-- about: 2022 engineer robot report covering friction wheels that knock ore from rivals, a timing belt link for full reach, test data and admitted design failures. -->

Mechanical report on the 2022 engineer robot of team TRoMaC, Taiyuan University of Technology. Its focus is knocking falling gold ore away from rival engineers. It relies on the 2022 ore and size rules, which later seasons changed, so read it for the mechanisms.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/08/160621rklbgjjdbn4bpotb.attach/%E5%A4%AA%E5%8E%9F%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6TRoMaC%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9135) · 20 pages · TRoMaC, Taiyuan University of Technology · 2022

## Key points

- Main idea: friction wheels on the gripper hit the ore the moment it is touched, sending it toward the team's own half. A ducted fan was also tried, but it was bulky, hard to combine with the gripper and moved the ore only a short way.
- Bench test against a DP-50 suction cup: success depended on how far the friction wheel sat above the cup. It was 9.4% at -1 mm, 21.6% at 0 mm, 45.1% at 2 mm, 84.2% at 3 mm and 100% at 4 mm.
- A cup that flips up loses usable height: about 5 mm when the catching plane is 60 mm from the pivot. This loss is what gives the friction wheels their chance.
- Key mechanism: a timing belt acts as a tension-only link between moving stages. The robot reaches the 1 m height limit without lifting the whole stage that far, stays within the size limit in every pose and keeps its mass lower.
- The belt link was sized with a SolidWorks sketch only: enter the known dimensions, drag the sketch through the motion and adjust until it works. The resulting link length was 545.74 mm.
- Core numbers: 595 mm cube at start, 1082 x 925 x 1000 mm extended, 36.4 kg, center of mass at 257 mm, ground clearance 45 mm. The chassis is welded thin-wall aluminum tube with bolted, replaceable bumpers.
- Lift: two M3508 motors, 04C chain and MGN12H linear rails. Reach: 486 mm in two stages, an air cylinder on rails, then rack and pinion on tube carriages. Each stage is driven from one side only; 0.4 mm of preload removes play.
- Rust on the rails and chain stalled the lift after the regional. Motor output had to be raised to 1.1 times normal. The team advises rust protection and a higher output limit in software.
- Admitted worst mistake: welding the lift slider tubes to the front and rear beams concentrated stress at the welds. The lift frame bent badly and the sideways motion stopped working.
- The robot could tip forward when extending while raised. Fixes were three 1.4 kg lead blocks in the chassis tubes, a throttle valve on the first-stage cylinder and a chassis speed limit when raised. It did not tip again.
- M3508 motors without gearboxes knock ore away well but lack the torque to turn ore held by one corner, which made the operator's job harder.
- Assembly began in early May and the team left for the event in early June, so testing and operator practice were cut short. They conclude that these two should take most of the project time.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Core parameters, start and extended poses |
| 5-7 | Fan versus friction wheel, test rig and success rates |
| 8-9 | Chassis and lift, rust problem |
| 9-10 | Two-stage forward extension |
| 11-12 | Gripper, cameras and operator view, rescue card module |
| 13-14 | Timing belt link and sketch method |
| 14-15 | In-house machining and 3D-printed parts |
| 16-17 | Wiring and power distribution board layout |
| 17-18 | Failures, fixes and lessons |
| 19 | Links to other teams' engineer designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
