# Guides

[Home](../README.md)

Short how-to pages, about 700 words each. Every claim links to the team report, post or manual it comes from.

Just joined a team? Go to **[the table for your group](member-training.md#what-to-learn-first-in-each-group)**. Starting a team? Read **[Your first season](first-season.md)**, then **[Which competition is which](events-overview.md)**. For a fault, go to **[Troubleshooting](troubleshooting/README.md)**.

## Start here

| Guide | What it answers |
|---|---|
| [Words you will hear](words.md) | What gimbal, sentry, rune, heat and 40 other words mean |
| [Your first season](first-season.md) | Which event and robot to start with, people, money, common first-year mistakes |
| [Which competition is which](events-overview.md) | RMUC, RMUL, the US events and AI Challenge compared, with entry rules |
| [What changed in the rules each season](rules-by-season.md) | 2027 numbers to design to, and which old advice no longer holds |
| [Robot build limits and inspection](robot-limits.md) | 2027 size, weight and power limits, and tests to run before inspection |
| [Getting files from Chinese sites](chinese-sites.md) | Search in English, download from Baidu Pan, translate PDFs and videos |

## Competing at ARC (North America)

| Guide | What it answers |
|---|---|
| [ARC 2027 season at a glance](arc-2027-season.md) | Events, fees, deadlines, 3v3 scoring, rules that surprise teams |
| [Using open designs and code at ARC](arc-open-designs.md) | What ARC lets you reuse, how to disclose it, what to change in a Chinese design |
| [ARC and DJI 2027 limits side by side](arc-dji-limits.md) | Weight, size, power, speed and heat limits at ARC, RMUC and RMUL |

## Mechanical

| Guide | What it answers |
|---|---|
| [Standard (infantry) robot](standard-robot.md) | Wheel choice, target size and weight, layout order |
| [Omni and mecanum chassis](chassis-suspension.md) | Mecanum or omni, simple suspensions, numbers, failures |
| [Swerve chassis](swerve-chassis.md) | When swerve is worth it, steering motor, failures to prevent |
| [Wheel-legged and balancing robots](wheel-legged.md) | Leg types, starting dimensions, build order, failures |
| [Gimbal mechanics](gimbal-design.md) | Yaw and pitch drives, spring balance, loose joints |
| [17 mm shooter](shooter-17mm.md) | Wheels, compression, ball centering, reading the target |
| [Hero robot and 42 mm shooter](shooter-42mm.md) | Two or three wheels, 2027 limits, symptoms and fixes |
| [Ammo feed and magazines](ammo-feed.md) | Feeder types, hopper shape, finding the cause of a jam |
| [Engineer robot](engineer-robot.md) | Arm layouts, grippers, 2027 numbers, known failures |
| [Sentry robot](sentry-robot.md) | Drive type, big yaw, heat and power failures |
| [Drone (aerial robot)](drone.md) | Proven layout, choosing motors by thrust, 2027 limits |
| [Dart and launcher](dart.md) | Springs or rubber bands, launcher tuning, guidance |
| [Custom controllers](custom-controller.md) | Leader arms for the engineer: build steps, signals, faults |
| [Materials and machining](materials-machining.md) | What to make from what, tolerances, parts that break |
| [CAD standards and design reviews](cad-teamwork.md) | Shared files, design reviews, checks before ordering |

## Electrical

| Guide | What it answers |
|---|---|
| [Supercapacitors](supercapacitors.md) | 2027 limits, controller design, cell bank, protections, tests |
| [Power distribution and batteries](power-batteries.md) | Power module limits, safe battery handling, wiring mistakes |
| [Choosing a controller board](controller-boards.md) | DJI, Damiao or your own board, and CAN needs |
| [Wiring and reliability](wiring-reliability.md) | Connectors, slip rings, strain relief, faults by symptom |
| [CAN, EtherCAT and wireless links](can-ethercat.md) | Bus load, link choice, bringing up a bus, faults |
| [Designing your own boards](pcb-design.md) | Checks before ordering, circuits to start from, layout numbers |

## Control code

| Guide | What it answers |
|---|---|
| [Firmware structure](firmware-architecture.md) | Frameworks compared, task rates, fail-safe behavior |
| [Motor control and PID tuning](motor-control.md) | Tuning order for PID, shaking and overshoot, target numbers |
| [Chassis control and power limiting](chassis-power-control.md) | Building a limiter that never overdraws |
| [Gimbal and shooter control](gimbal-shooter-control.md) | Setup order, heat limit, single shots, match tests |
| [Balancing robot control](balance-control.md) | Getting a balancing robot to stand, starting values, falls |
| [Attitude and speed estimation](attitude-estimation.md) | IMU setup, drift, vibration, chassis speed |
| [Referee data and client UI](referee-client-ui.md) | Reading referee data, drawing the operator overlay |
| [Engineer arm control](engineer-arm-control.md) | First arm in seven steps, safety checks, numbers |
| [Drone and dart control](flight-dart-control.md) | Drone position hold, dart launcher calibration |

## Vision

| Guide | What it answers |
|---|---|
| [Auto-aim from camera to motor](auto-aim-overview.md) | Starting projects, the six stages, delay, message format |
| [Detecting armor plates](armor-detection.md) | Detector choice, test numbers, 2027 plates |
| [Energy rune](energy-rune.md) | 2027 targets, methods for each step, failures |
| [Radar station](radar-station.md) | Camera and LiDAR setups compared, match-day failures |
| [Vision for the engineer robot](engineer-vision.md) | Aligning with the station, accuracy tests, picking up units |
| [Cameras, lenses and calibration](cameras-calibration.md) | Lens choice, exposure, calibration order, checks |
| [Datasets, training and deployment](datasets-deployment.md) | Datasets, training settings, software for each computer |
| [Testing and debugging vision](vision-testing.md) | Test targets, measuring hits, viewers, match-day setup |

## Autonomy

| Guide | What it answers |
|---|---|
| [Sentry navigation stack](sentry-navigation.md) | The stack to start from, bring-up order, tests, failures |
| [LiDAR odometry, mapping and relocalization](lidar-localization.md) | Calibration, mapping, matching to the map, fixes |
| [Path planning and tracking](planning-control.md) | PID first, then better trackers, slopes and narrow gaps |
| [Sentry decision making](decision-making.md) | First rules to write, behavior trees, testing without a match |
| [Simulators](simulation.md) | Which simulator for which job, and what it cannot tell you |
| [Reinforcement learning](reinforcement-learning.md) | From simulation to a driving robot in seven steps |
| [AI Challenge (RMUA, ICRA)](ai-challenge.md) | 2026 drone contest and older ground events, code to study |

## Strategy

| Guide | What it answers |
|---|---|
| [RMUC match strategy](match-strategy.md) | Scoring and coins in 2027, robot jobs by the minute |
| [RMUL 3v3 and 1v1 strategy](rmul-strategy.md) | Jobs for each 3v3 robot, winning the 1v1 |
| [Operator training](operator-training.md) | Picking drivers, training plan, target numbers |
| [Using match data](match-data.md) | Scouting opponents and reviewing your own matches |

## Running the team

| Guide | What it answers |
|---|---|
| [Team structure and roles](team-structure.md) | Structures by team size, owners for each job |
| [Season timeline and project management](season-timeline.md) | What to finish each month, weekly routine, slipping tasks |
| [Recruiting](recruiting.md) | Channels, tasks, keeping people, expected numbers |
| [Training new members](member-training.md) | What to learn first in each group, internal contest |
| [Budget](budget.md) | Cost per robot, seven steps, where to save |
| [Sponsorship](sponsorship.md) | What to ask for, tiers, contract steps, 2027 rules |
| [Publicity and media](publicity.md) | First videos, event week, merchandise |
| [Knowledge handover](knowledge-handover.md) | Where files live, handover order, how to test it |
| [Testing and match day](match-prep.md) | Test order, pass marks, packing, match clock |
| [Season plan and technical reports](technical-reports.md) | What to hand in, what lifts a grade, review video |
| [Workshop safety](workshop-safety.md) | Hazards, first power-up, what to do in an accident |

## Buying parts

| Guide | What it answers |
|---|---|
| [Choosing motors](motors.md) | Motor for each job, sizing a joint, maintenance |
| [Choosing computers, cameras and LiDAR](computers-sensors.md) | Which computer, camera, lens and LiDAR to buy first |
| [Buying parts](buying-parts.md) | Where to buy, US customs, borrowing the referee system |
| [RoboMaster S1 and EP](s1-ep.md) | Using RoboMaster S1 and EP kits, with or without the SDK |

Season-specific numbers are for 2027 or as stated. Check the current rules manual before you build.
