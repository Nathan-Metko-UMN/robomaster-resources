# DJI RoboMaster Snail 2305 brushless motor: user manual V1.0 (October 2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811032 -->
<!-- section: parts/motors -->
<!-- about: DJI manual for the Snail 2305 friction wheel motor, with mounting drawing, C615 performance curves and motor constants. -->

DJI's 4-page user manual for the Snail 2305, a small sensorless outrunner sold for robot shooters (friction wheels) and multirotors. It gives mounting dimensions, a performance chart with the C615 ESC, and the electrical constants. Dated 2019, so check current rules and stock before designing around it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/9f5037c7d87747f4954e83cbef1f06801760867122299/RoboMaster%20Snail%202305%20%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811032) · 4 pages · DJI RoboMaster (manufacturer)

## Key points

- Ratings: 24 V DC nominal, 21,000 rpm no-load speed, 0.4 A no-load current, 875 rpm/V speed constant and 7 pole pairs.
- Size and mass: 29 mm outer diameter, 28.2 mm total height, 2.95 mm output shaft, 27.8 g without wires. The stator is 23 x 5 mm.
- Constants for modeling: torque 10.9 mN·m/A, back-EMF 0.0012 V/rpm, phase resistance 181.5 mΩ, phase inductance 25.9 μH, rotor inertia 1.84 kg·mm², mechanical time constant 150 ms.
- The motor has no position sensor. DJI aims it at direct-drive loads that need high speed and little torque, and names robot shooters and multirotors as uses.
- The performance chart plots efficiency, speed, output power and ESC input current against torque with a C615 ESC. The curves are theoretical values at 24 V and 25 °C, so test your own setup.
- Mounting: the drawing shows hole patterns for both ends of the motor, with M3 and M2 threads. The box includes six M3x5 and six M3x6 screws; choose the length from your mount thickness and the thread depth.
- Avoid long stalls if your ESC has no protection, because they can damage the motor. It also gets hot at high power, so limit run time to suit the air temperature and cooling.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes, introduction and box contents |
| 3 | Mounting hole drawing and performance curves with the C615 ESC |
| 4 | Table of dimensions and electrical constants |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
