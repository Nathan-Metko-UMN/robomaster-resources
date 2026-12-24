# DJI RoboMaster M3508 Motor: RC Transmitter Mixing Tutorial for Mecanum Chassis, V1.0 (Oct 2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809954 -->
<!-- section: embedded/chassis-control -->
<!-- about: DJI guide to driving an M3508/C620 mecanum chassis directly from a FrSky X9D Plus transmitter, with wiring notes and the four-channel mixing formulas. -->

Short official DJI guide, dated October 2017, to driving a four-motor mecanum wheel chassis straight from a hobby RC transmitter, with no main controller. It uses M3508 motors, C620 ESCs and a FrSky Taranis X9D Plus. It is old, so check current manuals and rules before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bb41182e796649458df800c8899fa8b01760804569471/RoboMaster%20M3508%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E6%B7%B7%E6%8E%A7%E6%95%99%E7%A8%8BV1.0.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809954) · 6 pages · DJI RoboMaster (official)

## Key points

- Wiring: the PWM ports of the four C620 ESCs go to receiver channels CH1 to CH4 in order. Match the motor numbering and the mecanum wheel orientation to the diagram on page 2, or the mix will not work.
- The C620 PWM port has no BEC (it does not output power), so the receiver needs its own supply.
- Sign convention: looking at the M3508 shaft, counterclockwise is positive. Stick forward and stick right are positive. The guide assumes each motor drives its wheel directly.
- Mix by physical stick: CH1 = Thr + Rud + Ail; CH2 = -Thr + Rud + Ail; CH3 = Thr + Rud - Ail; CH4 = -Thr + Rud - Ail. Thr drives forward and back, Ail strafes, Rud rotates. All weights are 100 or -100.
- Naming trap: the example assigns the physical Ele stick to the Thr input and the reverse, to show how to switch between Mode 1 and Mode 2 style layouts. The mixer screens therefore show Ele where the stick formula says Thr.
- On the X9D Plus, stick-to-input assignment is on menu page 5 and the mixer is on menu page 6. Each channel takes three added lines: Ele, Rud and Ail.
- Last steps: set the C620 to forward/reverse mode using its own manual, then calibrate the ESCs to the transmitter's stick range before powering the chassis. Basic motor and ESC operation is not explained.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Wiring, motor numbering, wheel orientation and rotation sign |
| 3 | Stick diagram and motor direction for each movement |
| 4 | Input assignment screen and mixing formulas |
| 5 | Mixer screens, stick-based formulas, ESC mode and calibration |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
