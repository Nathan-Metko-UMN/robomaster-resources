# Changkong Yufeng (NUAA) RM2022 dart system: spring launcher, guided and unguided darts

<!-- source: https://bbs.robomaster.com/wiki/4571/9124 -->
<!-- section: mechanical/dart -->
<!-- about: 2022 NUAA dart system report covering a spring and pulley launcher, automatic loading, guided and unguided darts, electronics, simulation, calibration and costs. -->

Open-source design report from Changkong Yufeng, the team of Nanjing University of Aeronautics and Astronautics, on its 2022 dart launcher and two dart types, built from scratch by two students. It relies on 2022 dart limits (250x150x150 mm, 0.22 kg, no launch speed cap), so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/06/115925zk86imv1livu8v0v.attach/2022%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%E6%88%98%E9%98%9F%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/9124) · 49 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2022

## Key points

- Launch method: the team rejected friction wheels because the impact disturbs sensors and the wheels limit wing span. It built an extension-spring launcher with a four-stage moving pulley system, which shortens spring travel and lowers peak acceleration, at the cost of harder cocking and loading.
- Launcher data: 15 kg, 930x276x810 mm, fixed 35 degree pitch, yaw +/-15 degrees, 2 darts per 15 s. Range is set only by launch speed, through a lead screw that moves the trigger; adjustable pitch was judged an extra source of error under recoil.
- Cocking and release: two M3508 motors pull the slide back by timing belt, an M2006 sets the trigger position and a servo releases it. Two tension sensors check spring force. Servo pull twisted the rail enough to block release, until a spacer passed the torque into the aluminum square tube.
- Slide braking: the slide must stop from nearly 20 m/s in a short distance. Oil dampers hit too hard and the first spring arrester was too heavy; the final version uses an MGN9 rail block, a TPU print and nylon rope.
- Loading: the first sideways magazine dropped darts onto the rail, where they bounced and sometimes could not be fired. The replacement stores darts lengthwise on an upper rail and lowers each one with a parallelogram lift. A gravity-driven flap holds the dart until the lift meets the lower rail.
- Guided dart: 180 g, 243x143x143 mm, flat-plate X wings and rear control fins. A canard layout was dropped because the front fins hit the ground first and broke. Wings run through the body so landing loads bypass the printed TPU shell; wood wings were later replaced by carbon fiber plate.
- Guided dart electronics: STM32F401 with MPU6050, 333 Hz 4.3 g servos (39 yuan each), and an OpenMV-type STM32H750 with OV7725 camera finding the guide light by color blob at up to 60 FPS in QQQVGA. Low exposure improved detection.
- Unguided dart: same modular body, but with small cut-out wings and a larger tail, because assembly error in big wings gave random lift and moved the landing point. Four darts with carbon fiber wings lasted a month of testing.
- Simulation: XFlow lift and drag data fed a MATLAB trajectory code. Changing angle of attack from -10 to +10 degrees moved the landing point by almost 6 m, but over the whole flight, so terminal guidance alone may not have enough authority.
- Calibration: measure spring tension and trigger position, film launch speed with a high-speed camera, then use landing distance to correct the simulated drag coefficient. A polynomial fit of landing point against spring tension and travel goes into the microcontroller for quick range changes.
- Match result: transport to the regional upset the calibration, which was corrected in the practice session. The team says over half of its darts struck the outpost, but only three hits were registered. Guided darts had not achieved a guided hit; sensor, mechanical and flight-control integration remained unsolved.
- Cost and schedule: about 4,950 yuan for the launcher and 3,050 yuan for darts, helped by salvaged chips and batteries and plywood parts. The team blames delays on split campuses, pandemic closures, coursework and weak early designs that needed many iterations.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | 2022 rule changes and sources of dart error |
| 5-8 | Dart stability and control theory |
| 9-10 | Friction wheel versus spring launch, launcher parameters |
| 11-16 | Slide, spring storage, trigger and slide braking |
| 16-19 | Loading system, two versions |
| 19-20 | Base, yaw drive and folding |
| 21-25 | Guided dart parameters and aerodynamics |
| 25-29 | Guided dart structure, wings, fins and iterations |
| 29-32 | MATLAB trajectory simulation |
| 33 | Unguided dart |
| 34-38 | Launcher and dart electronics |
| 39-42 | Launcher firmware and dart guidance software |
| 42-43 | Test and calibration method |
| 44-45 | Schedule and staffing review |
| 46 | Budget |
| 47 | Reference books |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
