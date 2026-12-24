# Infantry robot technical report, Group 4, RoboMaster 2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: High school winter camp report on a mecanum infantry robot built in about five days, with plate failures, magazine revisions, CAN ID problems and lessons learned. -->

Report by a seven-person high school group that built one mecanum infantry robot with an obstacle-gripping arm in about five days at the RoboMaster 2018 winter camp. It is old and beginner level; the camp rules and official 2018 parts and code it relies on do not match current seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155703q6c55j0qddldr54p.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-4%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 18 pages · Group 4, RoboMaster 2018 high school winter camp · 2018

## Key points

- Planned schedule: base plate design done on 5 Feb, gimbal design done and chassis tests started on 6 Feb, magazine design and code on 7 Feb, debugging on 8 Feb, match on 9 Feb. Three people did mechanical work, two embedded and two algorithms.
- The group dropped a suspended chassis because it needed more design time and the workshop lacked suspension mounts. They built a rigid double-deck chassis with M3508 motors and mecanum wheels, but later called suspension essential for this field.
- A test chassis made from Makeblock parts let embedded work start while the real plates were being cut. All plates were assembled in CAD first, which exposed hole misalignment caused by measuring errors.
- Ammo feed began as a bottom feed with tubes on a ball bearing so they could turn with the gimbal. Too few feed elbows and too little time forced a top feed, with a layered magazine to lower pressure on the projectiles and avoid jams. The final gimbal was the official unit, not their own design.
- The magazine took three versions: the first held too little, the second hit the light bar post when turning, and the third fixed both but left the video link bracket unstable.
- The gimbal base plate took four versions. One was redone because the main controller could not be mounted upside down; the next, in acrylic because carbon fiber plate had run out, snapped when the gimbal pitched up hard. The last was cut from fiberglass plate.
- After that break they ran stress analysis on every main plate. The report puts actual base plate deformation under 0.05 mm (its figure exaggerates the bending). They checked the most loaded screw after every match.
- The gimbal pitch motor showed as offline (three buzzer beeps) because its CAN ID was not set. The ID switches were under the motor's rear cover; chassis ESC IDs also had to match the code and wheel layout.
- To test the chassis without a gimbal, they commented out the osThreadSuspend(NULL) call that makes the chassis task wait for the gimbal task.
- The servo-driven arm performed poorly: loose servo mounting and only one day of testing. They would use motors instead. OpenMV aiming was dropped after the camera sensor failed, and infrared grip sensing was dropped because the arm was built too late.
- Lessons they list: model before building, finish and stabilize one function before starting the next, never trade basic functions for extras, and appoint a project manager to reduce friction between mechanical and embedded members.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Goals, schedule, risks and chassis concept |
| 2-3 | Chassis, gimbal, ammo feed and controller choices |
| 4 | Chassis plate revisions |
| 5 | Three magazine versions compared |
| 6-7 | Four gimbal base plate versions and the acrylic failure |
| 7-11 | Stress analysis of the main plates, acrylic versus carbon fiber |
| 11-12 | Arm code, and the dropped OpenMV and infrared ideas |
| 12-14 | Software structure, remote and keyboard controls |
| 14-15 | Gimbal, chassis and shooter tasks, CAN ID problems |
| 16-18 | Lessons learned and what they would change |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
