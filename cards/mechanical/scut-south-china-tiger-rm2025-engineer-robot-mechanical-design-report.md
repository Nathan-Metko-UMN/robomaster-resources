# SCUT South China Tiger RM2025 engineer robot: mechanical design report

<!-- source: https://bbs.robomaster.com/article/803707 -->
<!-- section: mechanical/engineer -->
<!-- about: Design report for two RM2025 six-axis-arm engineer robots, with motor choices, joint design, ore storage, swerve and mecanum chassis, test results and admitted failures. -->

An 80-page open-source report from August 2025 on South China University of Technology's RM2025 engineer robots: a gripper-storage version on mecanum wheels and a later suction-storage version on swerve, both with six-axis arms. Ore exchange details follow the 2025 rules, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b9dea1932614474694129edeb7f34f061756123699532/RM2025-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E5%BA%94%E6%98%9F%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A%20.pdf) · [Forum post](https://bbs.robomaster.com/article/803707) · 80 pages · South China Tiger, South China University of Technology · 2025

## Key points

- Two robots compared: the gripper version weighs 27.5 kg (526 x 597 x 438 mm, four 3508 mecanum wheels); the suction version weighs 32 kg (530 x 530 x 442 mm, swerve with four 3508 and four 6020). Both list a 4 m/s top speed.
- Arm motors: DM8009 at J1, DM10010L at J2, DM4340 at J3, DM4310 at J4, and two DJI 2006 driving the end differential. J2 was sized by placing an estimated 5 kg arm mass at 785 mm, giving about 38.5 Nm.
- Arm links grew from 365 and 340 mm to 385 and 400 mm, because the shorter arm came close to a straight-line singularity in some exchange poses. The report works through the worst-case exchange frame pose.
- The differential saves weight and cost and allows endless roll, but bevel gear play hurts accuracy. Printed PETG gears skipped teeth because they bent; metal-printed 316L gears worked but needed shimming twice in about a month.
- The parallel linkage that keeps the UWB module level ran within 6-7 degrees of its dead point, so an impact could flip it and lock the arm. The fix was a hard stop on one pivot; a redundant constraint tried later did not work well.
- J1 on the first robot often skipped belt teeth with an idler tensioner. Fixed pre-tension by center distance stopped this on J1, at the cost of harder assembly and higher shaft load. J3 still skipped once in a violent crash.
- With one 15 L/min pump feeding two storage cups, unequal hose lengths gave unequal suction and dropped ore. The third version used a 40 L/min pump, vacuum logic valves and pressure gauges, which also made faults easy to see.
- Spinning while collecting ore was never used in matches: the big yaw leaned about 1 degree with the arm out, the cover scraped the Hall sensor, and the center of mass was off the rotation axis.
- Suction robot tests: level 4 exchange succeeded about 70% of the time at around 17 s. Fetching two gold ores from the large resource island took about 51-56 s through either tunnel, and about 1 min without one. Two batteries lasted a full 7 minutes.
- Gripper robot tests had many failed exchanges, blamed on little operator practice, a custom controller that was hard to use, and a linkage stop that blocked upward poses.
- Covers: 1 mm polycarbonate without cutouts absorbed 42 mm hits better than 2 mm, which cracked after roughly 20-30 hits. Cutouts and weak mounting caused most cover losses.
- Swerve lessons: new tire skins tore after 3-4 days of match use, so the team advises thicker ones with coarser tread. Loose screws led to two burst MF84 flange bearings; a cross bolt and shoulder screws with spring washers fixed some joints.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Background, requirements by robot version, arm and chassis choice |
| 8-10 | Ore storage choice, arm length calculation |
| 10-17 | Gripper robot: specs, J1 motor, belt drive and stress checks |
| 17-24 | J2 and J3: motor choice, bearings, tube reinforcement |
| 24-30 | J4, cable routing, pump placement and damping, solenoid valve |
| 30-35 | End differential and suction cup |
| 35-37 | Parallel linkage, UWB clearance, dead point fix |
| 37-43 | Mecanum chassis, welded frame, gripper ore storage |
| 44-53 | Suction robot: specs, arm changes, differential, linkage |
| 54-60 | Two-stage yaw, ore storage air circuit, calibration, stress checks |
| 60-62 | Swerve chassis: loose screws, suspension, tire wear |
| 63-70 | Gripper robot performance tests |
| 70-74 | Gripper robot strength and projectile tests |
| 74-79 | Suction robot performance and strength tests |
| 79-80 | References to other teams' reports, development timeline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
