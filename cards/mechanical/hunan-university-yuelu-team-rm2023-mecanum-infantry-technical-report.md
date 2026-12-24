# Hunan University Yuelu Team: RM2023 Mecanum Infantry Technical Report

<!-- source: https://bbs.robomaster.com/article/9424 -->
<!-- section: mechanical/infantry -->
<!-- about: Hunan University's 2023 mecanum infantry report: chassis, gimbal, supercapacitor board, firmware layers, and shooter tests reaching 97% hits at 5 m. -->

Technical report by Hunan University's Yuelu team on its RMUC 2023 mecanum infantry, dated July 2023. It covers mechanics, supercapacitor board, firmware, auto-aim and shooter tests. Robot limits follow 2023 rules, so check the current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/09/115625wdd2vdbvvc6vf278.attach/湖南大学%2B跃鹿战队%2B步兵机器人技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9424) · 31 pages · Yuelu team, Hunan University · 2023

## Key points

- The goal was reliability, not novelty: mecanum wheels, independent suspension, ammo fed directly in the gimbal. It weighs 15.6 kg and measures 510 x 444 x 470 mm. Targets: 25 rounds/s without jams, pitch -25 to +35 degrees, 1.6 m/s peak speed, 1.2 r/s spin, ramp jumps at 60 W. The magazine holds 260.
- Shooter tests ended above 97% hits on a small armor plate at 5 m (target 95%). M3508 friction wheels without gearboxes replaced Snail motors, whose speed drop under fire could not be cured with a voltage regulator.
- Three changes cut spread: merging the speed-monitor mount and projectile guide into one part, tuning the U-bearing spacing, and cutting away the guide wall after the bearings so the projectile touches nothing after the friction wheels. The last one gave a large gain.
- Friction motor mounting accuracy, motor plate thickness, guide mounting accuracy and the speed at which projectiles are pushed in also changed accuracy.
- The referee speed monitor is held by a machined aluminum part through its side holes. The copper nuts on its underside had worked loose after impacts, which hurt alignment with the barrel axis.
- Suspension is single-sided, with thrust bearings to stop the wheels from splaying outward. The damper angle moves toward 90 degrees as it compresses: soft on small bumps, stiffer for ramp jumps and steps.
- Chassis details: a row of guide wheels underneath stops it hanging up on steps, front guide wheels ease ramp landings, and the battery sits at the rear so the robot does not tip forward on landing.
- The supercapacitor bank is nine 60 F / 2.7 V cells in series (1968 J), charged by a BQ24640 under an STM32F334. It connects directly to the chassis: simple and good for braking recovery, but voltage sags as it drains and motors may weaken.
- Capacitor voltage first read high because the ADC math assumed 3.3 V while the real supply was 3.27 to 3.28 V. Correcting that factor and adding a digital filter brought readings within about 0.02 V.
- Firmware moved from Keil to VS Code with a Makefile and arm-none-eabi-gcc. It has three layers (BSP, Module, APP), and a macro switches between one-board and two-board robots.
- Auto-aim uses an end-to-end neural network that outputs the four armor corners plus number and color, then PnP. A classical detector with the same interface remains for weaker computers.
- Failures admitted after the 2023 southern regional: the outer frame (2 mm fiberglass and heavily cut-out aluminum tube) bent under repeated collisions, and the lightened chassis rails deformed from ramp landings.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Goals, target functions and core parameters |
| 6-11 | Gimbal: ammo box, speed monitor mount, electronics bay, yoke |
| 12-16 | Chassis: frame, suspension, layout, guide wheels |
| 17-19 | Supercapacitor board: design, test data, part choices |
| 19 | 19 V mini PC power supply |
| 20-22 | Firmware framework and program flow |
| 23 | Armor detection and aiming |
| 24-27 | Shooter accuracy tests and design iterations |
| 29 | References to other teams' open-source designs |
| 30 | Post-season review and structural failures |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
