# Seven-axis humanoid arm for an engineer robot: mechanical course design report (2025)

<!-- source: https://bbs.robomaster.com/article/713286 -->
<!-- section: mechanical/engineer -->
<!-- about: Student design report for a 7-axis engineer robot arm using M2006 and M3508 motors, with worked gear, worm, ball screw, belt and bearing calculations. -->

A 60-page mechanical course project, dated April 2025, by a RoboMaster student (school not stated). It designs a 7-axis arm driven by M2006 and M3508 motors to lift 6 kg, with hand calculations for each transmission. The arm is planned for a second-generation engineer robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7d22cc30fadb437299ab79d1d0e8b10a1743657860655/%E8%AF%BE%E8%AE%BE%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/713286) · 60 pages · 2025

## Key points

- Design target: lift 6 kg on 24 V, with a life of 8 h/day, 300 days/year for 5 years. The arm has 302 parts without screws. CAD mass is about 4.8 kg, and reach from claw tip to base joint is about 0.6 m.
- Motors: light joints use the M2006 (90 g, 1 N·m continuous) and heavy joints the M3508 (365 g, 3 N·m). The author counts on swapped gearboxes for up to 2.6 N·m and 15 N·m, and those higher figures drive the sizing.
- Base joint: needs about 51 N·m, so the M3508 drives a homemade planetary stage with 25/20/65 teeth, module 1, three planets and ratio 3.6. The first choice of a 23-tooth sun failed the assembly condition.
- Planetary gear width had to grow from 10 mm to 24 mm. At 10 mm the sun gear contact stress was about 1331 MPa against a 1000 MPa limit; at 24 mm it is 937 MPa. The gears are carburized 20CrMnTi steel.
- Elbow: an M2006 is folded beside the joint and drives herringbone gears, then a two-start worm set (module 2, 15:1, 40 mm center distance, about 80% assumed efficiency) for about 24 N·m. The worm is 45 steel and the wheel aluminum bronze.
- Wrist: two M2006 motors drive a bevel-gear differential through 10 mm wide S5M timing belts, giving pitch and roll. Total ratio is 3, for a calculated 7.8 N·m. The belt static safety factor is 6.25.
- Claw: a ball screw with 1 mm lead, driven through bevel gears, was chosen over a crank-slider and a rack. It cannot self-lock: the friction calculation would need a 106 mm screw diameter.
- Homemade crossed roller bearing: 3D-printed nylon rings with bought 6 mm rollers, tuned in 0.05 mm steps, then sanded and greased with lithium grease. Print all parts on one printer in one batch, and check often for cracks and wear.
- Check the numbers before reuse. The worm wheel contact stress is printed as 10.32 MPa because torque was entered in N·m, not N·mm. Our recalculation with the same formula gives about 327 MPa, over the report's 175 MPa limit. Wheel bending stress works out at 40 MPa; the 80 MPa in the margin is the limit.
- Limits the author admits: the design took only ten days, all parts still need strength checks, and a prototype must be tested. Suggested changes: a counterweight behind the shoulder, springs and dampers at the elbow and shoulder yaw, and a one-piece aluminum or stainless steel box frame instead of carbon fiber plate.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Design brief and targets |
| 7-12 | M2006 and M3508 motor data and curves |
| 12-16 | Concept for claw, wrist, elbow, upper arm and base |
| 17-18 | Fixed-axis gear reducer for the roll joint |
| 18-27 | Planetary reducer: tooth counts, strength checks, dimensions |
| 28-30 | Ball screw choice and self-locking check |
| 31-33 | Differential wrist and timing belt check |
| 34-42 | Worm gear design, strength checks, dimensions |
| 43-44 | Homemade crossed roller bearing |
| 45-48 | Herringbone gears and Ansys simulation |
| 49-54 | Shaft and bearing layout of each joint |
| 55-57 | Known weaknesses, balancing and improvements |
| 58-59 | First and second generation engineer robots |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
