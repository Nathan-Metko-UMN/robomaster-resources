# RobotPilots (Shenzhen University) RM2022 Lob-Shot Hero: Rubber-Band Launcher Report

<!-- source: https://bbs.robomaster.com/article/9242 -->
<!-- section: mechanical/hero -->
<!-- about: RobotPilots' 2022 hero design review: a rubber-band launcher that lobs 42 mm projectiles 21 m at the base, with mechanism details, test data and lessons. -->

Design review by Shenzhen University's RobotPilots of their 2022 hero, which lobs 42 mm projectiles about 21 m at the enemy base using rubber bands instead of friction wheels. It won an annual technical breakthrough award. It targets the 2022 lob-shot single event, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202301/01/200203oh0fohkfwxrciw7j.attach/RM2022%E6%B7%B1%E5%9C%B3%E5%A4%A7%E5%AD%A6RobotPilots%E6%88%98%E9%98%9F%E5%B9%B4%E5%BA%A6%E6%8A%80%E6%9C%AF%E7%AA%81%E7%A0%B4%E5%A5%96-%E5%90%8A%E5%B0%84%E8%8B%B1%E9%9B%84%20%E7%BB%8F%E9%AA%8C%E5%88%86%E4%BA%AB%E6%96%87%E6%A1%A3.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/9242) · 51 pages · RobotPilots, Shenzhen University · 2022

## Key points

- Results: 8 of 13 shots hit at the regional for 4,000 damage. Later tests list 70 hits in 80 shots at 21 m and 71 in 80 at 10.5 m (our count), with muzzle speed between 15.7 and 16.0 m/s. One-key firing later cut the time per shot to 2-3 s.
- Launch settings: 36 degrees elevation at 15.8 m/s, from a trajectory model with linear air drag. Only the base's top triangular plate and front small plate are worth aiming at; hits on the side plates are too oblique to register reliably.
- Why rubber bands: the team's own friction wheel hero gave only mediocre lob shots and they had no pneumatic experience. A trial with a modified 2021 dart launcher beat the friction wheels. One medium round band is wound back and forth, which evens out left and right tension.
- Launch carriage: three contact points fix the projectile in the same place each shot. Keep the carriage light, and leave under 3 mm between projectile and front edge, or rubbing adds backspin, which the team says cuts range. Too short a carriage can drop projectiles during feeding.
- Cocking: a motor and one-sided 10 mm wide 3M timing belt pull the carriage back to a slingshot-style release opened by a servo. The belt snapped twice, blamed on one-sided load and weak belt choice. Skipped teeth are dangerous because the position control is open loop.
- Pulley position sets where acceleration ends and braking begins. The team found it by testing, since rubber does not follow Hooke's law and varies by batch. They suggest drilling a row of test holes in the rail tube.
- Pitch and yaw use 1204 ball screws with MGN12/MGN9 linear rails. Yaw without a rail had enough play to upset the trajectory. Put the pitch link support in the front third of the launch rail. A hinged electromagnet brace steadies the rail at low, outpost-range angles.
- Ammo feed: top magazine through a soft 50 mm bore PVC hose, cut to length at the lowest elevation. Forward-tilted feed plates and a photoelectric switch guard against dropped projectiles. A test of 30 positions with 50 projectiles each logged only 2 drops.
- Operator view: the video link sits on its own small gimbal (6020 yaw motor, slip ring), with a 3x scope swung in front by a 2006 motor to see where shots land at 21 m. The launcher fills the robot's center, so spinning was given up.
- Chassis: with 3508 motors locked, the mecanum wheels did not shift even at 16 m/s, so no ground anchors were needed. Stiff, double-shock independent suspension limits rocking.
- Admitted shortfalls: the robot weighs 31 kg, above the goal, and auto-aim was never achieved, so the vision section (stereo ranging on the R0 marker, green light detection, radar feedback) is mostly a plan. Slow keyboard handling limited the regional run to 13 of 15 shots.
- Budget lists about 12,700 for mechanical parts, 14,205 for hardware such as motors and wheels, 1,500 for tools and 6,000 for travel (presumably RMB). The 15-person group includes 5 faculty advisors and 3 consultants, so only 7 were regular team members.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Event rules, goals, results and comparison of launch methods |
| 7-10 | Trajectory model, launch angle and which plates to hit |
| 10-13 | Projectile positioning, rubber bands, angle control, stability |
| 14-18 | Launch carriage, cocking belt, release and pulley position |
| 18-21 | Pitch and yaw ball screw design |
| 21-22 | Low-angle electromagnet brace |
| 22-27 | Magazine, feeder wheel, hose and feed outlet |
| 27-30 | Video link gimbal and 3x scope |
| 30-33 | Protective covers |
| 33-35 | Circuit boards, sensors and software structure |
| 36-39 | Vision and ranging plan |
| 39-42 | Test methods and shot-by-shot data |
| 43-47 | Schedule, staffing and team routines |
| 48-50 | Budget, funding and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
