# Xiangtan University PathFinder: Guided Dart Season Plan, 2022 Season (V1.12)

<!-- source: https://bbs.robomaster.com/article/8768 -->
<!-- section: mechanical/dart -->
<!-- about: Plan for a 200 g powered, camera-guided dart and spring launcher, with materials, circuits, motor speed sensing test, schedule and budget. -->

Season plan by the PathFinder team of Xiangtan University for a powered, camera-guided dart and its launcher, for the 2022 dart target event. Dated December 2021. It is mostly a plan, with few test results. Sizes and limits follow the rules of that season, so check them against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/30/133741p1aeo1oedfg5uin0.attach/%E6%B9%98%E6%BD%AD%E5%A4%A7%E5%AD%A6%20PathFinder%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E6%88%98%E9%98%9F%20%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%20V1.12-OP.pdf) · [Forum post](https://bbs.robomaster.com/article/8768) · 18 pages · PathFinder, Xiangtan University · 2022

## Key points

- Dart concept: 160 x 150 x 80 mm (length x span x height), 200 g with the trigger device, rear propeller, conventional layout with all-moving tail surfaces. Span was maximized for wing area.
- Power is a 2S lithium-ion pack, because the rules cap supply voltage at 8.4 V. They want the smallest usable capacity, to recharge to full voltage quickly and save weight.
- Main motor must stay under 20 mm in size so the tail can taper to a ratio of about 0.5 for low drag. It spins up at release and must reach set speed before the dart leaves the rail, to avoid reaction torque in the air.
- A spur gear servo drive was dropped: from an 18,000 RPM motor it needed at least three stages and did not fit the tail. The replacement is a gearmotor with a 0.5 module worm drive, which self-locks but is costly to machine and harder to calibrate.
- Body material is HP MJF PA12 nylon for strength and toughness. Its rough surface hurts airflow, so sanding or paint is planned, with smoother EOS PA2200 nylon as backup. Design targets are 150 G axial and 50 G side impact.
- The wing is hollow with several internal walls. These form channels, so a nozzle held at the wing tip can push trapped print powder out through the body.
- Launcher: springs or rubber bands stretched by a motor-driven screw, held by a servo hook. Spare RoboMaster 6623 motors drive pitch, yaw and the screw. Pogo pins carry charging, standby power and CAN, and pull apart at launch.
- Electronics: TPS56339 buck for 5 V, AMS1117 for 3.3 V, TP5100 charger with HY2213-BB3A balancing, and a self-made OpenMV on an STM32H743VIT6. All must fit two stacked 70 x 25 mm four-layer boards; the team lists lack of space as a risk.
- Tested result: a magnet on the motor tail shaft with a Hall sensor measured speed within 2% of a handheld optical tachometer. Fast glues such as 502 sheared off or ran into the motor and ruined it; roughen the shaft with a file or sandpaper first.
- Vision goal is 60 fps at 0 to 10 m, finding the green guide light plus the armor plate, then sending the target direction to the flight controller. Reading frames in a separate thread is meant to raise frame rate.
- Budget is about 10,000 yuan, including 2,400 for three 6623 motors, 2,000 for travel and 800 for MJF printing. The core crew is five people: aerodynamics and structure, flight control, hardware, vision, and launcher.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Rule analysis and flight phases |
| 5 | Dart size, weight, battery and layout |
| 6 | Body sections and worm drive choice |
| 7 | Materials, impact targets, launcher and charging hub |
| 8-10 | Circuits, chips, board list and risks |
| 10-11 | Vision method |
| 11-12 | Motor speed sensor test and glue lessons |
| 12-13 | Schedule from late 2021 to the regional |
| 13-14 | Team roles |
| 14-15 | Budget and funding |
| 15-17 | Books and rated papers on small aircraft |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
