# HIT Shenzhen Nangong Xiaoying 2023 engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/9442 -->
<!-- section: mechanical/engineer -->
<!-- about: HIT Shenzhen's 2023 engineer robot report: gantry plus 3-axis wrist, suction cup, ore vision, controls, test results and a frank review of match failures. -->

46-page open-source report by HIT Shenzhen's team on its RMUC 2023 engineer: a lift, extend and sideways-slide gantry with a 3-axis wrist and suction cup. It was designed around the 2023 ore exchange rules, so check them against the current season. Many numbers did not survive text extraction; read them in the PDF.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/13/195308mywuyx3xufgdy2f0.attach/RM2023%E5%93%88%E5%B7%A5%E5%A4%A7%EF%BC%88%E6%B7%B1%E5%9C%B3%EF%BC%89%E5%8D%97%E5%B7%A5%E9%AA%81%E9%B9%B0%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E6%BA%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9442) · 46 pages · Nangong Xiaoying, Harbin Institute of Technology (Shenzhen) · 2023

## Key points

- The team first built a six-axis arm, then moved to three linear stages plus a three-axis wrist. The design goal was to reach every level-5 exchange pose without moving the chassis. The wrist sets orientation and the linear stages then correct position, which keeps the math simple.
- The lift is a two-stage, double-travel belt design driven by gear and hard-anodized aluminum rack. Assembly error made the gears skip at low positions; adding one more guide rail on each side fixed it.
- Two wrist axes use Damiao motors with dual encoders, so they need no homing hard stop. A rotary air fitting lets the suction cup turn without limit. A single silicone bellows cup holds its seal long enough to catch falling gold ore.
- The sideways-slide rail was checked for the shock of catching ore: about 10.35 N·m estimated against a 54.54 N·m static rating per slider. With two sliders the safety factor is about 10.5.
- Ore is reoriented in storage by two independently driven parallel rollers, made from printed hubs on steel shafts wrapped in sponge tape. In the review the team says this mechanism was enough and the ore bin itself was not needed.
- Gold ore vision uses a neural network for rough corners, then classical filtering by area, aspect ratio and contour shape. The exchange station uses classical vision only. The team admits similar-shaped lights can still fool it.
- The custom controller design used a visual tracking sensor, a Raspberry Pi and a microcontroller, with fixes for tracking faults, hand jitter and sensor offset. It was never used in matches; the team chose vision when it could not finish both.
- In matches, vision kept going offline and only one ore was exchanged with it. Two of the four matches also had wrong homing heights, later traced to code. The operator mostly relied on one-key sequences and manual adjustment.
- Running the arm and vacuum pump from one battery sometimes rebooted the arm; separate batteries solved it. A wrist wire pulled loose by rotation was rerouted and stopped dropping out.
- Ducted fans were tested to deflect darts. They worked near the launcher but moved the impact point by only about half a small armor plate near the outpost. The team says this work took too much time.
- Main lessons: rank features and drop the extras, fix reliability faults at once, and leave time for operator training. Operators should practice using only the screen, since they cannot hear the pump in a match.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Tactical goals and comparison of other schools' 2023 engineers |
| 7-8 | Function targets and core parameters |
| 9-10 | Mecanum chassis, suspension, wheel modules, lift and extension |
| 11-13 | Sideways slide, wrist, suction cup, ore rollers, video link gimbal |
| 13-14 | Hardware layout, wiring and air lines |
| 14-16 | Finite element and shock load checks |
| 16-18 | Code structure, kinematics and vision-assisted exchange math |
| 18-20 | Custom controller design |
| 20-26 | Gold ore and exchange station vision |
| 26-29 | Operator keys, one-key sequences, screen UI, match notes |
| 30-38 | Earlier six-axis arm: mechanics, kinematics, gravity feedforward |
| 38-40 | Ducted fan anti-dart tests and vision exchange tests |
| 41-42 | Version history and problem log |
| 43-45 | Match results, gaps against plan, lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
