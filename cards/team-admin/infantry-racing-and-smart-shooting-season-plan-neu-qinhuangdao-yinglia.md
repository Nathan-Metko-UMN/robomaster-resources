# Infantry Racing and Smart Shooting Season Plan, NEU Qinhuangdao Yinglian sudo, 2022

<!-- source: https://bbs.robomaster.com/article/8753 -->
<!-- section: team-admin/season-plans -->
<!-- about: Short 2022 plan for a single-robot infantry event, covering wheel choice, suspension, shooter, electronics, vision and testing. -->

A short 2022 season plan by the Yinglian sudo team (Northeastern University at Qinhuangdao) for the single-robot infantry event: racing, ramp jumps and power rune shooting. Dated December 2021, it lists plans and expected gains, not test results. The budget table is mostly blank.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/175754eynxn5yjsaomm579.attach/%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%88%86%E6%A0%A1%E8%8B%B1%E8%81%94sudo%E6%88%98%E9%98%9F%E6%AD%A5%E5%85%B5%E7%AB%9E%E9%80%9F%E4%B8%8E%E6%99%BA%E8%83%BD%E5%B0%84%E5%87%BB%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8753) · 18 pages · Yinglian sudo, Northeastern University at Qinhuangdao · 2022

## Key points

- Rule reading: the main 2022 change is a rotating, uneven platform for activating the power rune. The team concludes that accurate shooting now also depends on stable spinning in place and on good suspension.
- Speed plan: better supercapacitor use, less weight and more efficient wheels. The target is about 18 kg for a mecanum infantry built with all-fiberglass plates.
- Wheel choice: the team puts mecanum efficiency at 0.7 at best, against 1 for swerve. Steering power now counts toward the chassis limit, so it rejects four 6020-steered swerve modules and considers better mecanum, or one steered wheel with a 2006 motor plus omni wheels.
- Suspension: softer dampers with an adaptive air-cylinder layout are planned for the rotating platform. The team expects this to beat fully independent suspension but says testing is still needed.
- Ramp jump strength: clamp-style couplings based on Shanghai Jiao Tong University's open-source design keep bending loads off the motor shafts. The aluminum frame is riveted to plates on both sides to save weight and prevent cracks.
- Shooter: locating pins and bosses will be added to the CNC barrel mount so that careless assembly costs less accuracy. Gear behavior in the 2006 gearbox limits feed angle precision, so a photogate with a scaled feeder fork and a single-shot stop is considered.
- Electronics: DJI Type A board (STM32F427IIH6), supercapacitor power module, and custom boards for slip ring adapter, power distribution and capacitor balancing. Listed risks are current sensing delay, balancing board heat and thin slip ring traces.
- Firmware was still bare-metal with interrupts. The team admits that too few people and limited skills kept it off an operating system for two seasons, and plans to switch this season.
- Vision: Jetson TX2 with a RealSense D435i. YOLOv5 finds armor plates, and a modified YOLOv5 plus SVM is considered for the power rune. A classical OpenCV version with CUDA is the backup if the learned models fail on site.
- Tests: retired robots are split into chassis, gimbal and shooter rigs. Plans include loaded chassis runs, a gimbal on a shaking platform, and long feed runs to measure jam rate and muzzle speed variation. Recorded, noise-added and GAN-made video covers time away from the robots.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Rule analysis for the 2022 infantry event |
| 5-6 | Mechanical plan: wheels, suspension, frame, shooter |
| 6-8 | Electronics: block diagram, boards and their risks |
| 8-9 | Controller, onboard computer, wiring and firmware plan |
| 10 | Vision algorithms and test plans |
| 11 | Schedule: first infantry tested by Dec 26, second tuned in February |
| 12-15 | Roles, recruiting, training and team activities |
| 16 | Budget: 3000 for version one, 6000 for the version two chassis, 15000 for mechanical parts; other rows blank |
| 17 | Open-source robots and papers used as references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
