# Dalian University of Technology Ling BUG Team: RM2020 Robot Design Report

<!-- source: https://bbs.robomaster.com/article/7169 -->
<!-- section: mechanical/dart -->
<!-- about: 2020 design report covering targets for all robots, a rubber-band dart launcher and its release fix, an FPGA-guided dart, FEA, and machining costs. -->

32-page design report by Dalian University of Technology's Ling BUG team, dated March 2020, for the 2020 season. It gives spec targets for every robot, then one worked example per topic; the dart and dart launcher get the most depth. Later seasons changed the rules, so recheck size, weight and dart limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202003/20/101504glql8cbgiqsq3vfc.attach/%E5%A4%A7%E8%BF%9E%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E5%87%8CBUG%E6%88%98%E9%98%9F%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/7169) · 32 pages · Ling BUG, Dalian University of Technology · 2020

## Key points

- Dart launcher: rubber-band drive with a 50 cm working stroke, modeled in Simulink. After measuring slider and drivetrain losses they chose 300 N/m bands. Targets: 16.5 m/s launch speed, 25 kg, pitch 25-45 degrees.
- Dart release failure: the servo linkage passed the torque calculation with a 1.5 safety factor but failed at random in tests. ANSYS (180 N cable pull) showed the steel cable denting the bare aluminum post, so friction grew with each shot.
- Release fix: a surface-hardened steel shaft replaced the aluminum post, and a flexible sleeve was added over the cable to spread wear. The team reports no release failures after that.
- Dart guidance: they wanted at least 60 FPS within a 150 g dart, which ruled out STM32F4, OpenMV4 and Raspberry Pi 4B on speed and TX2 on weight. They chose a 12 g ZYNQ FPGA board; all dart electronics stay under 90 g.
- Dart electronics: two IMX225 cameras, a bottom one for tracking during launch and a front one for the dive. Hough circle detection runs in the FPGA logic; a BMI088 IMU and PID handle attitude. No flight or hit-rate results are given.
- Shooter guide rail: the 3D-printed PLA version had an inaccurate bore, and its rough surface wore 17 mm projectiles, leaving white residue on the friction wheels that hurt accuracy. They moved to machined 6061 aluminum.
- Guide rail cost: 268.5 yuan by the small-batch route, 212 yuan by the large-batch route. Savings come from splitting rough and finish passes and only drilling the mounting holes, with no reaming.
- Suspension arm mounting plate: FEA with 1000 N per bearing load cut peak stress from 312.5 to 65.8 MPa and removed 4.6 g. The main gains came from moving the fixing holes off the bearing load path and adding relief holes.
- Fiberglass plate cutting: setting the tool position in CAD instead of by hand, and nesting small parts in gaps, raised plate use from 70% to 95% and cut cost from 535 to 400 yuan/m2. Outsourcing cost 720 yuan/m2.
- Cutter life: tuned milling settings (plunge 170, feed 50, units not stated; step-down 3.8 mm for 3 mm plate, 2.4 mm for 4 mm, 2.9 mm for 5 mm) took cutter life from 1.5 to 7 days and made cutting nearly 8 times faster.
- Infantry serviceability: a 24-wire slip ring has an adapter PCB and 24-pin plug at each end to simplify wiring. Swing arms, shock mounts and wheel-motor units swap as modules, and all shell screws are reached from outside.
- Infantry targets, not test results: 17 kg or less without the referee system, 250 projectiles, 15 shots/s, jam rate under 0.05%, 95% hits on a small armor plate at 5 m, and surviving a free fall of over 800 mm.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Overall needs and infantry targets |
| 6-7 | Hero targets |
| 7-8 | Engineer targets |
| 8-9 | Sentry and drone targets |
| 9-10 | Dart and dart launcher targets |
| 10-14 | Shooter guide rail: drawings, material change, machining routes and costs |
| 15-18 | FEA and optimization of the suspension arm mounting plate |
| 18-19 | Design for manufacturing: right-angle connectors, suspension plate split |
| 19-21 | Hero control wiring, logic and program flow diagrams |
| 21-24 | Dart launcher force model, Simulink and rubber band choice |
| 24-26 | Dart release failure analysis and fix |
| 26-28 | FPGA dart: controller comparison, parts, vision, attitude control |
| 29-30 | Fiberglass plate and aluminum tube costs, milling settings |
| 30-31 | Infantry shell design and photos |
| 32 | Infantry gimbal stabilization, maintenance, slip ring PCB |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
