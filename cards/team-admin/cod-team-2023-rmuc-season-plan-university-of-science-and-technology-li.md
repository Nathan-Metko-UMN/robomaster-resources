# COD team 2023 RMUC season plan (University of Science and Technology Liaoning)

<!-- source: https://bbs.robomaster.com/article/9208 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full 2023 season plan from a low-budget Chinese team, with robot targets, acceptance tests, training lessons and cost rules. -->

The 152-page season plan that team COD wrote in December 2022 for RMUC 2023, covering every robot, staffing, training, budget and team rules. It is a plan, not a results report, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/101345si2z16xxctesihtd.attach/%E8%BE%BD%E5%AE%81%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6COD%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9208) · 152 pages · COD, University of Science and Technology Liaoning · 2023

## Key points

- Useful as a model for a team with limited money: 35 full members, 3 advising teachers, 40,000 yuan of school funding for the season plus 80,000 yuan carried over from earlier years. The minimum goal is to leave the regional group stage, then push for the top 32.
- Infantry targets: over 20 Hz fire rate, shots at 7 m landing inside one small armor plate, and 500 rounds carried. The team admits its 2022 speed-sensor mounting disturbed the trajectory and its 7-tooth feeder wheel was too slow for the new target.
- The balancing infantry moves from passive suspension to wheel-legged, with Unitree A1 joint motors, 9025 drive motors and LQR instead of PID. The 2022 balancing attempt was abandoned over technical problems.
- Sentry: two stacked gimbals, each with its own pitch and yaw. The upper one takes long shots at the outpost, the lower one covers close targets. Known risks are a high center of mass, a partly blocked view for the lower gimbal, and CAN bus congestion.
- Hero targets: bottom ammo feed with bearings added to the feed path to cut 42 mm friction and jams, pitch range of -16 to 52 degrees, and muzzle speed held within 0.2 m/s. The 2022 hero let projectiles slip past the pre-load position.
- Hero acceptance tests worth copying: 15 hits from 20 lob shots at 20 m, six stable ramp jumps in a row, three 20 cm drops, and emptying a full magazine with no jam.
- The cable-linked adaptive suspension joins front and rear arms on each side with a linear rail, then links left and right sliders with bicycle brake cable in a closed loop, so all four wheels keep similar ground load.
- Engineer: a vacuum suction cup on an arm replaces the mechanical claw, with lift, forward reach and sideways travel, for the new variable-pose exchange station. The team had never tested suction cups and lists this as a risk.
- Dart launcher: two friction wheel sets, with lead screws driven by 3510 motors for yaw and pitch. Precise bearing guides were too expensive along the full length, so only the front is precise and a plain rod guides the rear.
- Supercapacitor board moves from buck to bidirectional buck-boost on an STM32F334 with low-side current sensing. A separate LM3150 converter supplies 12 V at up to 12 A.
- Radar station: a two-layer asynchronous YOLO detector that still reports friend or foe when the robot number is unreadable. Hidden robots are extrapolated from their last two positions, up to a set limit.
- Trainee selection: about 390 newcomers are cut to 30, scored 70% on training performance and 30% on an internal contest. The plan lists lesson-by-lesson topics for each technical group.
- Cost control: purchases need captain and finance approval in Feishu before ordering, items over 100 yuan are logged into stock, and first prototypes use acrylic or epoxy board instead of carbon fiber plate.

## Where to look

| Pages | Topic |
|---|---|
| 9-12 | Season goals and technical targets by group |
| 23-36 | 2023 rule changes and infantry plan, including balancing infantry |
| 36-52 | Sentry: dual gimbal design, tests, schedule |
| 52-64 | Hero: ammo feed, suspension, acceptance tests |
| 64-76 | Engineer: mechanism comparison, suction cup and arm |
| 76-84 | Dart and dart launcher |
| 84-88 | Radar station |
| 88-96 | Drone |
| 96-97 | Custom client UI and custom controller |
| 97-104 | Existing technology and planned breakthroughs, with circuit boards |
| 105-112 | Team structure, roles and headcount |
| 113-118 | Recruiting steps and training lessons by group |
| 119-131 | Funds, equipment inventory and collaboration tools |
| 132-137 | Fundraising, purchasing, reimbursement and cost control |
| 138-142 | Publicity plan and sponsor benefits |
| 143-151 | Charter, meetings, attendance and trainee selection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
