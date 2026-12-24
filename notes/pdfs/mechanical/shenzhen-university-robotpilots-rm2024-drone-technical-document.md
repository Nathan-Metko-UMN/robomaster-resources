# Shenzhen University RobotPilots: RM2024 drone technical document

<!-- source: https://bbs.robomaster.com/article/54104 -->
<!-- section: mechanical/drone -->
<!-- about: Design report for Shenzhen University's 2024 drone: 1500-round quadcopter, light two-axis gimbal, lidar indoor position hold and lessons learned. -->

Design report (v1.0, September 2024) by the RobotPilots team of Shenzhen University on its RoboMaster 2024 drone: propulsion choice, frame, two-axis gimbal, wiring, indoor positioning and a season review. It relies on 2024 rules, so check size and air-support rules for your season.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/a0b0fe1bf33d463a8eb6a98e4c8585f4/%E6%B7%B1%E5%9C%B3%E5%A4%A7%E5%AD%A6RoboMaster2024%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/54104) · 18 pages · RobotPilots, Shenzhen University · 2024

## Key points

- Overall: quadcopter of 1605 x 1605 x 685 mm, 12.9 kg with batteries and no projectiles, 17.7 kg with 1500 projectiles. Rated fire rate is 22 rounds/s at 28 m/s.
- Propulsion: EOLO 7210 100 kV motors, 28-inch props, 40 A ESCs and four TB48S batteries. 30-inch props were the most efficient option but lost on cost and size.
- Fully loaded hover draws about 2000 W. After 5 minutes outdoors at 30 °C the batteries reached about 58 °C, which the team considers acceptable.
- Each prop guard, arm and motor forms one removable module. A one-piece guard is lighter and stiffer but hard to move by elevator and truck. The team estimates a one-piece guard, better frame and simpler wiring would save over 1.5 kg.
- Arms are 30 mm carbon tubes with 1 mm walls, tilted sideways about 3° to add yaw torque and avoid yaw control saturation. The center plates are 2 mm carbon fiber.
- The magazine and feeder wheel moved to the top of the frame, so a feeder swap takes under 1 minute. The 1500-round magazine weighs 125 g, using 0.3 mm carbon sheet and foamed PLA.
- The shooter uses SunnySky A2212 980 kV friction wheel motors and is 200 g lighter than a usual 3508 shooter. The team claims over 95% hits on a large armor plate at 12 m.
- Pitch motor lesson: a geared MG4005E (183 g) developed too much backlash for long lob shots after half a month. A direct-drive MF7010 (250 g, 0.7 N·m) replaced it; yaw uses a GM6020.
- Indoor hold: a Livox Mid-360 runs Fast-LIO2 at 50 Hz on an RK3588S board (about 30% CPU). An MCU runs cascaded PID and commands the DJI A3 through OSDK, with lidar for XY and barometer for height.
- Results: the drone mostly met its goals, with nearly 50% hits on the base's bottom armor plate, but missed the 12 kg weight target. The team wants a lighter, more precise shooter, for example small motors with its own FOC ESC.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Goals, requirements, prop guard choice and center of gravity |
| 5-6 | Disk loading theory, motor and prop choice, thrust efficiency table |
| 7 | Power supply layout and gimbal motor choices |
| 8 | Overall specifications and equipment list |
| 9-10 | Frame plates, arm clamps, battery holders, magazine |
| 10-11 | Arms, motor mounts and the 3° arm tilt |
| 12-13 | Gimbal layout, balancing and ammo feed path |
| 14-15 | Power distribution, Mid-360 cable, gimbal boards, camera cable |
| 16 | Indoor positioning with lidar and the A3 flight controller |
| 17 | Season review: accuracy, weight and staffing |
| 18 | References, including related RoboMaster forum posts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
