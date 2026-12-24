# University of South China MA Team: RoboMaster 2019 Robot Design Report (V1.0)

<!-- source: https://bbs.robomaster.com/article/5671 -->
<!-- section: mechanical/infantry -->
<!-- about: 2019 design report covering infantry shooter jam fixes, suspension axle FEA, sentry quick mounting, basic armor detection and a supercapacitor board. -->

Design report by the MA Team of the University of South China for the 2019 season, dated February 2019. It centers on the infantry, with shorter parts on the sentry, engineer, vision and a supercapacitor board. It is old: its priorities follow 2019 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/18/130238eoniowcoe3io47zw.attach/RM2019%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A%E2%80%94%E2%80%94%E5%8D%97%E5%8D%8E%E5%A4%A7%E5%AD%A6ma%E6%88%98%E9%98%9Fv1.0.pdf) · [Forum post](https://bbs.robomaster.com/article/5671) · 62 pages · MA Team, University of South China · 2019

## Key points

- Shooter rework: the team dropped its gravity-drop feed, which limited fire rate, for a tangential feed that keeps projectiles and barrel in one plane. It tested the feeder wheel at 10, 20, 30 and 35 rpm with friction wheels at 10,000 rpm, using 500 17 mm projectiles.
- Jam fix: loosely piled projectiles jammed at the outlet when the feeder wheel ran fast or sat still for long. A 3D-printed press wheel set 1-2 mm above the projectile pushes the stacked ones away.
- Magazine fix: when aiming down with few projectiles left, they did not reach the feeder wheel. The team sloped the right and front walls; tests called for at least 30 degrees, and it chose 30 to keep capacity.
- Feeder motor fix: the motor hung below the plate and hit the bottom when aiming up. It was flipped into a printed housing on the magazine wall, with a printed feeder wheel held in line by two bearings.
- Accuracy limit: at 35 rpm and above, shots at targets beyond 2 m strayed noticeably. The team blamed the lack of motor feedback and changed the barrel's inner roughness with a resin-printed barrel; the text gives no spread data.
- Suspension wheel axle: 6061 aluminum, quoted at 60 yuan each, which the team says is 3 to 4 times cheaper than carbon steel. The report lists each turning, grinding, drilling and wire-cutting step with its tolerance grade.
- Axle FEA: a 17 kg infantry landing a ramp jump is assumed to see 800 N in total, or 200 N per wheel. Peak stress was 5.53 MPa; cutting 3 mm off the smaller diameters raised it to 7.67 MPa, with 0.0119 mm displacement.
- Sentry handling: last year's rigid mount took two people with bolts to put on the rail. The new one uses toggle clamps, and the chosen version B separates the magazine from the gimbal, linked by water pipe and printed parts, for more ammo and easier loading.
- Armor detection: classic OpenCV with HSV conversion, inRange, 5x5 dilation and light-bar pairing by angle, height and length. It ran at 20-25 FPS on a Windows 10 PC. Floor reflections enlarged the detected area and caused false aim.
- Supercapacitor board: a controlled synchronous buck, a switch and a controlled boost stage. An STM32 measures chassis power and decides when to connect the capacitors.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Robot priorities and performance targets |
| 10-15 | Infantry hardware and control logic |
| 16-18 | Infantry suspension requirements and wheel axle |
| 19-23 | Axle material, machining steps and cost |
| 23-29 | Finite element analysis and weight reduction |
| 30-34 | Vision flow and reflection problem |
| 35-39 | Sentry mounting and magazine redesign |
| 40-47 | Armor detection steps and frame rate |
| 48-53 | Infantry shooter tests, faults and fixes |
| 53 | Sensor choices |
| 54-60 | Supercapacitor power board |
| 61 | Exterior design and materials |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
