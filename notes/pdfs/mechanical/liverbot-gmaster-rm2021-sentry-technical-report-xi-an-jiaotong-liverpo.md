# Liverbot GMaster RM2021 Sentry Technical Report (Xi'an Jiaotong-Liverpool University)

<!-- source: https://bbs.robomaster.com/article/8554 -->
<!-- section: mechanical/sentry -->
<!-- about: GMaster's 2021 rail sentry report: side-drive chassis, jam and spread fixes, friction wheel power switching, delay-compensated auto-aim and USB serial link. -->

27-page report by the GMaster team on its 2021 sentry: mechanics, embedded control and vision, with faults found in testing and the fixes. It covers the old rail-mounted sentry on a straight track, so check current rules before reusing the chassis; the feed, shooter and software lessons carry over better.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/220221p183dzp35ghdbq55.attach/Liverbot%20GMaster%20-%20RM2021%20-%20%E5%93%A8%E5%85%B5%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8554) · 27 pages · GMaster, Xi'an Jiaotong-Liverpool University with University of Liverpool · 2021

## Key points

- The robot measures 595 x 403 x 521 mm and weighs 10.6 kg, including 2.63 kg of referee system. It comes apart in 30-35 s, pitches from -15 to 30 degrees and turns 360 degrees in yaw through a slip ring.
- One RM3508 drives a 55 Shore polyurethane-coated wheel against the side of the rail, and adjustable ball casters set the contact pressure. The team admits that one driven wheel with so many passive ones caused high friction and slow dodging; removing some passive wheels did not help much.
- Hollow 6061 aluminum square tube deformed over time, so the quick-release pin holes no longer lined up. Solid 6061 bar reduced this but added weight.
- A printed rib meant to prevent jams in the feeder kept breaking in PLA, resin and nylon, and its fragments caused jams. Small bearings fixed with silicone sealant replaced it and press the projectiles down toward the feed tube.
- Changing the split barrel to a one-piece 3D-printed part removed the misalignment that caused jams. A wire-and-bearing stop ahead of the friction wheels holds projectiles back until the feeder pushes, so the Snail 2305 wheels can reach speed first.
- The speed-measuring module tilted because only side screws held it, which widened the spread. A carbon fiber support plate underneath brought it back in line with the barrel.
- To let the referee system cut friction wheel power without an extra 24-to-12 V converter, they wired pin 4 (EN) of the LM25116MHX on the DJI Type A board to a divider fed by the Shoot output. It saved slip ring contacts and worked at inspection.
- The gimbal code keeps a circular queue of past gimbal angles and matches each vision result to the angle at capture time. Yaw and pitch Kalman filters then work on target angles relative to the chassis.
- Rail-end detection began with infrared sensors, later protected by a spring-loaded carbon fiber bumper. The final code rotates gimbal accelerometer data into the chassis axis, low-pass filters it and compares it with a threshold. It can miss a hit at low speed, such as just after a reversal.
- Armor detection uses classic image processing plus a convolutional neural network trained in TensorFlow and run with Eigen 3. A 640 x 480 frame takes 7-10 ms, 15 ms at worst; the lab hit rate on spinning targets was about 70% in good light.
- SolvePnP output was sensitive to pixel changes, and low exposure made the system depend on field lighting. Dim, unstable light at the Shenzhen venue hurt results, and the team names this as a main item to improve.
- STM32 USB virtual serial (about 12 Mbps) replaced the unreliable USB-TTL adapter and supports hot-plugging. It also carries black-box logs and lets the onboard computer solve trajectory compensation in under 500 microseconds, about 1 ms with transfer.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Overview, season background and main specifications |
| 6-7 | Chassis design: side drive on the rail |
| 7-9 | Chassis faults and fixes, bumper mechanism |
| 9-11 | Gimbal, feeder and ammo feed design |
| 11-14 | Jam and spread problems with fixes |
| 15 | Control system overview |
| 16 | Friction wheel power switched by the referee system |
| 17-18 | Vision data packet, gimbal logic, delay compensation |
| 18-20 | Chassis speed and direction logic, collision detection |
| 21-22 | Vision software structure |
| 23-24 | Armor detection, SolvePnP trade-offs, benchmarks |
| 24-25 | USB virtual serial link |
| 25-26 | Trajectory offloading, black box, automatic robot ID |
| 27 | Links to the open-source designs they built on |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
