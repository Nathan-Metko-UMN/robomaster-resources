# Season plan, RMUC 2024: TCN team, Liaoning Petrochemical University

<!-- source: https://bbs.robomaster.com/article/9574 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2024 season plan from team TCN with robot redesigns, lessons from 2023, performance targets, a 45,000 budget, staffing and sponsorship plans. -->

The 65-page 2024 University Championship season plan of team TCN, dated December 2023. It covers goals, plans for every robot, staffing, budget, publicity and sponsorship. It is a plan, so it holds targets rather than test results, and it relies on 2024 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/185847y7f73jc7nfzco83o.attach/%E8%BE%BD%E5%AE%81%E7%9F%B3%E6%B2%B9%E5%8C%96%E5%B7%A5%E5%A4%A7%E5%AD%A6_TCN_%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9574) · 65 pages · TCN, Liaoning Petrochemical University · 2024

## Key points

- The team rates itself upper-middle among teams outside the top tier. It has 25 full members and 31 trainees, and it aims for a regional second prize and a top-110 university ranking. The fallback is a University League third prize.
- The total budget is 45,000 (currency not stated, presumably yuan): infantry 15,000, engineer 12,100, drone 10,000, sentry 3,000, radar station 1,600, hero 1,500, dart 500, plus 500 for operations and 800 for travel. Engineer and drone each get a high-cost and a low-cost plan, chosen once the other robots are built.
- Hero lessons from 2023: a long ammo path with a feed angle near 45 degrees at the gimbal kept jamming, the chassis was too big and hit walls leaving the start zone, and a mismatched supercapacitor caused over-power damage and disconnects.
- Hero redesign: the ammo path moves outside, above the slip ring, and the mini PC takes the freed space. Pitch uses one GM6020 on one side instead of two. Yaw runs on two 65-tooth 5M timing pulleys, and the friction wheels use M3508 motors without gearboxes.
- Infantry and sentry both move to omni wheels. On the old sentry, spinning on mecanum wheels drew a lot of power but stayed slow. The sentry chassis becomes round, and its magazine and feeder wheel move to the center of the gimbal, so the ammo path is shorter and balance does not shift as ammo is used.
- The engineer drops its gantry and claw for an arm with suction cups, because 2024 ore sits inside a semi-enclosed resource island. Joints 2 and 3 use Unitree A1 motors (33.5 N*m peak), as joint loads often reach 20 N*m. Two cups have their own vacuum pumps, and a third pump backs up both.
- The dart launcher uses two friction wheel stages and longer rails. Pitch moves from a worm gear to an electric linear actuator with gyro feedback over 25 to 45 degrees. Aluminum extrusion replaces square tube to save drilling, and fiberglass replaces epoxy plate that let the frame shake.
- Performance targets: hero 80% of 20 shots on a large armor plate at 5 m, and as a stretch goal 80% of 15 lob shots on a 600 mm target at 20 m. Infantry 85% of 50 shots on a small plate at 5 m. Dart 25% on a 350 mm target at 16 m.
- Vision combines OpenCV contour filtering, YOLO models and Kalman filter prediction. The team admits recognition gets poor above 30 frames per second and that changing light disturbs the camera, so it plans faster code and automatic exposure. It also says vision was not yet truly in use on its robots.
- The team designs its own four-layer main controller around an STM32H742 (H743 is named elsewhere), with IIC, CAN and UART and ESD protection on the timer channels. The earlier board was never optimized for electromagnetic interference, so a smaller redesign is planned.
- Weight lessons: too many fasteners and too little plate lightening made robots heavy and slow. New rules are stress analysis of key joints, epoxy plate for lightly loaded parts, carbon fiber or fiberglass where possible at the shooter and core chassis joints, bolts only where needed, and rivets between modular parts.

## Where to look

| Pages | Topic |
|---|---|
| 5-11 | Team resources, technical skills and list of open-source references |
| 11-15 | Per-robot performance targets, self-assessment, goals and reasons |
| 17-20 | Lessons from 2023 and reading of the 2024 rules |
| 20-24 | Infantry plan, schedule and vision pipeline |
| 24-28 | Hero problems, redesign and schedule |
| 28-31 | Engineer arm, suction system and schedule |
| 32-35 | Sentry redesign and schedule |
| 35-39 | Drone flight control, wiring to main controller and vision |
| 40-43 | Dart and dart launcher redesign |
| 44-46 | Radar station plan |
| 46-47 | Operator interface, custom controller and semi-automatic control |
| 47-50 | Technical reserves: control, software framework, main controller |
| 51-56 | Team structure, roles and requirements |
| 57-58 | Resources and budget by robot |
| 59-61 | Publicity targets, calendar and merchandise |
| 61-64 | Sponsorship targets, timeline and sponsor benefits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
