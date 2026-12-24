# DJI E1200 Pro multirotor propulsion system: user manual V1.2 (August 2015)

<!-- source: https://bbs.robomaster.com/article/814503 -->
<!-- section: mechanical/drone -->
<!-- about: 2015 DJI manual for the E1200 Pro drone propulsion unit: thrust, motor and ESC specs, mounting, wiring, gain advice and fault codes. -->

DJI's short user manual for the E1200 Pro tuned propulsion system, a motor, ESC and 17-inch folding propeller unit for 7 to 15 kg multirotors. It is a 2015 product manual, not a RoboMaster document, so check the current drone rules before choosing it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/10b253fbf51648a594d37e8b836323df1760863941998/DJI%20E1200%E4%B8%93%E4%B8%9A%E7%89%88%E5%A4%9A%E6%97%8B%E7%BF%BC%E5%8A%A8%E5%8A%9B%E7%B3%BB%E7%BB%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/814503) · 7 pages · DJI

## Key points

- Thrust: up to 3900 g per axis at 25 V at sea level. DJI recommends a takeoff load of only 1200 to 1400 g per axis, so size the drone from that figure, not from peak thrust.
- Motor: 42 x 16 mm stator, 310 rpm/V, 205 g. Propeller: 17 x 6.0 inch folding carbon composite. One complete unit weighs 345 g and has 740 mm leads.
- ESC: built into the unit, sine-wave drive, 40 A continuous, 26 V maximum, 30 to 450 Hz signal. The recommended battery is 6S LiPo; the rated ambient range is -10 to 60 °C.
- Mounting: the unit clamps onto a 25 mm diameter carbon tube with two M3x14 screws, with its four wires routed through the tube. Match the CW and CCW marks to the correct arms and point the propeller straight up.
- Tuning: the sine-wave ESC responds faster than square-wave types, so lower the flight controller gains to suit. DJI's example (A2 controller, S900 frame, 8 kg, ESC firmware 1.5 or later): basic gain 90% pitch, 90% roll, 80% yaw; attitude gain 130% pitch, 130% roll; vertical 100%.
- ESC faults: fast red flashing means a system error, so land at once. Fast yellow means the throttle was not at minimum at power-up; slow yellow means no input signal; alternating red and yellow means the power-on self-test failed.
- Firmware updates need DJI's ESC Assistant software, a separately bought updater and 6S power. If the ESC is not detected, unplug other FTDI devices such as Arduino boards, then restart the software and re-power the ESC.
- Before each flight, check the alignment marks on the propeller screws and cover, which show loosening, and inspect the rubber motor dampers. Use threadlocker when refitting blades; they should be clamped but still turn freely.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety precautions |
| 3 | Contents of the box, gain settings, start of installation |
| 4 | Mounting on the arm, wiring, ESC Assistant setup |
| 5 | Firmware update, LED and beep codes, start of specifications |
| 6 | ESC, motor and propeller specifications, motor dimensions, refitting propellers |
| 7 | Screw alignment marks and motor damper installation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
