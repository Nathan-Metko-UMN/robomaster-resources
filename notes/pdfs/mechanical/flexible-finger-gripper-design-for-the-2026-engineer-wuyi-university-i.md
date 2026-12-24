# Flexible-Finger Gripper Design for the 2026 Engineer (Wuyi University IMCA)

<!-- source: https://bbs.robomaster.com/article/1882734 -->
<!-- section: mechanical/engineer -->
<!-- about: Short design note on a lead-screw gripper with slotted TPU fingers for 2026 energy units, including drive options compared and a fix for joint play. -->

A 4-page design note from the IMCA team at Wuyi University, dated 2026-03-21, on a lead-screw gripper with soft TPU fingers. It is the end effector for picking up the energy units that replaced ore in the 2026 season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d72a44c028f34ceaa3791714ed9669661774073460986/%E5%A4%B9%E7%88%AA%E8%AE%BE%E8%AE%A1%E6%80%9D%E8%B7%AF%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/article/1882734) · 4 pages · IMCA, Wuyi University · 2026

## Key points

- Why a gripper: the 2026 rules dropped ore and added energy units with irregular surfaces, so the team judged suction cups no longer the best choice. It wanted a light, compact end effector that can grab from many angles.
- Rack and pinion with direct motor drive was rejected. Its rails set the finger travel and make grabbing more forgiving, but they add length and weight, and output torque depends entirely on the motor, so a large one is needed.
- A parallel linkage was rejected too. It is narrower and lighter, but it opens less, has a dead point where it delivers no torque, and loses efficiency through several links, so it also needs a high-torque motor.
- A lead screw was chosen because it gives high thrust from a small motor. The accepted costs are slower opening and closing than direct drive, and the need for a custom coupling.
- The mechanism works like a crank-slider: links join the flange nut to the fingers, so moving the nut up closes them and moving it down opens them. When closed, the nut face and fingers hold the object at three points.
- Compared with the team's first version, this layout removes most of the links. That leaves room for a longer center support, so the fingers open wider at the same overall size.
- The DM3507 motor has no output shaft, so off-the-shelf couplings do not fit. The team milled a two-part 6061 aluminum clamp with a 1 mm gap; side bolts tighten it around the lead screw, and six bottom holes connect it to the motor output.
- The fingers are TPU because PLA is stiff and cracks easily. TPU deforms around the irregular surface and absorbs the impact of grabbing.
- Testing showed that repeated cycling made screw threads rub on the plates and printed parts, which added play. Bushings of 5 mm OD and 3 mm ID at every joint fixed it, with no play seen on the robot afterward.
- The final finger drops the curved contact face for a flat one so it can bend. Nine parallel slots of graded width and spacing make one end soft for wrapping and the other stiff for holding; three bolt holes mount it.
- The note gives no grip force, cycle time, weight, screw pitch or success rate, so treat it as a concept reference rather than a validated spec.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Design goals, model and photo of the gripper, first two drive options |
| 2 | Lead screw choice and crank-slider sketches, open and closed |
| 3 | Milled screw clamp for the DM3507, nut holder, PLA versus TPU |
| 4 | Bushings that remove joint play, slotted finger shape |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
