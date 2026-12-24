# WMJ (Northwestern Polytechnical University) engineer robot mining season plan, RM2022

<!-- source: https://bbs.robomaster.com/article/8766 -->
<!-- section: team-admin/season-plans -->
<!-- about: RM2022 plan for a mining-only engineer robot: mechanism comparison, suction cup and 1100 mm slide design, boards, firmware layers, vision, schedule and budget. -->

Season plan by team WMJ of Northwestern Polytechnical University for an engineer robot in the RM2022 single-event ore mining contest, dated December 2021. It is a plan with few test results, and the 2022 ore and resource island rules it relies on have since changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/28/195754a4yi5m515an04a5p.attach/%E8%A5%BF%E5%8C%97%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6WMJ%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8766) · 18 pages · WMJ, Northwestern Polytechnical University · 2022

## Key points

- Scope choice: the mining event does not need rescue, obstacle carrying, 42 mm resupply or strong terrain ability, so the team gives those up and accepts less combat strength in exchange for faster ore pickup, reorientation and exchange.
- Pages 3-5 compare mechanisms seen on other teams' engineers: claw, suction cup and roller intake; short and long lateral travel; one-stage, two-stage and parallel-link lifts; three ore storage layouts; and ways to flip ore.
- Suction cups were picked over the claw because they handle odd ore poses and lose no height when catching falling ore. Admitted risks: no prior experience with them, possible dropped ore, and the need to face the ore squarely.
- Chassis and lift: 420 mm wheel track and ground clearance cut to about 50 mm, while still able to climb the resource island's small slope. The low chassis lets a simple one-stage lift cover 600-1000 mm.
- Lateral motion: a two-stage slide that moves both left and right, with a stated travel of 1100 mm. More than 900 mm lets the robot park at ore position 3 and also reach position 2, at the cost of weight, space and a center of mass that shifts forward and up.
- Ore storage and flipping share one set of vertical friction wheels that raise, lower and rotate the ore in roll and pitch. A camera inside the body reads the pose so the barcode side can be turned down without operator input.
- Electronics: two identical custom main controllers, one for the chassis and one for the upper body, joined by an 8-pin cable carrying CAN and power. Add-on boards drive solenoid valves and analog servos.
- Hardware risks they list: daisy-chained C620 ESC power puts the full current through the first board, the servo board's step-down converter may burn out under heavy load, and relays respond slowly.
- Firmware has three layers: commands and automatic state machines, mechanism modules (calibrate, run, reset), and direct device control. All logic is solved on the chassis board. Axes with hard stops are zeroed by stall detection.
- Vision uses a RealSense depth camera: blinking island lights trigger the slide, two light gates time the grab, HSV and shape filters find silver ore, and HOG features with an SVM classify ore pose. Match lighting is the main worry.
- Budget lines add up to about 36,000 (currency not stated, presumably yuan), with the chassis largest at 11,000. Funding plan: 30,000 from the school, 20,000 from the team and a 10,000 emergency reserve advanced by members.
- Schedule: module designs are drawn and tested first while three full robots are drawn in overlapping weeks. In week 16 the team picks two to build. Up to three full-robot versions are planned: mid-term video, regional and national finals.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and what the mining event does not need |
| 3-5 | Mechanism comparison with pros and cons |
| 5-7 | Chosen mechanical design and target dimensions |
| 7-8 | Controller and expansion boards, with risks |
| 8-9 | Sensor choices: light gates, laser ranging, depth camera |
| 9 | Three-layer firmware structure |
| 10 | Motor control, calibration and vision methods |
| 10-11 | Test plan |
| 11-14 | Week-by-week schedule for three groups |
| 14-15 | Staffing and group duties |
| 15-16 | Iteration plan, budget and funding |
| 16-17 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
