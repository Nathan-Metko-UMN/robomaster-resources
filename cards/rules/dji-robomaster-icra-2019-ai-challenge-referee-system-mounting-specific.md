# DJI RoboMaster: ICRA 2019 AI Challenge Referee System Mounting Specification V1.0

<!-- source: https://bbs.robomaster.com/article/5573 -->
<!-- section: rules/referee-system -->
<!-- about: Official rules for mounting and wiring referee system modules on ICRA 2019 AI Challenge robots, with clearances, current limits and armor alignment. -->

Official DJI manual on mounting and wiring the referee system on infantry robots for the ICRA 2019 RoboMaster AI Challenge. V1.0 was first released in January 2019 and applies to that event only, so check the current manual before designing to these numbers.

[Chinese PDF](https://rm-static.djicdn.com/documents/19806/5624a77c1bd141547200366559295644.pdf) · [Forum post](https://bbs.robomaster.com/article/5573) · 19 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Each robot carries one main control module, one power management module, one light bar, four small armor modules, one field interaction (RFID) module and one 17 mm speed-measuring module. A robot that breaks the mounting rules fails pre-match inspection.
- Main control module: fix with four M2.5 screws, top face level and up. Leave 50 mm clear above the screen and buttons, keep the infrared receiver and upgrade port accessible, and keep motors and other noise sources out of a 100 mm half-sphere around the logo to protect WiFi.
- Power management module: input is 22-26 V. The chassis output and the gimbal-plus-shooter output each give 10 A continuous, 30 A peak for up to 500 ms. A third switched output gives 8 A, 20 A peak for up to 500 ms. These three share a 20 A continuous total. The Mini PC output gives 6 A continuous.
- Loads above 10 A may run straight from the battery through a relay, but the relay must be powered from the Gimbal port so the referee system can cut them when the robot dies. Any other arrangement counts as cheating.
- Heat: at 20 A for 30 minutes the power module case reached about 70 degrees C. Do not enclose it fully or mount it on 3D-printed parts or other material that softens with heat.
- Light bar: mounts on the armor module with its own bracket. The line between the two side strips must be parallel to the ground, the main strip must sit above the top edge of the armor, and all strips must be fully visible from at least one horizontal direction.
- Side armor: lower edge 50-140 mm above the ground, 145 degrees of unobstructed view on the hit face, and the face normal at 75 degrees to the downward vertical axis. Custom shells must not touch the armor, and the armor may not be modified or decorated.
- The four plates must face the robot's plus and minus X and Y axes within 5 degrees. Lines joining opposite plates must be perpendicular and pass through the geometric center, with up to 50 mm of offset allowed.
- Speed-measuring module: clamps with an M3 screw onto a barrel with a wall of at least 1 mm, U-slot up. It must not shift on the barrel or have its infrared sensor holes blocked. Its magnetometer needs iron barrels, friction wheel motors and video link fans kept out of a 70 mm diameter zone around the logo.
- Field interaction module: mount on the chassis with M3 screws, no metal over the logo side and no motor wires or center board near the other side. Test the real detection range after mounting; if it is short, recheck the mounting.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Module list and quantity per robot |
| 6-7 | Main control module mounting and clearances |
| 8-10 | Power management module: ports, current limits, relay rule, heat |
| 10-11 | Light bar mounting |
| 11-14 | Armor module and support frame mounting, height limits |
| 14-15 | Body coordinate frame and armor alignment tolerances |
| 15-17 | 17 mm speed-measuring module and barrel limits |
| 17-18 | Field interaction module and its cards |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
