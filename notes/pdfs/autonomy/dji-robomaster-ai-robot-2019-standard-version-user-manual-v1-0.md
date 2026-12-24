# DJI RoboMaster AI Robot 2019 (standard version) user manual v1.0

<!-- source: https://bbs.robomaster.com/wiki/20204847/811014 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Official DJI manual for the 2019 AI Challenge robot: modules, motors, wiring links, battery, remote control modes and full specs. -->

DJI's official manual, dated November 2018, for the ready-built mecanum robot used in the ICRA 2019 AI Challenge. It covers hardware, battery, remote, startup and specs. It is old: the 2019 referee system, Snail motors and download links it relies on belong to that season, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/12143da4d61848c691a351996670b6ef1761020239323/RoboMaster%20AI%E6%9C%BA%E5%99%A8%E4%BA%BA%202019%E6%A0%87%E5%87%86%E7%89%88%20%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8Cv1.0.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811014) · 28 pages · DJI RoboMaster (official) · 2019

## Key points

- Size is 600 x 450 x 460 mm and weight 16.6 kg with battery. Top speed is 3 m/s forward and 2 m/s sideways.
- Chassis: four M3508 P19 motors on mecanum wheels, with the C620 ESCs housed inside the drive modules. Mounting holes for sensor brackets are provided on the gimbal yaw axis, the chassis sides above the armor plates, and the chassis front.
- Gimbal: two direct-drive GM6020 motors with built-in ESCs. Hard stops sit at +/-23 deg pitch and +/-92.5 deg yaw; the spec table gives a working range of +/-20 deg and +/-90 deg.
- Only three cables link gimbal and chassis: XT30 power and an aviation-connector cable to the power management module, and a 4-pin CAN2 cable to the Type A board. Removing four outer parts of the connecting mount separates the two halves.
- Shooter: two Snail 2305 motors with Snail 430-R ESCs drive the friction wheels, rated at 25 m/s and 10 rounds/s with 17 mm projectiles.
- Ammo feed: the magazine sits low, apart from the shooter, to keep the shooter agile and carry about 200 rounds. An M2006 P36 with a C610 ESC drives the feeder wheel. After the first load, nothing fires until the feed tube has filled.
- Remote switch S1 picks the mode: position 1 makes the chassis follow gimbal yaw, position 2 makes the gimbal follow the chassis, position 3 is automatic. In automatic mode an onboard computer talks to the Type A board over USB serial.
- Remote switch S2: moving from position 2 to 1 toggles the friction wheels. With them running, a quick flick to 3 and back fires one round, and staying at 3 fires continuously.
- Not included: LiDAR, camera, UWB tag, and the Manifold 2 computer with its power hub, USB hub and network switch. Teams must supply their own sensing and computing.
- The battery is a DJI Matrice 100 pack, 6S LiPo: TB47D (4500 mAh) or TB48D (5700 mAh). Charge at 0 to 40 C, after the pack cools to room temperature. LED blink patterns identify overcurrent, short circuit, overvoltage and temperature faults.
- At power-on the referee light bar climbs to 90% during self-check and reaches 100% on a pass; the remote does nothing until then. With the remote switched off, the whole robot is locked.
- Safety advice: never fire at people. Robot-versus-robot shooting needs an enclosed field with 2 m fencing and a skilled operator present. Test into a box lined with damping material, stop the friction wheels when idle, and empty the magazine after every use.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Safety rules and usage warnings |
| 7-9 | Labeled module overview and items not included |
| 9-11 | Chassis and sensor mounting holes |
| 11-12 | Gimbal range, hard stops and cable connections |
| 12-14 | Ammo feed and shooter |
| 14-15 | Referee system overview and software links |
| 15-16 | Control board and wiring topology |
| 16 | Firmware and ROS code links (RoboRTS) |
| 17-19 | Battery use, charging and fault LEDs |
| 19-22 | DT7 remote, DR16 receiver and pairing |
| 22-24 | Startup, control modes and stick functions |
| 25-26 | Specification tables |
| 27 | Partial parts list with quantities |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
