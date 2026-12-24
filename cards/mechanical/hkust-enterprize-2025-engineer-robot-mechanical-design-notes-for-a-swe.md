# HKUST ENTERPRIZE 2025 engineer robot: mechanical design notes for a swerve six-axis arm

<!-- source: https://bbs.robomaster.com/article/803685 -->
<!-- section: mechanical/engineer -->
<!-- about: Design report for HKUST's 2025 swerve engineer with a six-axis arm: joint design, wrist, 3508 vacuum pump, step climbing, costs and admitted mistakes. -->

Mechanical design report by HKUST team ENTERPRIZE on its 2025 engineer: a six-axis serial arm on a swerve chassis that exchanged level-4 ore in 5.8 s at best. The author expected big engineer rule changes for 2026, so treat size limits and ore tasks as 2025-only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fc8e4203f60847e1a15f1da9a66f36561759429654138/RM2025-%E9%A6%99%E6%B8%AF%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6-ENTERPRIZE%E6%88%98%E9%98%9F-%E5%B7%A5%E7%A8%8B%E7%BB%93%E6%9E%84%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/803685) · 19 pages · ENTERPRIZE, Hong Kong University of Science and Technology · 2025

## Key points

- Results against goals: level-4 exchange took 5.8 s at best and under 10 s on average (goal 20 s). Storing and retrieving ore worked only about 90% of the time, partly because both storage slots share one pump, so a failed second store can drop the first ore.
- Core specs: 38 kg with referee system, 590 x 590 x 540 mm at start, upper arm 380 mm, forearm 420 mm. J2 and J3 have no mechanical hard stops, J4 and J6 spin freely, and J1 has a sliding stop that allows one full turn.
- Arm motors are LK-MG8016E (J0, J1), MG8010E (J2, J3) and MG4010E (J4 to J6). The team measured over 150 Nm peak on the MG8010E, rated 40 Nm peak. The MG4010E can lose its zero point; they suggest the DM4310 instead.
- Link lengths came from trying poses in CAD, not from calculation. A longer arm helps exchange but is harder to fit into the gold ore slot; remedies are a lower J1, a long forearm with a short upper arm, or an L-shaped forearm, plus a short wrist.
- Each swerve module weighs 2 kg and is about 300 mm tall, with 5-inch solid scooter tires at about 18 yuan. Grip and wear were excellent, but polyurethane wheels would cut it to about 1.7 kg. MGN7 rails need aluminum clamps: the M2 screws sheared after repeated step impacts.
- J0 and J1 use 04C chain, tensioned by wedging in fiberglass plate. J0 still shakes when the arm is near full reach, because inertia changes so much with pose. The gimbal comes off the chassis in under 10 minutes by removing the chain and one ring of screws.
- J4 passes air through a rotary joint and a 5 mm tube inside a hollow slip ring, and is driven through universal joints. Use the graphite-bearing type (about 50 yuan each); ordinary ones have too much backlash. Set screws slipped 5 to 10 degrees until the joint was glued with bearing adhesive.
- The wrist drives J6 and a pair of small wheels from one motor, so the arm tip can push the robot up steps. Two rotary joints keep the air tubes still. The weak spot is a protruding rotary joint that snapped once against the ore slot, so carry a spare.
- They rebuilt a 110 yuan C4 vacuum pump around a 3508 motor: under 300 g, still -85 kPa, and more flow than the original 40 L/min. Motor current also shows whether the suction cup has sealed. The original brushed motor was heavy and its sparking upset the robot's power network.
- Step climbing uses a removable front lift plus the arm at the rear, all under manual control. The report gives two best times: 10 s (page 4) and 15 s (page 17, after one evening of tuning). Admitted problems: the lift breaks easily when spinning, the operator cannot see, and stability is doubtful.
- The custom controller copies the arm's geometry, with one link shifted to fit the operator's arm so he never changes grip. The team credits it for much of the 5.8 s result, and found a delta-type controller had no real advantage.
- Total development cost was about 12,000 yuan, or about 8,000 yuan for the robot itself, excluding sponsored joint motors and reused 3508s. It went from first file to competition in three months; the author regrets too many extra features and too little software tuning time.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Design principles for large-arm engineers |
| 4 | Goals versus actual results |
| 5 | Dimensions, joint ranges and arm motor choice |
| 6-7 | Link length selection and layout |
| 7-9 | Chassis and swerve modules |
| 9-11 | J0 and J1 chain drives, J1 stop, gimbal structure |
| 12 | J2, J3 and upper arm |
| 13-14 | Forearm, J4 air and power routing, universal joints |
| 14-15 | Wrist, suction cup and air path |
| 15-17 | Linked motion limits, UWB mount and wiring |
| 17-18 | Step-climbing lift and its problems |
| 18 | Vacuum pump converted to a 3508 motor |
| 19 | Custom controller and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
