# SCUT South China Tiger RM2024 drone: mechanical design open-source document

<!-- source: https://bbs.robomaster.com/article/54113 -->
<!-- section: mechanical/drone -->
<!-- about: SCUT's 2024 drone mechanical design: X quadcopter frame, thrust tests, folding arms, landing gear, side feed, PCB gimbal base and failures. -->

Mechanical write-up of the drone built for RMUC 2024 by the South China Tiger team, South China University of Technology: frame, ammo feed and gimbal. The new drone never flew in a match; an improved 2023 drone competed instead. Rule details are from 2024, so check the current manual.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/37285902f8a54d87b9d3e63fecee1e26/RM24%E5%8D%8E%E5%B7%A5%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/54113) · 38 pages · South China Tiger, South China University of Technology (SCUT) · 2024

## Key points

- Layout: X-type quadcopter, 15.50 kg, 1692 x 1692 x 600 mm, with six batteries and a planned load of 1500 projectiles (the 2023 drone carried 1000). Four rotors were chosen over six for more open airflow area, and X over plus for a clearer forward gimbal view.
- Power: SunnySky (Langyu) EOLO 7210 120KV motors with 28 in propellers. On a test stand one unit gave 5.4 kg of thrust at 744.6 W and 6.5 kg at 984.3 W. Measured flight time with 1000 projectiles was about 6.5 min.
- Motors hang upside down so the propeller guard frame does not block the downwash. The blades must be flipped in their clamps so air still blows down, while rotation directions in the flight controller stay the same. Heat the clamp screws first, since they are thread-locked.
- Arms are 30 x 30 x 1 mm carbon square tube, 66 g each after cutouts. Flat faces remove the leveling that round tubes needed before each flight. Tubes measured 0.1-0.2 mm off square, so machine from the arm root and leave length error at the tip.
- Self-made folding arm joints follow the DJI M600 Pro, with 6061 aluminum parts and 2 mm silicone pads for damping. The top cover broke in POM during inspection drop tests, so it became aluminum. The discontinued red M600 clips also broke several times at nationals.
- Arms have 5 degrees of dihedral for stability (about 8% thrust loss by the team's estimate) and 3 degrees of motor side tilt for yaw control. Replacing heat-deformed PETG tilt pads with resin ones made hover worse, and removing the tilt caused spinning after about a minute.
- Landing gear went through several versions. Plate legs twisted on the ground, and arm-clamped legs needed leveling before each flight. Twin T-shaped legs resisted twist best, with a 5 mm elastic cord between them to stop them spreading on landing.
- Ammo feed: the side feeder wheel moved off center and below the lower plate, so projectiles drop through one bend into the hollow 6020 yaw motor. This shortens the path and eases repair. The magazine is 1 mm polycarbonate with PTFE film; its roughly 500 g weight is called excessive.
- Jam diagnosis: if the feeder wheel turns but clicks, the blockage is downstream, usually at the muzzle hard stop. If it cannot turn, a projectile is stuck partway. An empty stretch of tube shows that the jam is just above it.
- Gimbal: 6020 yaw, HT6010 pitch (about 200 g lighter than a 6020) and two 3508 friction wheel motors. Two soldered 1.2 mm PCBs serve as both base plate and power distribution board, saving about 50 g. They flex, so a 4 mm carbon plate backs the friction wheel motors.
- Failures: a damaged GPS module caused on-and-off instability and was found only at nationals. A voltage regulator module also failed, and a power wire shorted against a carbon plate. The team advises insulating every carbon cutout near wiring.
- Match result, with the improved 2023 drone flying: it could destroy the spinning outpost within its opening 500 projectiles and help defend the base, but accuracy beyond 10 m was weak. Auto-aim worked acceptably, with some false detections.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Goals, 2024 rule context and core parameters |
| 6-8 | Frame layout, thrust tests and motor choice |
| 9-10 | Inverted propellers and center of gravity |
| 11-13 | Center plates, dihedral and motor side tilt |
| 13-15 | Carbon square tube choice and machining |
| 15-18 | Folding arm joints |
| 18-21 | Landing gear versions compared |
| 22-25 | Batteries, GPS/UWB mount, flight controller, wiring |
| 26 | Propeller guards and takeoff resonance |
| 27-28 | Tilt pad materials and the spinning problem |
| 29-32 | Feed layout, magazine flow and feeder wheel |
| 32 | Jam troubleshooting |
| 33-35 | Gimbal motors, feed tube and PCB base plate |
| 35-36 | Iteration and problem logs |
| 37 | Match performance, review and lessons |
| 37-38 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
