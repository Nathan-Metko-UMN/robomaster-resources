# Harbin University of Science and Technology A.I.R. 2022 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/8686 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 RMUC season plan from Harbin University of Science and Technology's A.I.R. team, with design choices, small tests and budgets for most robots, plus strict team management rules. -->

A 114-page season plan by team A.I.R. of Harbin University of Science and Technology for RMUC 2022, covering all robots, budgets, schedules, team structure and discipline rules. It dates from late 2021, before the robots were finished, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/205746ozttfrqmztwhrtdh.attach/%E5%93%88%E5%B0%94%E6%BB%A8%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6A.I.R.%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8686) · 114 pages · A.I.R., Harbin University of Science and Technology · 2022

## Key points

- Infantry frame: static analysis led them from 20x20x2 mm to 30x30x1 mm aluminum square tube, which they rate about 3 times stronger, after last season's tubes bent and cracked within a few matches. They chose a stacked frame over a spliced one for easier wiring, assembly and lower weight, accepting a higher center of mass.
- Infantry drive: the first robot keeps mecanum wheels. Swerve lost out because steering motors now count toward chassis power, bumpy roads reduce its spinning advantage, and the team had no swerve control experience. A swerve chassis was to be built later for comparison.
- Infantry suspension links front and rear wheels and has two spring stages: a light extension spring works alone below 30 mm of height difference, and the main spring joins above that. Four-wheel linked suspension was put off as harder to machine and possibly unable to drive straight.
- Sentry barrel test with new friction wheels: spread diameter was 91, 122 and 150 mm at 8, 10 and 12 m with a barrel, against 95, 143 and 165 mm without. They kept the barrel.
- Sentry layout: one gimbal above and one below the chassis, with friction wheels and speed sensor on opposite sides of the pitch axis to cut inertia. Ammo runs along the side because they lacked experience feeding 17 mm projectiles through the yaw axis. A lever clamps the drive wheel to stop slipping.
- Hero moves from top feed to bottom feed. They compared their old hero with HIT Shenzhen's open-source bottom-feed design: empty center of mass 271.2 against 200 mm high, 5 m hit rate 95% for both, 8 m hit rate 83% against 80%. Main risks are jams at the feed inlet and a path length that changes with pitch.
- Hero wheel coupling: D-shaped bores in soft 6061 aluminum deformed and caused backlash. Clamp couplings hold more torque but let wheels splay outward and load the motor bearing, so they chose an expansion sleeve with an outboard deep-groove ball bearing.
- Engineer: a photoelectric sensor on the pneumatic gripper triggers closing to catch falling ore. In tests from 30 to 60 degrees of sensor tilt, only 60 degrees worked. The rescue claw uses a motor and lead screw instead of an air cylinder or electric actuator, to save air and money.
- Dart launcher: two-stage friction wheels replace elastic bands, which were inconsistent. One wheel pair at a stated speed of 9000 gave about 16 m/s. With 60 mm wheels and a 38 mm dart they settled on 94 mm spacing, squeezing the dart 2 mm per side.
- Drone: cut from 12.6 kg to about 12 kg, including a guard 1.5 kg lighter. With DJI E2000 motors and four TB48S batteries it hovers 16 min empty but only 5 to 6 min with gimbal and guard. They suspect excess weight caused last season's uncontrolled yaw rotation.
- Planned budgets, apparently in yuan: infantry 15,950, sentry 11,500, hero 18,700, engineer 10,020 (its listed items add up to 10,200), dart 6,300, radar station 6,500. The drone section gives no budget. The radar station uses cameras and YOLOv5 because the team could not afford lidar.
- The team admits it never reached the national finals and suffers from lost know-how. Its answer is strict: 34 h is a full week, under 30 h is a violation, and exams each term can swap the bottom three members of a group with top trainees. Recruiting starts from about 1,000 newcomers.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Team history, goals and weaknesses |
| 8-10 | 2022 rule analysis |
| 10-21 | Infantry: frame, suspension, wheel choice, budget |
| 21-33 | Sentry: dual gimbals, ammo path, barrel test |
| 33-46 | Hero: bottom feed, couplings, single-shot stop |
| 46-59 | Engineer: ore gripper, catch test, rescue |
| 59-72 | Dart and dart launcher: friction wheel tests |
| 72-83 | Drone: endurance, guard, gimbal, wiring |
| 83-86 | Radar station: YOLOv5 plan and budget |
| 86-87 | Technology in hand and still to develop |
| 88-97 | Team structure and job descriptions |
| 97-100 | Recruiting, training and culture |
| 101-103 | Workshop, file management, finance |
| 104-107 | Publicity and sponsorship packages |
| 108-110 | Task, test and review workflows |
| 110-113 | Attendance, promotion exams, rewards and penalties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
