# Coaxial Mecanum Balancing Infantry Report, Xi'an Jiaotong-Liverpool University, 2022

<!-- source: https://bbs.robomaster.com/article/9091 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Mechanical design of a 21 kg balancing infantry that strafes on four coaxial mecanum wheels, with suspension, frame, gimbal and known faults. -->

Mechanical open-source report from Xi'an Jiaotong-Liverpool University on a 2022 balancing infantry with four mecanum wheels on one axis, so it can strafe while balancing. It relies on 2022 armor and field rules, so check current ones. It has no control algorithm or code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/17/145002r5l6lqfhn9054rjd.attach/%E5%85%B1%E8%BD%B4%E9%BA%A6%E8%BD%AE%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A-%E8%A5%BF%E4%BA%A4%E5%88%A9%E7%89%A9%E6%B5%A6%E5%A4%A7%E5%AD%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/9091) · 19 pages · Xi'an Jiaotong-Liverpool University · 2022

## Key points

- Why mecanum: two-wheel balancers cannot strafe. Sideways motion keeps the unarmored sides useful against flanking and makes driving feel like a normal infantry. The team also rates it cheaper and easier to control than a wheel-legged robot.
- Listed specs: 21 kg, 595 x 440 x 495 mm, center of mass 180 mm high, 3.9 m/s forward, 3.2 m/s sideways, climbs 15 degrees forward and 14 degrees sideways, up to 25 rounds/s.
- Wheel order matters: ABAB creates a turning moment when strafing, so the chassis rotates. ABBA cancels it and is the layout to use.
- Each wheel has its own 3508 motor through a coupling. One wheel unit is about 130 mm wide, so four take about 520 mm of the 600 mm limit, leaving about 80 mm for gaps and side guards.
- Suspension: a parallel double-crank linkage joins the two wheels on each side. With the center of mass in the middle, all four wheels stay on the ground with equal load. Independent suspension was rejected because uneven load makes balancing harder to tune.
- The test chassis showed that single-sided wheel support bends the motor plate and splays the wheels outward. An X-shaped brace locked to the 3508 gearbox cut deflection and stress in finite element analysis.
- The RMUL version has no springs. The RMUC version adds vertical spring travel at each wheel: inner and outer frames joined by steel shafts, springs (1.3-13-40) and silicone pads. Two linear bearings in series reduce sliding drag from off-axis load.
- The frame is aluminum square tube and plate stock with screws and rivets, no welding or custom machined parts. Tubes at the high-stress beam joints are filled with 3D-printed inserts wrapped in carbon fiber plate.
- Admitted faults: rivet errors add up so parts need forcing into line, assembly order is strict and repair is slow, suspension travel is short with too little damping, ramp jumps or steps may break it, and the robot is heavier than it needs to be.
- Gimbal: a side-mounted feeder wheel saves about 20 mm of length and straightens the ammo path. Two U-groove bearings center each projectile before the friction wheels. Design targets were 250 rounds, 30 m/s muzzle speed and 100% hits on small armor at 5 m.
- Optional double-barrel module: two speed-measuring units slide on a rail, driven by a 2006 motor through a self-locking linkage that stops muzzle wobble. A hard stop on the short link gives a calibration point.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Goals, core specs, size and center of mass drawings |
| 6-7 | Four-wheel layout and ABBA wheel order |
| 7-8 | Self-adapting linkage suspension |
| 8-10 | Wheel unit, X brace, motor guards |
| 10-11 | Sprung wheel unit for RMUC |
| 12-14 | Frame, space layout, stress analysis, tube inserts |
| 15 | Rescue handle, known problems and planned fixes |
| 16-18 | Gimbal, shooter, feeder wheel, centering bearings |
| 19 | Double-barrel switching module |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
