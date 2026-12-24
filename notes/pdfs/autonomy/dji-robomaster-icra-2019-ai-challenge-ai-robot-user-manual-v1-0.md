# DJI RoboMaster ICRA 2019 AI Challenge: AI Robot User Manual V1.0

<!-- source: https://bbs.robomaster.com/article/5573 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Official manual for DJI's 2019 AI Challenge robot, with specs, motor choices, gimbal wiring, battery care and remote control modes. -->

DJI's official user manual for the ready-made mecanum robot sold for the ICRA 2019 AI Challenge: hardware, wiring, battery, remote and operating modes. It is old: the robot and its referee system setup date from 2019, so check current rules before relying on any of it.

[Chinese PDF](https://rm-static.djicdn.com/documents/19806/4521c0ac16d11547200298510140591.pdf) · [Forum post](https://bbs.robomaster.com/article/5573) · 25 pages · DJI RoboMaster (official) · 2019

## Key points

- The robot is 600 x 450 x 460 mm and 16.6 kg with battery. Listed top speeds are 3 m/s forward and 2 m/s sideways.
- The chassis uses four mecanum wheels, each driven by an M3508 P19 motor with a C620 ESC built into the drive module.
- The gimbal is direct drive with two GM6020 motors. Hard stops sit at +/-23 deg pitch and +/-92.5 deg yaw, while the spec table gives a working range of +/-20 and +/-90 deg.
- The shooter fires 17 mm projectiles with two Snail 2305 motors on Snail 430-R ESCs. Listed performance is 25 m/s muzzle speed and 10 rounds per second.
- Ammo feed is from below: the magazine is separate from the shooter to keep the gimbal agile and carry about 200 rounds. An M2006 P36 with a C610 ESC turns the feeder, and the feed tube must fill before the first shot.
- Three cables join gimbal and chassis: XT30 power, a 4-pin CAN2 line to the type A board, and an aviation-connector cable to the referee power management module. Removing 4 parts of the connecting bracket separates the two halves.
- LiDAR, camera, UWB tag and the Manifold 2 computer with its hubs and switch are not included. Mounting holes for sensors are provided on the gimbal yaw axis and on the front and sides of the chassis.
- Remote switch S1 selects the mode: position 1 makes the chassis follow gimbal yaw, position 2 makes the gimbal follow the chassis, and position 3 is automatic. In automatic mode the onboard computer talks to the type A board over USB serial.
- Power comes from a Matrice 100 battery, TB47D (4500 mAh) or TB48D (5700 mAh). Charging is blocked outside 0 to 40 C cell temperature, and LED blink codes identify charging faults.
- Software is not covered in the manual itself; it points to the RoboRTS and RoboRTS-Firmware repositories on DJI's RoboMaster GitHub.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety warnings and handling |
| 6-7 | Overview, labeled hardware and items not included |
| 8-9 | Chassis and sensor mounting holes |
| 9-10 | Gimbal, hard stops and cables to the chassis |
| 10-11 | Ammo feed and shooter |
| 11 | Referee system |
| 11-13 | Circuit topology and main controller board |
| 13 | Software repository links |
| 13-15 | Battery use, charging and fault lights |
| 15-17 | Remote control and receiver pairing |
| 18-20 | Startup, operating modes and stick functions |
| 21-22 | Specifications |
| 23-24 | Partial parts list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
