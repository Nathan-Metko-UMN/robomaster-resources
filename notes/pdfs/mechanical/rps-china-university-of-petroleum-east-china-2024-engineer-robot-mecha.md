# RoboPioneers (China University of Petroleum, East China) 2024 engineer robot: mechanical design notes

<!-- source: https://bbs.robomaster.com/wiki//636995 -->
<!-- section: mechanical/engineer -->
<!-- about: Design notes for a 2024 swerve engineer with a 7-axis palletizing-style arm, including bearing, belt, wheel module and wrist failures and how the team fixed them. -->

Mechanical write-up of the RMUC 2024 engineer by team RPS, China University of Petroleum (East China), issued September 2024. Covers the swerve chassis, 7-axis palletizing-style arm and custom controller. Ore exchange targets follow 2024 rules, so check them against the current season.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4d209d2481424e97ac8be77ae83e06071743354697540/%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.docx) · [Forum post](https://bbs.robomaster.com/wiki//636995) · RPS, China University of Petroleum (East China) · 2024

## Key points

- Robot data: 34.9 kg, center of mass 27.5 cm above ground, 598 x 586 x 598 mm folded, 1200 x 1200 x 1065 mm extended. Swerve uses 4 GM6020 and 4 M3508. Arm uses 1 Damiao 8009, 2 CRA_R170_90, 3 Damiao 4310 and 1 GM6020.
- Results: the goal was a level 5 ore exchange within 15 s. The spec section gives about 12 s, and the conclusion says high-level exchanges settled near 7 s. Base to central resource island took 4.92 s. Spinning was left out of the design, which the team regrets.
- Arm layout: parallelogram links keep the end of the second arm segment level, like a gantry, with a 4-axis wrist after it. This leaves more room to mount the video link and puts the front weight on a machined part and its bolts, easing the gravity compensation a normal 6-axis arm needs.
- Timing belts on the arm failed. The joint carries about 34 Nm (7.5 kg at 0.47 m); belts skipped teeth, which ruined every stored arm pose mid-match. Tensioned rubber belts lasted 2 to 3 days. The team moved to direct drive and advises gears if extra reduction is needed.
- Check the math before reusing the MATLAB belt script. The printed stress of 226770 MPa is a unit slip: 680 N over 10 x 3 mm is about 22.7 MPa, still above the 20 MPa limit used. The team also admits the model leaves out arm weight effects, impacts and chassis motion.
- Base yaw joint: a double-row deep groove bearing with an n6 press fit, a second flange bearing for radial load, and a keyed H6/js7 joint for torque. Motor bolts still loosened with threadlocker, so a threaded 3D-printed cap now holds them in. No loosening in collision tests.
- Belt-side arm joint: deep groove bearings clamped on the inner ring loosened under long-term bending, so the team changed to crossed roller bearings (XRU1008, 2.91 kN static) and the wobble stopped. They also advise shoulder bolts at loaded pivots and support on both sides.
- Swerve module fixes after 2023: plates went from 4 to 5 mm, braces replaced cantilevered plates, and a screwed plate replaced circlips that kept popping off. A press-fit D-bore coupling on the M3508 removed the play that made the robot start crooked.
- Suspension: each wheel has two parallel MGN7H linear rails with 4000 N/m oil-damped shocks, tied by a 4 mm plate so both sides move together. In 2023 a single slider with four bolts took the load; the bolts kept falling out and ended up glued with epoxy.
- Wheels: a rounded tread was fast but had too little grip to push or hold ground, so they chose a flat tread. M3508 motors modified to 1:14 gave more speed than the stock 1:19 but had more backlash and uneven quality; adding gearbox lubricant helped but needs regular refilling.
- Wrist: a differential joint was dropped because 6061 bevel gears wore badly, belts could not be tensioned and the 2006 motors were weak. Direct-drive 4310 motors replaced it. A GM6020 on the roll axis, with a rotating air fitting, solved hose crushing at the hard stop.
- Operator lessons: an off-center video link made right-side level 5 exchanges hard, and centering it made them much faster. The custom controller copies the arm with 7 angle encoders, damping bearings on the joints that fight gravity, matching hard stops and a pump button for one-hand use.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
