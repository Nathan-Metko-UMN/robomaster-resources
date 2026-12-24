# Spring-launched dart system with guided and unguided darts, NUAA Changkong Yufeng, RM2022

<!-- source: https://bbs.robomaster.com/article/9248 -->
<!-- section: mechanical/dart -->
<!-- about: NUAA's RM2022 report on a spring-powered dart launcher with guided and unguided darts, including simulation, electronics, testing, costs and lessons. -->

Report by Nanjing University of Aeronautics and Astronautics (NUAA) on the dart launcher and darts that it shared under the RM2022 technical breakthrough award. Covers mechanics, aerodynamics, electronics, code, tests and budget. It relies on 2022 dart rules, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202301/04/160506bhn2jtanotont9kj.attach/RM2022%20%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%20%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%20%E5%B9%B4%E5%BA%A6%E6%8A%80%E6%9C%AF%E7%AA%81%E7%A0%B4%E5%A5%96%20%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%20%E7%BB%8F%E9%AA%8C%E5%88%86%E4%BA%AB.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/9248) · 48 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2022

## Key points

- The team rejected friction wheels because the launch shock and size limits do not suit a guided dart with wide wings. It built an extension-spring launcher instead, accepting more complex energy storage and loading.
- Launcher: about 15 kg, 930 x 276 x 810 mm, fixed 35 degree pitch, +/-15 degree yaw, up to 2 darts in 15 s. Range is set only by launch speed, since an adjustable pitch would add another error source.
- Springs pull the slide through four stages of moving pulleys, which shortens spring travel and smooths acceleration. Two M3508 motors with a timing belt cock it; an M2006 and lead screw move the trigger to tune the stroke.
- The first springs had too much initial tension and fired too fast, so softer ones replaced them. Two tension sensors now measure preload. High-speed video of launches and measured landing distances were used to correct the friction and drag values in the model, so range can be set by calculation.
- The slide must stop from nearly 20 m/s. Oil dampers were too harsh and the first spring arrester was too heavy; the final version uses MGN9 blocks, TPU prints and nylon rope.
- Sideways loading with a drop onto the rail caused uncontrolled bounces. The replacement stores darts on an upper rail and lowers them with a parallelogram linkage; the team calls it very stable in tests, though its review also notes low reload reliability in May.
- Guided dart: 180 g, 243 x 143 x 143 mm, X-shaped wings, control surfaces at the tail. A canard layout was dropped because the front fins hit the ground first and broke. Carbon fiber wings run through the TPU body to carry impact.
- Guided dart electronics: STM32F401, MPU6050, 333 Hz micro servos, and an OpenMV-style STM32H750 with OV7725 camera finding the guide light by color at about 60 FPS. Salvaged chips and batteries kept cost down.
- A 2D simulation puts the landing point about 6 m apart between -10 and +10 degrees angle of attack. That assumes lift acts for the whole flight, so terminal guidance alone may not have enough authority.
- The unguided dart keeps only small cut-out wings and gets larger tail fins, because assembly error in big wings gave random lift and spread. With carbon fiber wings, four darts lasted a month of testing.
- Result: at the regional over half the darts landed on the outpost, but only three hits were registered. Transport had shifted the calibration, which was redone on site. Guided hits were still unsolved, with sensor, mechanics and control integration as the gap.
- Two students built it in a year, on separate campuses during lockdowns, which slowed iteration. Listed costs are 4,950 for the launcher and 3,050 for the darts (presumably yuan).

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | 2022 rule changes and error sources |
| 5-8 | Dart stability and control theory |
| 9 | Spring launcher versus friction wheels |
| 10-13 | Launcher parameters, slide, springs and pulleys |
| 13-16 | Cocking, trigger, anti-twist fix and slide arrester |
| 16-18 | Loading system and material choice |
| 18-19 | Base, yaw axis and folding |
| 20-24 | Guided dart parameters, aerodynamics and CFD |
| 24-28 | Dart structure and design iterations |
| 28-31 | MATLAB trajectory simulation |
| 32 | Unguided dart |
| 33-37 | Launcher and dart electronics |
| 38-41 | Launcher and guided dart software |
| 41-42 | Test and calibration method |
| 43-44 | Schedule and staffing review |
| 45-46 | Budget and reference books |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
