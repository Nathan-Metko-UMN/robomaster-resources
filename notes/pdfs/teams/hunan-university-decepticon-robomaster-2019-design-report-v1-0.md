# Hunan University Decepticon: RoboMaster 2019 Design Report (V1.0)

<!-- source: https://bbs.robomaster.com/article/5513 -->
<!-- section: teams/china-central -->
<!-- about: Hunan University's 2019 design report: chassis power tests, wireless PID tuning, armor detection, a drone gimbal bracket and an engineer pillar climber. -->

Technical-review design report by Hunan University's Decepticon team, January 2019, for the RoboMaster 2019 season. Most chapters work through one example from the infantry, drone or engineer. It relies on 2019 rules (rail sentry, 80 W infantry limit, pillar-climbing engineer) that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/21/162652huutl4rasy24uury.attach/%E6%B9%96%E5%8D%97%E5%A4%A7%E5%AD%A6%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5513) · 35 pages · Decepticon, Hunan University · 2019

## Key points

- Chassis power test on flat ground: at 1 m/s the infantry averaged 30 W but peaked near 70 W; at 1.5 m/s it averaged 45 W but peaked near 96 W, over the 80 W limit. Peaks came during speed changes, so average power is a poor safety check.
- Two fixes are proposed for the peaks: feed measured power back into chassis control to cut motor current, or let a supercapacitor supply the excess. Neither is shown tested in this report.
- Power sensing uses an INA226 chip. A Hall sensor times nominal battery voltage was rejected because voltage sags as the battery drains; separate ADC channels needed extra conditioning circuits. Live and peak values go to an OLED.
- A custom octagonal adapter board splits gimbal and chassis 24 V power so chassis power can be measured alone. It also carries the CAN connectors and tidies the wiring. The PCB layout is shown as a picture only.
- Wireless PID tuning: the team wrote its own MATLAB serial tool with a matching STM32 protocol, and used the existing VisualScope program for live plots. Reasons: repeated debugger hookups were slow, and wrong gains could send the robot out of control.
- Fault monitor code is printed. It flags remote control loss, and cuts motor power if a chassis motor passes 6000 rpm or gimbal PID output passes 6000 (position) or 8000 (speed). Check before reuse: the chassis test misses negative rpm, and the yaw branch tests the pitch speed output.
- Armor detection is classic OpenCV 3.4.0: red/green channel subtraction finds light bars and image gradients find the digit. Contours are then filtered by aspect ratio and angle (for example, within 20 degrees of vertical) and parallel bars paired. Only planar offsets were reaching embedded control so far.
- HSV threshold sweep on one image with 3 light bars: all 3 were usually kept, but among roughly 25 to 80 contours. Raising minimum hue to 110 or minimum saturation to 180 lost all of them, so shape filtering has to do most of the work.
- Drone gimbal: GM6020 (listed at 486 g, 899 yuan) was chosen over an MG995 servo (55 g, 36 yuan) because shooter vibration wears servo gears and the servo gives no feedback. An M2006 (258 yuan) drives the feeder wheel.
- The drone gimbal bracket is 3 mm aluminum, laser cut, bent into a U and rib welded. The text gives 0.01 mm maximum deflection, but the plot scale appears to reach tenths of a millimeter, so recheck it. The drawing says 2A01 alloy; the simulation used 2014 and left out the ribs.
- Engineer pillar climber went through four concepts. A rotary air cylinder was heavy and used much air; an M3508 joint weighed about the same and was hard to machine; a one-piece metal 3D-printed claw was heavy and costly.
- The final climber claw is built from aluminum plates joined by shafts with rubber rollers, turned by geared motors. The team says this saves weight while keeping strength. No climbing test results are given.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Requirements for each robot type, with some target numbers |
| 8-10 | Infantry system diagram, pin and peripheral list, program flow |
| 11-12 | Drone gimbal requirements and motor comparison |
| 13-14 | Gimbal bracket drawing, CAD and manufacturing steps |
| 14-17 | Adams motion simulation and SolidWorks stress analysis |
| 18-20 | Armor detection pipeline, RGB versus HSV |
| 20-25 | Wireless PID tuning tool and fault monitor code |
| 26-29 | HSV threshold sweep and light bar matching rules |
| 29-31 | Infantry chassis power measurement, adapter board, test results |
| 31-32 | Angle and current sensor selection |
| 32-34 | Engineer pillar-climbing mechanism, four versions |
| 35 | Engineer and infantry CAD renders |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
