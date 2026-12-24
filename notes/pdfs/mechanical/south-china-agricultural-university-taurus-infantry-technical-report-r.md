# South China Agricultural University Taurus: Infantry Technical Report, RM2022

<!-- source: https://bbs.robomaster.com/article/9117 -->
<!-- section: mechanical/infantry -->
<!-- about: RM2022 infantry report from South China Agricultural University with tested suspension, shooter, supercapacitor, auto-aim and autonomous navigation choices. -->

Technical report by team Taurus (South China Agricultural University), published September 2022, on its RM2022 mecanum infantry and an autonomous infantry version. Covers mechanics, circuits, firmware, vision and navigation. Terrain, power and heat limits are from 2022, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/04/210724ixvia0u303w9nwax.attach/%E5%8D%8E%E5%8D%97%E5%86%9C%E4%B8%9A%E5%A4%A7%E5%AD%A6%20Taurus%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9117) · 79 pages · Taurus, South China Agricultural University · 2022

## Key points

- Robot data: 530 x 475 x 470 mm, 17.9 kg, 2.86 m/s top speed, gimbal pitch -17 to 38 degrees. Drive uses four M3508 motors, the gimbal two GM6020, the feeder wheel one M2006.
- The chassis moved from independent to linked adaptive suspension so all four wheels stay on the ground. Soft extension springs made it nod, so the team switched to compression springs with two 85 mm shocks per wheel.
- Spring choice was a trade: two 2.0 mm wire, 53 mm springs per wheel landed ramp jumps better, while mixing in a 1.5 mm wire, 74 mm spring rode better on flat and bumpy ground. They chose the stiff pair to protect the frame.
- Suspension arm angle: they set the line from wheel center to pivot 5-12 degrees off horizontal, with the wheel slightly low. A lower wheel sends more shock into the pivot shaft; a higher one leaves too little ground clearance.
- A rounded frame of UPE corners between carbon fiber plates weighs about 0.7 kg more than the aluminum one but cuts the turning radius by 70 mm. Front guide wheels help prevent flips after ramp jumps, but were ruined after about 150 jumps at 120 W with mixed springs.
- Shooter tests: a barrel-less design with a grooved guide and screw hard stops held about 4 x 5 (unit not given) at 3 m, best with the groove ending 2 mm past the friction wheels. Spring-loaded bearing stops got worse after 200 shots. At high speed, top and bottom bearings kept shots on a small armor plate.
- Supercapacitor: nine 2.7 V 60 F cells, 1968.3 J, charged by an SC8701 buck-boost chip at up to 10 A. The bank overheated because the limit was set to 24.3 V while the real maximum was about 23.8 V; they lowered the limit.
- Power control scales motor current by a gain times the shortfall in buffer energy, so only two values need tuning. Capacitor charging stops while power limiting is active. Fire rate is set to 11.1 Hz with a barrel heat check.
- Auto-aim uses a 6 mm lens for 4-6 m targets, low exposure with automatic adjustment, light bar matching, PnP and a second-order Kalman filter. Gimbal overshoot on new targets was fixed by waiting for the filter to converge.
- The autonomous infantry uses a SLAMTEC A2 LiDAR, EKF odometry, AMCL and A* in move_base. The team admits poor AMCL accuracy, LiDAR distortion while spinning, and collisions because there is no local planner.
- The Z-axis damped gimbal was unfinished. Version 1 had slides that bound and sides that moved out of sync; version 2 used four 105 mm shocks but its linkage could lock at top dead center, and it was overweight.

## Where to look

| Pages | Topic |
|---|---|
| 7-8 | Lessons taken from other teams' infantry robots |
| 9-12 | Core specs, sensors, motors and mini PC |
| 13-17 | Adaptive chassis, springs, frame and ramp jump parts |
| 18-20 | Gimbal layout and shooter hard stop options |
| 21-24 | Wiring layout and finite element analysis |
| 25-32 | Controller boards and supercapacitor design |
| 33-41 | Firmware states, power, heat and fire rate control |
| 42-44 | Gyroscope firmware |
| 45-53 | Auto-aim and power rune algorithms |
| 54-59 | Autonomous infantry: protocol, localization, decisions |
| 60-61 | Radar station vision localization |
| 61-64 | Operator UI and protective shell |
| 65-72 | Version history, problems and fixes |
| 73-76 | Z-axis damped gimbal, mechanics and control |
| 79 | Reference links to other teams' open-source posts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
