# Words you will hear

[Home](../README.md) › [Guides](README.md)

One sentence per word. Limits and point values change every season, so look them up in the current manual ([rules by season](rules-by-season.md)). To search Chinese sites, see the [Chinese terms](../glossary.md) for each topic.

## Robots

| Word | Chinese | What it means |
|---|---|---|
| Standard robot, infantry | 步兵 | The basic wheeled robot with a 17 mm shooter ([guide](standard-robot.md)). |
| Hero | 英雄 | A larger robot that fires heavy 42 mm balls ([guide](shooter-42mm.md)). |
| Engineer | 工程 | A robot with an arm that picks up and fits scoring objects ([guide](engineer-robot.md)). |
| Heavy robot | | New in the Chinese leagues in 2027: hero and engineer in one robot. |
| Sentry | 哨兵 | A robot that drives and shoots on its own, without an operator ([guide](sentry-robot.md)). |
| Balancing or wheel-legged robot | 平衡步兵, 轮腿 | A standard robot that balances on two wheels, today usually at the ends of two legs. |
| Drone | 无人机 | An aerial robot that supports the team from above ([guide](drone.md)). |
| Dart | 飞镖 | A small finned projectile that a launcher fires at the enemy outpost or base ([guide](dart.md)). |
| Radar | 雷达 | A computer with cameras or lidar beside the field that locates enemy robots for the team ([guide](radar-station.md)). |

## On the robot

| Word | Chinese | What it means |
|---|---|---|
| Chassis | 底盘 | The driving base: frame, wheels, suspension and motors ([guide](chassis-suspension.md)). |
| Mecanum, omni, swerve | 麦轮, 全向轮, 舵轮 | Three wheel types that let a robot drive in any direction. A swerve wheel also steers with its own motor. |
| Gimbal | 云台 | The moving head that aims the barrel and camera. Yaw turns left and right, pitch tilts up and down ([guide](gimbal-design.md)). |
| Friction wheels, flywheels | 摩擦轮 | Fast wheels that squeeze and launch the ball ([guide](shooter-17mm.md)). |
| Feeder, trigger wheel | 拨弹盘 | The wheel that pushes balls one by one into the barrel. |
| Center feed | 中心供弹 | Balls travel from the chassis up through the middle of the gimbal, so the gimbal stays light. |
| Slip ring | 滑环 | A rotating electrical joint, so that the gimbal can turn without end and no cable twists. |
| Supercapacitor | 超级电容 | Stores energy while the robot needs little power and gives it back for short sprints ([guide](supercapacitors.md)). |
| ESC | 电调 | The motor driver. DJI's C620 and C610 are the usual ones. |
| Development board A or C | A板, C板 | DJI's STM32 controller boards ([guide](controller-boards.md)). |
| CAN | | The two-wire bus that carries commands and feedback between boards and motors. |
| Spinning | 小陀螺 | The chassis turns all the time while the gimbal keeps aiming, which makes the armor harder to hit. |

## In the match

| Word | Chinese | What it means |
|---|---|---|
| Referee system | 裁判系统 | DJI's modules on every robot plus a server. They count hits, limit power and can switch a robot off. |
| Armor plate | 装甲板 | The plate that detects hits. Its light bars show the team color, a sticker shows the robot number. |
| Projectile allowance | 允许发弹量 | How many balls a robot may still fire. |
| Heat | 枪口热量 | Rises with every shot and falls with time. Too much heat is penalized. |
| Buffer energy | 缓冲能量 | A small reserve for short peaks above the chassis power limit. |
| Outpost, base | 前哨站, 基地 | The tower that protects the base, and the base itself. Losing the base ends the round. |
| Rune, energy mechanism | 能量机关, 打符 | A large turning target in RMUC. Hitting its lit parts in time gives the whole team a bonus ([guide](energy-rune.md)). |
| Buff, gain point | 增益点 | A field area, or the advantage it gives, such as better defense or faster cooling. |
| Coins | 金币 | Team money during a match, mostly for ammunition. |
| Custom controller | 自定义控制器 | A control device built by the team, often a small copy of the engineer's arm. |

## Software

| Word | Chinese | What it means |
|---|---|---|
| Auto-aim | 自瞄 | A camera and computer find armor plates and turn the gimbal to hit them ([guide](auto-aim-overview.md)). |
| PnP | | Calculates where an armor plate is in space from its corner points in the image. |
| Tracker, EKF | | Predicts where a moving robot will be when the ball arrives. EKF is a type of Kalman filter. |
| Ballistic compensation | 弹道补偿 | Aims higher to make up for gravity and air drag. |
| Relocalization | 重定位 | Finds the robot's place on the map again after its position estimate has drifted ([guide](lidar-localization.md)). |

## Competitions

| Word | What it means |
|---|---|
| ARC | The North American league for university teams. Start here in the US and Canada ([season 2027](arc-2027-season.md)). |
| RMUC | DJI's main championship for universities. |
| RMUL | DJI's smaller university league with 3v3 and 1v1 matches. |
| RMUA | DJI's AI challenge for programs instead of drivers. |
| RMYC | DJI's league for school students. |
| Technical review | Chinese teams hand in design reports before they may compete. Many of these reports are public and in this library. |
| Inspection | The check of size, weight, power and safety before a robot may enter the field. |
