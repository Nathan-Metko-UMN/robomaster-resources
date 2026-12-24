# DJI RoboMaster AI Robot 2020 Standard Edition: User Manual V2.0 (December 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811013 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: DJI's official manual for the RoboMaster AI Robot 2020 Standard Edition: specifications, motors, wiring topology, battery, remote control and parts list. -->

DJI's official 32-page manual for its mecanum AI Robot, a programmable platform for autonomous 17 mm shooting matches. V2.0, December 2020. It covers hardware, wiring, battery, remote and driving. It is old: check referee modules, muzzle speed and other limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/cc8efd6d453045469781b1b33911ae701758957432579/RoboMaster%20AI%E6%9C%BA%E5%99%A8%E4%BA%BA%202020%E6%A0%87%E5%87%86%E7%89%88%20%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V2.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811013) · 32 pages · DJI RoboMaster (official) · 2020

## Key points

- Size and performance: 600 x 450 x 460 mm, 3 m/s forward, 2 m/s sideways, 25 m/s muzzle speed, 6 rounds/s, and about 300 rounds of 17 mm fluorescent projectiles.
- Motors: four M3508 P19 on mecanum wheels, two direct-drive GM6020 on the gimbal, one M2006 P36 with C610 ESC on the feeder wheel, and two Snail 2305 with C615 ESCs on the friction wheels.
- Gimbal travel is set by mechanical hard stops: pitch +/-25 degrees, yaw +/-90 degrees. It therefore cannot spin continuously.
- Ammo is fed from below: the magazine is separate from the shooter, which keeps the shooter agile and raises capacity. After the first load, the feed tube must fill before any shot comes out.
- Electronics: two Type C development boards, one in the chassis and one in the gimbal, linked by CAN. The topology drawings give ESC IDs 1-4 for the C620s and ID 7 for one more ESC, plus DIP switch and jumper settings.
- Not included: camera, LiDAR, UWB positioning module and Manifold 2 computer. Mounting holes are provided on the gimbal yaw axis, chassis sides and chassis front. A second wiring diagram shows the computer, USB hub and industrial camera added.
- Remote switch S1 picks the mode: position 1 chassis follows gimbal yaw, position 2 gimbal follows chassis, position 3 automatic control by the onboard computer over USB serial. S2 runs the friction wheels and single or continuous fire.
- Battery is a TB47S (6S LiPo, 22.2 V, 4500 mAh). It charges only between 0 and 40 C, and above 95% charge it must be switched on to accept charging. LED blink patterns identify six charging faults.
- At power-on the referee light bar climbs from 0 to 90%, then to 100% if the self-check passes. The remote does nothing during this check.
- Software is not explained in the manual. It only links to DJI's GitHub repositories RoboRTS-Firmware and RoboRTS.
- Safety advice: fire test shots into a box lined with cloth bags or similar padding, hold shooting matches only inside a closed area with 2 m fences, and empty the magazine after each use.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Safety precautions |
| 7-8 | Labeled overview of hardware modules |
| 9 | Mecanum chassis |
| 10-11 | Sensor mounting holes |
| 12 | Two-axis gimbal and its cables |
| 12-13 | Ammo feed and shooter |
| 14 | Referee system modules and software |
| 15-16 | Wiring topology, ESC IDs, version with onboard computer |
| 17 | Software repository links |
| 18-21 | Battery use, charging and fault LEDs |
| 22-24 | DT7 remote and DR16 receiver pairing |
| 25-27 | Startup, control modes, stick and switch functions |
| 28-29 | Specifications |
| 30-31 | Partial parts list with quantities |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
