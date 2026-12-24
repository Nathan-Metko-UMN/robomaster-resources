# Engineer High-Mobility Chassis, LingBUG (Dalian University of Technology), RM2026

<!-- source: https://bbs.robomaster.com/article/1969131 -->
<!-- section: mechanical/engineer -->
<!-- about: Design note on a step-climbing engineer chassis with front tracks and rear four-bar legs, including belt choices, faults and fixes. -->

Six-page open-source note from Dalian University of Technology's LingBUG team on its 2026 engineer chassis, which climbs the 200 mm step with front tracks and rear four-bar legs. The author joined after the early design work and warns that some details may be inexact.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b2ec4532355744bd983ea2a31182d6b71788323178884/%E5%B7%A5%E7%A8%8B%E9%AB%98%E9%80%9A%E5%BA%95%E7%9B%98%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/1969131) · 6 pages · LingBUG, Dalian University of Technology · 2026

## Key points

- Route choice: the team ruled out the bumpy road as slow and exposed. The 250 mm tunnel has no rollover risk but forces a very compact, possibly folding robot. They chose the 200 mm step: shortest route, highest rollover risk, and they already had a proven 2025 chassis.
- Climbing sequence: the front tracks grip the step edge while the rear legs extend to keep the track angle, and so the friction, constant. Once the front wheels and the mid-rear guide wheels are on the step, the legs retract and the robot drives forward.
- Front wheels and tracks are driven separately, because the engineer had a 120 W power limit and early-season rules did not count track power toward it.
- The front wheels sit on swing arms that fold inward to meet the 600 mm size limit at inspection. A linkage then opens them and holds them with a dead point and a preloaded spring. The team reports no inward folding in matches.
- Four track belts were tried. Red wore out fast with mediocre grip; green lasted longer and gripped better; the third used less power but was short-lived. The fourth (figure 6) lasted from pre-nationals training through nationals at a fairly low custom price, and is the one they recommend.
- The rear four-bar gives 200 mm of vertical travel and folds within the chassis height. A straight-up retraction was picked over a forward one so the link ends do not hit the step. At 249 mm tall, the chassis could in theory also use the tunnel if the arm is stowed inside it.
- Leg joints use DM4340 motors for their small size, with gas springs set to 15 kg to make up for low torque on a 33 kg robot. The motors are best mounted toward the front, since a forward center of mass lowers rollover risk.
- A sketch error left the guide wheels too short, and climbing succeeded less than 30% of the time. Lengthening them raised the success rate sharply.
- Known faults: gas springs leak oil and gas and drift apart in pressure, which unbalances the legs, so they need regular, costly supplier service. Rear legs also splay outward, letting the guide wheels touch the ground and hinder sideways motion; regular screw checks help.
- Main regret: regional inspection measured full extension with the robot on a 200 mm step, so the arm was short in matches. At nationals the large yaw was also limited to +/-90 degrees, and some level-3 cores could not be assembled. Advice: add a chassis Z-axis lift and use DM8009 or DM6248 leg motors.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Route comparison and front track concept |
| 2 | Front swing arm, inspection folding, track belt comparison |
| 3 | Track belt photos and rear four-bar design goals |
| 4 | Four-bar sketch, joint motor choice and placement, gas springs |
| 5 | Guide wheel error, known faults, arm reach problem, suggested changes |
| 6 | Chassis height (249 mm), spare internal space, credits |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
