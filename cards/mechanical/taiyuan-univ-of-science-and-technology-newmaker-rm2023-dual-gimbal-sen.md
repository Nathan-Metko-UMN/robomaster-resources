# Taiyuan Univ. of Science and Technology NewMaker: RM2023 dual-gimbal sentry technical report

<!-- source: https://bbs.robomaster.com/article/9414 -->
<!-- section: mechanical/sentry -->
<!-- about: Technical report on a 2023 dual-gimbal omni wheel sentry, with three main yaw designs, a supercapacitor board, auto-aim, navigation and a log of 19 problems. -->

78-page technical report on NewMaker's 2023 University Championship sentry, covering mechanics, supercapacitor board, control, auto-aim and navigation over three robot versions. It dates from the first season of ground sentries, so check its limits (750 projectiles, 150 W) against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202308/30/181114fnk0vhzeh1ep5i7k.attach/%E3%80%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E5%A4%AA%E5%8E%9F%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6NewMaker%E6%88%98%E9%98%9F-RM2023%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E5%BC%80%E6%BA%90%E3%80%91.pdf) · [Forum post](https://bbs.robomaster.com/article/9414) · 78 pages · NewMaker, Taiyuan University of Science and Technology · 2023

## Key points

- Layout: a main yaw that turns 360° carries two small gimbals with about 120° of yaw each, so the robot can split or focus fire. It weighs 28.4 kg, measures 640 x 640 x 663 mm, and uses four 3508 drive motors, five GM6020s, bare 3508 friction wheels and 2006 feeders.
- Main yaw took three tries. A direct-drive GM6020 lost angle control under the gimbal plus 750 projectiles. A geared 3508 on a 120 mm turntable bearing wobbled from bearing play and wore badly. The finals version used a crossed roller bearing, a 200 mm flat needle bearing and four I-beams.
- Central ammo feed: a 12-tooth feeder wheel driven through a 39:16 outer gear moves projectiles to the center, and a separate printed part turns them 90° upward. The PLA feeder cracked under load; fixes were small aluminum inserts, a gentler slope and added bearings. The team says the path still needs work.
- Spread fixes: they replaced an 18 mm bore barrel with 17.5 mm, then turned a stepped aluminum barrel with a 19 mm front bore and 17.5 mm rear bore. After the first change, stationary shots at 6 m stayed within about two thirds of a small armor plate.
- Chassis: for the finals, the frame went from 20x40x1.5 mm aluminum tube to 20x20x1.2 mm aluminum square tube. Rebuilt omni wheels with fiberglass plates dropped from 0.64 to 0.4 kg each. Full 2 mm fiberglass guards added 0.5 kg but protected far better than plastic netting.
- RFID lesson: at the regional, failed RFID reads caused their base armor to open. They then kept electronics and referee modules away from the space above the reader and mounted it closer to the ground.
- Supercapacitor board: a bidirectional synchronous buck-boost converter with an STM32H743, UCC27211 drivers and INA240 current sensing. The bank is nine 2.7 V 60 F cells, 24.3 V and 1968 J in theory, 1860-1940 J measured, with BW6106 passive balancing.
- Auto-aim: light bar matching, PnP and SVM digit recognition on an Intel NUC11; digits fail in dim light. CRC-checked serial messages replaced simple header/tail frames and cut bad data. Keeping prediction off for 0.2 s after finding a target stopped the gimbal from overshooting and losing it.
- Navigation: Livox Mid-360 with FAST-LIO2 mapping and ROS move_base. They fixed a TF tree name mismatch, enlarged the inflation radius and swapped the TEB local planner for A*. The team admits navigation did not work fully at the national finals.
- Admitted mistakes: the first robot was finished just before the provincial event, exceeded the power limit and was replaced by a spinning-only chassis. The second was overweight at inspection, so parts were removed on site. They blame poor time planning and too little testing.

## Where to look

| Pages | Topic |
|---|---|
| 8 | Core robot parameters |
| 9-11 | Dual gimbal and ammo path |
| 12-14 | Central feeder wheel design |
| 15-19 | Chassis frame, battery holder, omni wheels, suspension |
| 19-22 | Three main yaw versions |
| 23-26 | Guards, machining choices, stress analysis |
| 27-40 | Main controller and supercapacitor board |
| 41-48 | Firmware structure, control and wiring |
| 49-56 | Armor detection and auto-aim |
| 57-60 | SLAM and navigation |
| 60-62 | Radar station support module |
| 63-64 | Tests and version history |
| 65-71 | Table of 19 problems and fixes |
| 73-75 | Season review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
