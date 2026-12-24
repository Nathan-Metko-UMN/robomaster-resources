# Changkong Yufeng (NUAA) Infantry Technical Report, RM2021 Regional

<!-- source: https://bbs.robomaster.com/article/8354 -->
<!-- section: mechanical/infantry -->
<!-- about: NUAA's 2021 infantry report: a 17.2 kg mecanum robot with a barrel-less shooter, slip ring inside the yaw motor, classical auto-aim and frank test lessons. -->

Technical report on the lightweight mecanum infantry that NUAA's Changkong Yufeng team built for the 2021 regional. Covers mechanics, wiring, firmware, auto-aim and testing. It is a 2021 design: check speed, power and size limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202106/30/173127zx4uztqd4ozxqpuu.attach/%E5%8D%97%E8%88%AA%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%E6%AD%A5%E5%85%B5%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8354) · 31 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2021

## Key points

- The robot weighs 17.2 kg and measures 548 x 502 x 494 mm, with a listed center of gravity height of 213 (unit not given). Design targets were 17 kg without the referee system, 4 m/s forward speed and slopes above 20 degrees.
- The chassis frame is two carbon fiber tubes plus heavily cut-out carbon plate, with two hollow aluminum square tubes as extra support. A linkage-based adaptive suspension ties wheels together for sloped terrain. The shell is 1 mm carbon fiber plate.
- Barrel-less shooter: the first version bolted the speed-measuring module straight to a 3D-printed launcher part. Poor alignment let projectiles scrape the module's inner wall, and the hit rate was under 50%.
- A short aluminum locating tube helped, but results differed between robots because prints varied, and the resin yellowed near the projectile-charging light. The fix was one machined aluminum part with the tube built in, quoted at about 400-500 yuan and one week.
- Reported final accuracy on a stationary small armor plate at 5 m: about 98% with the robot still and about 95% while spinning. The friction wheels run on two M3508 motors with their gearboxes removed.
- Pitch drive changed from a timing belt, which was hard to tension and once stalled the motor, to a double-rocker linkage. To lower the gimbal, a 24-wire slip ring of 15.5 outer diameter (unit not given) now fits inside the GM6020 yaw motor. Each wire carries only 2 A, so several are paralleled.
- The gimbal frame is not fixed directly to the GM6020 yaw motor, so ramp jumps and collisions do not snap the head off. Guide wheels under the front armor plate help prevent rollovers at steps and soften landings.
- The supercapacitor bank stores 1800 J, works at 18-25 V and charges through a constant-power module. Firmware also limits chassis M3508 current using the referee system's power buffer value, to stay within the power limit even when motors stall.
- Firmware uses CubeMX, Keil and FreeRTOS with 8 tasks. The gimbal runs cascaded PID on Mahony-filter attitude; yaw skips the magnetometer because the field disturbs it. The IMU is temperature-controlled by PID to cut drift.
- Auto-aim is classical vision: color threshold, contour filtering, light bar pairing, then the plate nearest image center. Tracking a region of interest gives a claimed 220 fps. Range comes from light bar length instead of PnP to save computation.
- Lead and drop compensation combines target speed from frame differences, the robot's own motion and trajectory curves fitted to test data. The report also lists the serial packet format between the TX2 and the microcontroller.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Design targets, main features and match role |
| 5-6 | Measured parameters, sensors and motor list |
| 7-12 | Mechanical design: chassis, gimbal, shooter, yaw section view, shell |
| 13 | Launcher part: material, process and cost |
| 14-16 | Assembly, connectors and suspension arm stress analysis |
| 17 | Wiring topology, slip ring and connectors |
| 18-19 | Firmware functions, gimbal control and task structure |
| 20-21 | Auto-aim, ranging and lead calculation |
| 21-22 | Serial protocol between TX2 and microcontroller |
| 23-25 | Operator UI, bumper frame and anti-snag wheels |
| 26-28 | Test problems and fixes: belt, slip ring, shooter accuracy |
| 29 | Modular design for quick repair |
| 31 | Robot drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
