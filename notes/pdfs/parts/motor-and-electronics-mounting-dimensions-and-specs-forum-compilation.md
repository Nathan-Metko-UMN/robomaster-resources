# Motor and electronics mounting dimensions and specs, forum compilation, Nov 2017

<!-- source: https://bbs.robomaster.com/article/3670 -->
<!-- section: parts/motors -->
<!-- about: Mounting drawings and spec tables for 2017-era RoboMaster motors, ESCs, mecanum wheel, battery holder, UWB modules and controller board. -->

A forum user's 22-page compilation of excerpts from DJI RoboMaster manuals: mounting drawings and spec tables for motors, ESCs, mecanum wheel, battery holder, UWB positioning and controller board. Posted November 2017 and old: check current part manuals and rules before using any of these parts.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201711/05/220500gi08jfi2qmfj6lui.attach/RM.pdf) · [Forum post](https://bbs.robomaster.com/article/3670) · 22 pages · 2018

## Key points

- Screw length is the main trap: overlong mounting screws can hit the rotor, windings or gearbox. Thread depths: 6623 M4 x 4 mm, 6025 M4 x 3 mm, RM35 M4 x 6 mm, 3510 M4 x 10 mm, 2312E M3 x 3.8 mm, 2312 M3 x 3 mm, E1200 motor M3 x 6 mm.
- M3508 gearmotor: 365 g, 42 mm diameter, 98.4 mm long, 24 V, 2.8 N·m maximum continuous torque at up to 469 rpm. It mounts on four M4 holes, 10 mm deep, on a 35 mm circle; the 10 mm D-shaft has an M5 end thread.
- 3510 gearmotor: same 42 mm diameter, 35 mm bolt circle and 10 mm shaft as the M3508. The body is 56 mm long with 3.7:1 or 5.2:1 gearing and 67 mm with 19:1 or 27:1. The bracket for its 820R ESC takes two M3 bolts, offset 70 mm lengthwise and 13 mm across.
- The 3510 curves are for the bare motor without gearbox at 24 V: 9600 rpm no-load, 404.69 W peak output, 2.48 N·m stall at 122.62 A. The ESC holds real current below about 20 A, so the stall figures are not reachable.
- Gimbal motors: the 6623 (24 V) gives 2 N·m stall torque at 5.3 A, 600 rpm no-load, 605 g. The 6025 (12 V) gives 0.7 N·m at 3 A, 450 rpm, 600 g. Both use three M4 holes on a 40 mm circle.
- Mecanum wheel: 152.5 mm diameter, 45 mm wide, 353 g, 16 rubber rollers at 45 degrees on a welded sheet-metal hub. The hub is 28 mm thick with six holes of about 5 mm on a 45 mm circle.
- Battery holder: 85 g, XT60 output, 20 A maximum continuous current. It bolts on with M3 screws from two sides, on 75 x 22 mm or 45 x 22 mm patterns; threads are 6 mm deep.
- UWB positioning: ±10 cm accuracy (±30 cm with typical obstruction), 50 Hz output, 80 ms delay, 40 m range. Mount the tag level, facing robot-forward, at least 20 cm from motors, magnetic parts and radios.
- The UWB tag's screw size is inconsistent in the source: the drawing says M2.5, the warning text says M3, both 4 mm deep. Measure the part before ordering screws.
- Friction wheel motor 2312E: 800 rpm/V, 56 g, M6 threaded shaft, clockwise and counterclockwise versions. The plain 2312 is 960 rpm/V and 60 g. The 420S ESC takes 2S to 4S LiPo, 20 A continuous, 30 A for 3 s.
- The controller board is an STM32F427 design with MPU6500 and IST8310 sensors. A 21-item table covers its connectors and other features, including CAN1, CAN2, DBUS, PWM and XT30 power. It has three mounting holes for M3 or M3.5 screws, but no outline or hole spacing is given.

## Where to look

| Pages | Topic |
|---|---|
| 1 | DR16 remote receiver specs |
| 2-3 | 6623 gimbal motor specs and drawing |
| 3-4 | M3508 gearmotor size, specs and drawing |
| 5-6 | Mecanum wheel and roller dimensions |
| 7 | Battery holder drawing and mounting holes |
| 8-10 | UWB positioning base station and tag, mounting rules, specs |
| 11-12 | RM35 chassis motor drawing and curves |
| 13 | 6025 gimbal motor drawing and specs |
| 14-15 | 3510 gearmotor drawing and performance curves |
| 16 | 820R ESC and its mounting bracket |
| 17 | 2312E friction wheel motor |
| 18 | E1200 drone propulsion set |
| 19-20 | 2312 motor and 420S ESC |
| 20-22 | Controller board connector map and table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
