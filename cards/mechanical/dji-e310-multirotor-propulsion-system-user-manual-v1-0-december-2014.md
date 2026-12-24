# DJI E310 multirotor propulsion system user manual, V1.0 (December 2014)

<!-- source: https://bbs.robomaster.com/article/811046 -->
<!-- section: mechanical/drone -->
<!-- about: DJI's 2014 manual for the E310 drone motor, ESC and propeller kit, with thrust, current limits, wiring, mounting and fault codes. -->

DJI's short manual for the E310 motor, 420S ESC and propeller kit, made for multirotors of about 1 to 2.5 kg such as the F450 and F550. It dates from 2014 and is not a RoboMaster document, so check any drone built on it against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4df7ea5bed5345b3a2ea4bf1123f2dbf1760863612818/DJI%20E310%E5%A4%9A%E6%97%8B%E7%BF%BC%E5%8A%A8%E5%8A%9B%E7%B3%BB%E7%BB%9F%20%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/article/811046) · 7 pages · DJI

## Key points

- Maximum thrust is 800 g per axis at 12 V at sea level. DJI recommends a takeoff weight of 350 g per axis on 3S LiPo or 400 g per axis on 4S, so roughly 1.4 to 1.6 kg for a quad and 2.1 to 2.4 kg for a hex. 3S is the recommended battery.
- ESC limits: 20 A continuous, 30 A for 3 seconds, 17.4 V maximum, 2S to 4S LiPo, 30 to 450 Hz control signal. It weighs 43 g with cables and 30 g without.
- Motor: 23 x 12 mm stator, 960 rpm/V, 60 g. Propellers are 9.4 x 5.0 inch.
- Motor mounting uses four M3 holes at 16 mm and 19 mm spacing with only 3 mm of thread depth. A screw that is too long can press into the windings and ruin the motor.
- ESC wiring: the power lead is coaxial, with the red core positive and the shield negative, so strip it without cutting the red insulation. On the signal lead, orange is control, brown is ground and red is unused.
- On the supplied power distribution board, the inner ring of pads is VCC and the outer ring is GND. If a motor spins the wrong way, swap any two of its three wires.
- Black-cap propellers go on the clockwise motors, which have a small hole in the shaft; silver-cap ones go on the counterclockwise motors. They tighten by rotation, and threadlocker must not be used.
- The ESCs use sine-wave drive and respond faster than square-wave types, so flight controller gains need lowering. Example gains are given for the A2 controller on an F450.
- ESC firmware must match the motor model. Updates need the DJI updater and ESC assistant software; if the ESC is not detected, unplug other FTDI-based USB devices and power the ESC again.
- ESC lights: fast red means a system fault, so land at once. Alternating red and yellow means the power-on self-test failed. Fast yellow means the throttle was not at minimum at power-up, and slow yellow means no signal. Alternating yellow and green is normal: the ESC is identifying the motor.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and disclaimer |
| 3 | Overview, box contents, example gains |
| 4 | ESC wiring and propeller installation |
| 5 | Motor mounting dimensions, ESC ports |
| 6 | Firmware update steps, LED and beep codes |
| 7 | Specifications and compatible airframes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
