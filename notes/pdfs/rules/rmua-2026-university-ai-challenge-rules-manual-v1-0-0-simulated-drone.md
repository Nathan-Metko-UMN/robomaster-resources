# RMUA 2026 University AI Challenge Rules Manual V1.0.0 (simulated drone race)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809873 -->
<!-- section: rules/rmua -->
<!-- about: Official 2026 RMUA rules for the online simulated drone contest: route, time limits, scoring, sensors, Docker submission and appeals. -->

Official RoboMaster rules for the 2026 University AI Challenge, an online contest in which a team's software flies a simulated drone through a city. Its change log dates V1.0.0 to 2026-01-30. It covers the course, scoring, simulator sensors, submission process, penalties and appeals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/3e1c7a2859654326ac7d7b70205536e51769767756927/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV1.0.0.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809873) · 15 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- The contest runs entirely in simulation, built on UE4 and AirSim. Teams write their own perception, localization, planning and control code, pack it as a Docker image and talk to the simulator through ROS.
- The map has 12 roads, each 10 m wide and 5 m high, meeting at a central hub about 750 m from each numbered marker. The drone flies six linked legs: 1-3, 3-5, 5-8, 8-12, 12-10 and 10-7.
- Time limits are 180 s for each of the first three legs, 200 s for 8-12, 220 s for 12-10 and 200 s for 10-7. The drone must leave each start zone (10 x 5 x 7 m) within 30 s.
- Ranking counts detection gates triggered, then shorter time breaks ties. Gates only score in order, so a missed gate blocks all later ones.
- The last three legs add factory inspections: one on 8-12, two each on 12-10 and 10-7. The drone finds the one device of 20 with three red lights, reads its dial (integer 0-50) and reports it over ROS. A wrong value fails the run; skipping blocks the next gate.
- GPS returns zeros inside factories, so indoor flight needs another localization source. Outdoors, GPS position is off by up to 0.1 m and attitude by up to 0.2 rad.
- Any collision ends the attempt. Line-shaped obstacles and floating cars appear in varying numbers and places, and a few cars move toward the drone from ahead or behind.
- Leaving the roads or hub cuts drone power sharply, and more than 2 s in total outside fails the run. After marker 8, open areas have steady wind of random direction and strength; indoor areas have none.
- Sensors: front and rear stereo cameras (960x720, 60 degree FOV, 300 mm baseline, 20 Hz), MID360 LiDAR (30 m range, 20,000 points per frame, 10 Hz), IMU at 100 Hz, GPS at 10 Hz and a true-value wind sensor at 50 Hz.
- Control is by motor PWM or velocity command, at up to 100 Hz. The first signal type the simulator receives fixes the interface for that run.
- Images must be under 15 GB, use no GUI and not exit on their own. Each team gets 10 submissions a day, and the first gets priority in the queue. Teams get back a video and a ROS bag covering at most the last 30 s.
- A team has one appeal per season, kept if it succeeds, and must file within 2 hours of the run. Differences between the team's own environment and the contest server are not accepted as grounds.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log and version date |
| 4 | Background of the contest |
| 5-6 | City map, hub gates and the six-leg route |
| 7 | Start and finish zones, time limits, detection gates |
| 8 | Obstacles, collisions, out-of-bounds force field, wind |
| 9-10 | Factory inspection task, dial images, ranking method |
| 10-11 | Simulator sensors and control interface |
| 11-12 | Submission queue, feedback files, Docker image limits |
| 12-13 | Violations and penalties |
| 14 | Appeals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
