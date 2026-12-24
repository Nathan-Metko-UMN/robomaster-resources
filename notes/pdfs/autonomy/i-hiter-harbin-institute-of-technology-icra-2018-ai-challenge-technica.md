# I Hiter (Harbin Institute of Technology) ICRA 2018 AI Challenge technical report

<!-- source: https://github.com/pym96/MA_training -->
<!-- section: autonomy/ai-challenge -->
<!-- about: 2018 AI Challenge report from Harbin Institute of Technology covering armor detection, target prediction, LiDAR localization, gimbal control, path planning and decision making. -->

Technical report (April 2018) by the I Hiter team of Harbin Institute of Technology on its fully automatic infantry robots for the ICRA 2018 RoboMaster AI Challenge. It is old: the sensors, field and rules date from 2018, but the methods for localization, prediction and search still carry over.

[Chinese PDF](https://raw.githubusercontent.com/pym96/MA_training/main/IHiter-tech.pdf) · [Repo](https://github.com/pym96/MA_training) · 12 pages · I Hiter, Harbin Institute of Technology · 2018

## Key points

- Hardware: a three-wheel omnidirectional chassis, chosen to cut weight and cost, plus a slip ring so the gimbal turns without limit. The chassis can then spin while the gimbal keeps firing, which makes the robot harder to hit.
- Electronics per robot: Intel NUC Skull Canyon (i7-6770HQ), Hokuyo UST-10LX LiDAR (10 m, 270 degrees, 25 ms scan), OV2710 camera, two LPMS-CURS2 gyros, two STM32 controllers, two 1000-line encoders and a Zigbee link between robots.
- Armor plates are found from their two light bars, filtered by contour area and parallelism, then located with PnP. Processing takes about 5 ms and runs at 50-60 Hz at 720p. A still, front-facing plate is detected up to 6 m and ranged up to 4 m.
- Delay made shots at fast targets miss, so the team predicts motion with a Singer acceleration model and a strong tracking filter. A time-varying fading factor stops the filter from trusting old data too much; in their test it predicted better than a plain Kalman filter.
- Localization: an STM32 integrates gyro and follower-wheel odometry at high rate, drifting no more than 5 cm over 5 m. The NUC matches LiDAR scans to the map to remove the accumulated error.
- Plain SVD-based ICP depended heavily on the starting guess and got stuck in local optima. The team switched to LM-ICP (nonlinear least squares) and reports a global position error within 5 cm.
- Gimbal control is cascaded two-loop PID, tuned in Simulink after system identification of both loops. The speed loop responds in about 80 ms; a 10 degree position step takes about 100 ms with about 15% overshoot. Measured curves largely match simulation.
- Machining and assembly errors leave the camera axis and barrel not quite parallel, which hurts long-range accuracy. The team solved for the rotation between them, added it to the aiming code and confirmed better hits in live firing.
- Global planning runs A* on a hand-placed waypoint graph weighted by distance, which saved much computing time over A* on the full grid map. Short chases use dynamic A* on the grid, moving in small steps while the LiDAR checks for obstacles.
- Decisions use three states: search, fixed-position attack and chase. For search, a 500 x 800 map marks areas in view as unlikely to hold an enemy and raises their value over time; the robot heads for the most likely block, also weighing the last sighting.
- Reinforcement learning was only explored in simulation: a 40 x 25 grid, one robot per side, five actions. They tried DQN, then dueling DQN with prioritized replay, in four tests from fixed to random positions. The text gives no result on a real robot.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Mechanical layout: chassis and gimbal |
| 4 | Sensor and computer choices with specifications |
| 5 | Software architecture and armor detection steps |
| 6-7 | PnP ranging, Singer model and strong tracking filter |
| 7-8 | Localization with odometry, gyro and LiDAR ICP |
| 8-9 | Gimbal control tuning and camera-to-barrel correction |
| 9-10 | Path planning and obstacle avoidance |
| 10-11 | State machine and enemy search map |
| 11-12 | Reinforcement learning setup and parameters |
| 12 | References and demo video link with password |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
