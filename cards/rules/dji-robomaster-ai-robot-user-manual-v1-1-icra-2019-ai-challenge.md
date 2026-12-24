# DJI RoboMaster AI Robot User Manual V1.1 (ICRA 2019 AI Challenge)

<!-- source: https://bbs.robomaster.com/article/5573 -->
<!-- section: rules/rmua -->
<!-- about: Official DJI manual for the 2019 AI Challenge robot: hardware layout, specs, battery, remote control and startup. -->

Official DJI manual for the ready-made mecanum robot sold for the ICRA 2019 RoboMaster AI Challenge, dated March 2019. It covers hardware, battery, remote control and operation. It is old: later seasons changed the rules, and download links may have moved.

[Chinese PDF](https://rm-static.djicdn.com/documents/19806/3e42f46d94aa31550487495698188695.pdf) · [Forum post](https://bbs.robomaster.com/article/5573) · 26 pages · DJI RoboMaster (official) · 2019

## Key points

- Size and speed: 600 x 450 x 460 mm, 16.6 kg with battery, up to 3 m/s forward and 2 m/s sideways. The chassis has four mecanum wheels on M3508 P19 motors with C620 ESCs built into the drive modules.
- Gimbal: two axes, direct drive, one GM6020 per axis. Hard stops sit at ±23° pitch and ±92.5° yaw, while the spec table lists a usable ±20° and ±90°.
- Gimbal removal: take off the 4 outer connector parts, then unplug three cables: XT30 power and the aviation-plug cable (both to the power management module) and a 4-pin CAN2 cable to the type A board.
- Shooter: two friction wheels on Snail 2305 motors with Snail 430-R ESCs fire 17 mm projectiles at 25 m/s, 10 per second.
- Ammo feed: the magazine sits low, apart from the shooter, to keep the shooter agile and carry about 200 projectiles. An M2006 P36 with C610 ESC turns the feeder. After the first load, the feed tube must fill before anything fires.
- Not included: LiDAR, camera, UWB tag, Manifold 2 computer and its hubs or network switch. Mounting holes for sensor brackets are provided on the gimbal yaw axis, the chassis sides above the armor plates, and the chassis front.
- Control: in automatic mode the onboard computer talks to the type A board over USB serial. Remote switch S1 selects automatic (position 3), chassis follows gimbal (1) or gimbal follows chassis (2). With the remote off, the robot stays locked.
- Firing by remote: moving S2 from position 2 to 1 toggles the friction wheels. A quick flick to 3 and back fires one projectile; holding 3 fires continuously.
- Battery: DJI Matrice 100 packs, TB47D (4500 mAh) or TB48D (5700 mAh), 6S. Charge at 0 to 40 °C after the pack cools. Above 95% charge, it must be switched on to accept charging.
- Startup: the referee system light bar climbs to 90% during the self-check and reaches 100% on a pass. Remote input is ignored until then.
- Software is not explained in the manual; it points to the RoboRTS and RoboRTS-Firmware repositories on GitHub under the RoboMaster account.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety warnings and handling |
| 6-7 | Overview and labeled module diagram |
| 8-9 | Chassis and sensor mounting holes |
| 9-10 | Gimbal limits, removal and cables |
| 10-11 | Ammo feed and shooter |
| 11-12 | Referee system |
| 12-13 | Circuit topology, main board, software links |
| 13-16 | Battery use, charging and fault lights |
| 16-18 | Remote control and receiver pairing |
| 18-19 | Battery installation and startup |
| 19-21 | Control modes and stick functions |
| 22-23 | Specifications |
| 24-25 | Partial parts list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
