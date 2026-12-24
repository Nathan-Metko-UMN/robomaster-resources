# RMUA 2025 AI Challenge Finals Rules Manual V3.0.0 (simulated drone race)

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/rmua -->
<!-- about: Official finals rules for the 2025 RMUA AI Challenge, an online simulated drone race with factory inspections, sensor specs and Docker submission limits. -->

Official RoboMaster rules for the finals of the 2025 University AI Challenge, dated 24 April 2025. The contest is fully online: teams submit software that flies a simulated drone through a city. It covers the 2025 season only, so check for newer rules.

[Chinese PDF](https://raw.githubusercontent.com/SUT-DTS/DJI-database/main/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/2025/RMUA/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%88%E5%86%B3%E8%B5%9B%EF%BC%89%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV3.0.0%EF%BC%8820250424%EF%BC%89.pdf) · [Repo](https://github.com/SUT-DTS/DJI-database) · 13 pages · RoboMaster Organizing Committee (DJI) · 2025

## Key points

- The simulator is built on UE4 and AirSim. Teams pack their code as a Docker image that talks to it over ROS. Images over 10 GB are refused, GUI features are not supported, and the program must not exit by itself once running.
- Mission: take off from a random start marker (12 in total), inspect one factory, cross the central hub, inspect a second factory, reach the end marker, then fly back to the start. The time limit is 5 minutes and the shortest time wins. Ties go to the earlier submission.
- The map has 12 roads, each 10 m wide and 5 m high, that meet at a central hub about 750 m from every marker. Only the gates for the chosen start and end roads open. There are 6 large two-story factories beside the roads.
- Factory task: find the one device out of 20 whose three lights are all red, read its gauge (an integer from 0 to 50) and report it on a ROS topic while still inside. A wrong value fails the run, and skipping the inspection means the finish does not trigger.
- GPS returns zeros inside factories, so the drone needs another way to localize there. Outside, GPS runs at 10 Hz with up to 0.1 m position error and up to 0.2 rad attitude error.
- Any collision with a floating car, building or decoration ends the run. Most cars hover in place, but a few move toward the drone from the front or behind.
- A force field outside the roads and hub cuts thrust sharply, which blocks shortcuts on the way out. After the drone reaches the end zone, the field is off below 350 m, so it can fly back above the city.
- Sensors: front and rear stereo cameras (960x720, 60 degree FOV, 300 mm baseline, 20 Hz), a MID360 LiDAR (30 m range, 10 Hz, 20,000 points per frame), a 100 Hz IMU and a 50 Hz wind sensor that gives true values.
- Control is at motor level: the team's code sends PWM commands to the motors at up to 100 Hz, so teams need their own flight controller. V3.0.0 added constant wind of random direction and strength in open areas; indoor areas have none.
- The drone must leave the 10 x 5 x 7 m start zone within 30 seconds of launch or the run fails. Each team gets 10 submissions a day, and the first one each day has queue priority.
- After each run, teams get a video and a ROS bag with IMU, stereo images and motor throttle. If a run lasts over 30 seconds, the bag holds only its final 30 seconds, so use the video to review earlier parts of the flight.
- Each team has one appeal per season, kept if it succeeds, and must file within 2 hours of the run. Differences between the team's own computer and the contest server are not accepted as grounds.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log from V1.0.0 to V3.0.0 |
| 5 | Contest format and city map |
| 6-8 | Finals mission, factory inspection, force field and ranking |
| 9 | Simulator sensors and control interface |
| 9-10 | Submission process, run feedback and Docker image limits |
| 11 | Violations and penalties |
| 12 | Appeals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
