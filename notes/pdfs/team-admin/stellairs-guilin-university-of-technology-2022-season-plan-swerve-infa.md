# Stellairs (Guilin University of Technology) 2022 Season Plan: Swerve Infantry

<!-- source: https://bbs.robomaster.com/article/8748 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan from Guilin University of Technology for a double-barrel swerve infantry, with a towing mechanism idea, supercapacitor sizing, schedule and priced parts list. -->

A 17-page plan, dated December 2021, by team Stellairs of Guilin University of Technology for a 2022 infantry robot with swerve chassis and double barrel, written for RMUT, the single-event contest. It states intentions, not test results, and is based on 2022 season rules, so check current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/16/203528lz2z214arf2ga4de.attach/%E6%A1%82%E6%9E%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20Stellairs%E6%88%98%E9%98%9F%20RoboMaster%202022%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E5%8D%95%E9%A1%B9%E8%B5%9B%E6%AD%A5%E5%85%B5%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/8748) · 17 pages · Stellairs, Guilin University of Technology · 2022

## Key points

- The team moves from mecanum to swerve because mecanum wheels lose energy when spinning or strafing. It skips the optional automatic and balancing infantry as too hard for its current strength.
- Main swerve drawback: an unpowered robot cannot be towed by the engineer for revival. Each rubber wheel touches the ground on its steering axis, so towing creates no torque to turn it.
- Proposed fix: a linkage and servo on each wheel bracket shift the wheel off the steering axis, so it trails like a shopping cart caster. The plan had this tested on a trial chassis first; no result is given.
- The chassis uses four M3508 drive motors and four M6020 steering motors. Expected trouble is the four wheels not reaching their angles together, which causes stutter; the answer is cascaded PID with an outer angle loop and inner speed loop.
- Supercapacitor: nine 2.7 V 50 F cells in series, working from 12 to 24 V. The team estimates 1300 J usable and about 1100 J after 85% efficiency, enough for roughly 8 s at 200 W output under an 80 W limit.
- Shooter goals are less spread, a steadier fire rate and no empty shots or jams at high feed rates. Control work targets the friction wheel speed drop between shots; the gimbal gets dual-loop control plus feedforward.
- Vision plan: a neural network finds armor plates, traditional processing refines the light bars, and four corner points go to a PnP solve. A Kalman filter predicts motion, and keypoint prediction will be compared with the traditional method.
- Costs, apparently in yuan: 6,405 for mechanical parts, 22,131 for hardware (15,000 of it already owned), 8,530 for tools already owned, 5,000 for travel and 9,000 for other items. The TX2 computer alone is listed at 7,000.
- Staffing is three people each in mechanical, embedded control and vision. The schedule runs from a test chassis in October 2021 to a new robot in January 2022, a redesign in March, then changes after the University League.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Rule analysis and goals: swerve, double barrel, mobility, accuracy |
| 4-5 | Mechanical plan: towing problem, caster mechanism, shooter and gimbal |
| 5-7 | Hardware: supercapacitor sizing, boards, risks, sensors |
| 7-8 | Control software and vision algorithms |
| 8-9 | Test plan |
| 9-10 | Schedule by group |
| 11-13 | Staffing, roles, training and knowledge handover |
| 13-15 | Parts list with prices |
| 15-16 | Budget totals, funding and purchasing rules |
| 17 | References on friction wheels, motors and airflow |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
