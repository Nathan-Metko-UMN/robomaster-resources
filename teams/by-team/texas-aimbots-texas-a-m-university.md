<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Texas Aimbots (Texas A&M University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 40 links · USA

Shares 2027 season code in English: Taproot C++ firmware (GPL-3.0) for standard, hero, sentry, engineer, aerial and dart robots, Jetson auto-aim, and ROS 2 Nav2 sentry navigation. A 2025 hero CAD model in Onshape comes with tips on jam points and ball path friction. At the 2023 North American regional, the team won 1v1 and placed third in 3v3.

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Texas A&M 2025 hero robot CAD](https://forums.arc-robotics.org/t/open-source-tamu-2025-hero/240) `EN` | CAD | Onshape model of a bottom-fed 42 mm hero, about 95 percent true to the real robot. The post adds tips on hard jam points, friction in the ball path, old sticky balls and feed motor power. | Texas Aimbots (Texas A&M University) · 2025 | [Onshape model](https://cad.onshape.com/documents/73c6aac8ee5f1edc70e731f1/w/d9a3dc2949ecba5830e591df/e/d7e605def3d88faa7d87796b) |
| [Texas Aimbots autonomous sentry: structural parts and gimbal housing (Texas A&M)](https://ombhatt2.github.io/portfolio/robomasters) `EN` | article | Short member write-up, September 2025. Shows ABS 3D-printed structural parts designed in Onshape, a more compact and rigid gimbal housing, and the mounting of a Jetson Orin, LiDAR and cameras. No CAD files. | Texas Aimbots (Texas A&M University) |  |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [ESP32 gadgets: flight-stick controller, power sensor, CAN sound](https://github.com/TAMU-Robomasters/Aimbots-ESP32-Devices) `EN` | code | Arduino sketches for four ESP32 add-ons: an INA260 power sensor, a flight-stick custom controller for standard and hero, a converter from video-module UART to CAN, and a sound player triggered over CAN. | Texas Aimbots (Texas A&M University) · 2027 · GPL-3.0 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Texas Aimbots robot firmware on Taproot](https://github.com/TAMU-Robomasters/aimbots-dev) `EN` | code | One C++ codebase for standard, hero, sentry, engineer, aerial and dart robots. Has subsystems for chassis, feeder, gimbal, shooter, slide, wrist and grabber, plus odometry, ballistics, auto navigation and Jetson links. | Texas Aimbots (Texas A&M University) · 2027 · GPL-3.0 |  |
| [Texas A&M Type A board tutorial, weeks 0 to 6](https://github.com/TAMU-Robomasters/Tutorial) `EN` | course | Weekly PDFs (none for week 5) with sample code for the Type A board using CubeMX and Keil: GPIO, timers, FreeRTOS, PWM, buzzer, USB, servos, buttons, DMA and the remote control. Written in 2020. | Texas Aimbots (Texas A&M University) · 2021 · MIT |  |
| [Texas A&M USB and USART echo example for STM32 development boards](https://github.com/TAMU-Robomasters/FreeRTOS_USB_USART_Echo) `EN` | code | FreeRTOS example linking a PC to a board over USB and two boards over USART6. Has CubeMX and Keil projects, a wiring table, PuTTY settings, test commands and notes on where to edit the USB code. The USB part works with a single board. | Texas Aimbots (Texas A&M University) · 2021 | [USB-only echo example](https://github.com/TAMU-Robomasters/USB_Echo) · [USART-only echo example](https://github.com/TAMU-Robomasters/USART_Echo) |
| [DevACustom: Texas A&M 2020-2021 embedded platform](https://github.com/TAMU-Robomasters/DevACustom) `EN` | code | Shared C++ firmware base meant for all of the team's 2020-2021 robots, using CubeMX, Keil and FreeRTOS. Covers CAN and UART, remote input, PWM and motor PID, with English comments. README calls it a work in progress. | Texas Aimbots (Texas A&M University) · 2021 | [Modified FreeRTOS tasks.c](https://drive.google.com/file/d/1umCgfmSxtLE7y9QVOBotn8nMz5faw2_-/view?usp=sharing) · [Arduino motor feedback debug code](https://drive.google.com/file/d/19vzUYy_eJUgesJvKe_4gClBAT4xIjfzL/view?usp=sharing) |
| [Texas A&M legacy embedded platform for 2020-2021 (Type A board)](https://github.com/TAMU-Robomasters/TestBenches) `EN` | code | Early STM32 CubeMX and Keil project with FreeRTOS and C++ support. Covers CAN, UART, remote control input, PWM and PID motor control, with English comments. Kept as old test bench code; last updated January 2022. | Texas Aimbots (Texas A&M University) · 2021 | [Modified FreeRTOS tasks.c](https://drive.google.com/file/d/1umCgfmSxtLE7y9QVOBotn8nMz5faw2_-/view?usp=sharing) · [Arduino motor feedback debug code](https://drive.google.com/file/d/19vzUYy_eJUgesJvKe_4gClBAT4xIjfzL/view?usp=sharing) |
| [GM6020 speed control by PWM from a USB serial terminal](https://github.com/TAMU-Robomasters/FreeRTOS_USB_Motor_Control) `EN` | code | Small STM32 FreeRTOS bench test with CubeMX and Keil files. Typing 1 or 2 in PuTTY turns a GM6020 clockwise or counterclockwise at a fixed speed; any other key stops it. The motor must be set to PWM speed mode. | Texas Aimbots (Texas A&M University) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [AutoX: Texas Aimbots auto-aim framework for Jetson](https://github.com/TAMU-Robomasters/AutoX) `EN` | code | Python and C++ auto-aim run as managed processes. Learns each enemy robot's panel radii and height offset, saves them, then tracks the whole spinning robot. Runs on a laptop webcam, over serial, or beside a ROS 2 Nav2 stack. | Texas Aimbots (Texas A&M University) · 2027 |  |
| [Godot sandbox for target state estimation and ballistics](https://github.com/TAMU-Robomasters/full-state-estimator) `EN` | code | Godot 4.4 project for trying out full state estimators. GDScript files cover armor panels, Kalman and IMM filters for the target center (CV and CA variants), and ballistics, including a Broyden's method version. README is one line. | Texas Aimbots (Texas A&M University) · 2026 |  |
| [Texas A&M RoboMaster computer vision codebase (cv_dark)](https://github.com/TAMU-Robomasters/cv_dark) `EN` | code | Auto-aim code for an NVIDIA Xavier, split into modeling, aiming and communication steps. Handles color and depth frames, plus IMU data from a D435i camera. Has a setup guide, boot scripts and SD-card cloning commands. | Texas Aimbots (Texas A&M University) | [Setup guide](https://github.com/TAMU-Robomasters/cv_dark/blob/master/documentation/setup.md) |
| [TAMU number and symbol recognition experiments in OpenCV](https://github.com/amasud7/roboProj1) `EN` | code | Small Python scripts for finding numbers and custom field symbols, with files for contours, image moments and ORB matching. The main script runs HSV color masking and contour detection on a webcam. Early work with no README. | Texas Aimbots (Texas A&M University) · 2025 |  |
| [Texas A&M copy of a RoboMaster image dataset with English file names](https://github.com/YileAllenChen1/RMModeling) `EN` | dataset | JPG images and XML files in raw, renamed, train and test folders. Scripts change Chinese team names in file names to English, split train and test sets, and generate TFRecords. Script paths are hard-coded to one Windows PC. | Texas Aimbots (Texas A&M University) · 2020 |  |
| [Texas A&M RoboMaster computer vision code (archived)](https://github.com/TAMU-Robomasters/cv_main) `EN` | code | Python main program with subsystems for video streaming, modeling, aiming, communication and logging. Docs folder has setup and Jetson notes plus a communication spec. Archived in September 2024; README has no instructions. | Texas Aimbots (Texas A&M University) | [Subsystems code](https://github.com/TAMU-Robomasters/cv_main/tree/master/main/subsystems) · [Setup guide](https://github.com/TAMU-Robomasters/cv_main/blob/master/documentation/setup.md) · [Jetson notes](https://github.com/TAMU-Robomasters/cv_main/blob/master/documentation/jetson.md) · [Communication spec](https://github.com/TAMU-Robomasters/cv_main/blob/master/documentation/communication_specs.cpp) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Goose-Eyes docs: Texas A&M autonomy code base for 2026-27](https://tamu-robomasters.github.io/Goose-Eyes/) `EN` | manual | Docs for a dora-rs dataflow on Jetson Orin: pixi setup, architecture graph, node inputs and outputs, Python API reference. Early stage: only a camera publish/subscribe demo runs. ROS 2 Jazzy is installed for later navigation work. | Texas Aimbots (Texas A&M University) · 2027 | [Source repository](https://github.com/TAMU-Robomasters/Goose-Eyes) |
| [Texas Aimbots sentry navigation on ROS 2 Nav2](https://github.com/TAMU-Robomasters/sentry-nav) `EN` | code | ROS 2 Humble stack for a swerve-drive sentry with two LD19 lidars on a Jetson Orin: SLAM, AMCL, Nav2, keepout masks and a 3v3 field map. CLAUDE.md documents launch modes, frames and the UART link to auto-aim. | Texas Aimbots (Texas A&M University) · 2027 | [Architecture notes](https://github.com/TAMU-Robomasters/sentry-nav/blob/main/CLAUDE.md) |
| [Texas Aimbots localization and pathfinding simulator](https://github.com/TAMU-Robomasters/localization_sim) `EN` | code | 2D pygame simulator of a robot, its sensors and the field for testing Monte Carlo localization and A* path finding. Drive with the keyboard or click to set a goal. Linked repos hold the NumPy localization code and planner bindings. | Texas Aimbots (Texas A&M University) | [NumPy lidar localization](https://github.com/TAMU-Robomasters/localization_python) · [Pathfinding Python bindings](https://github.com/TAMU-Robomasters/pathfinding_python) |
| [Texas A&M Unity arena simulation (2022)](https://github.com/TAMU-Robomasters/Simulation) `EN` | code | Unity 2020.3.26f1 project with an Arena scene and illustrated setup steps. CSV logging for localization, enemy AI and a gameplay loop are listed as plans for branches not yet created. Last updated April 2022. | Texas Aimbots (Texas A&M University) · 2022 |  |
| [Texas A&M 2D LiDAR Monte Carlo localization in NumPy](https://github.com/TAMU-Robomasters/localization_python) `EN` | code | Python and NumPy version of Monte Carlo localization (MCL) for a 2D LiDAR, based on the textbook Probabilistic Robotics. The README is a single sentence, with no usage steps or robot test results. | Texas Aimbots (Texas A&M University) |  |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Robot-view recording of Texas A&M vs Virginia Tech at RMUL 2023](https://www.youtube.com/watch?v=WkwWFsZaGCE) `EN` | video | Video of the Texas A&M vs Virginia Tech match at RMUL 2023, recorded from the robot's point of view. Lets new operators see what a driver sees in a North American match. | Texas Aimbots (Texas A&M University) · 2023 | [vs NUS](https://www.youtube.com/watch?v=oo6Ll5yXEbw) · [vs Purdue](https://www.youtube.com/watch?v=0a998oh6FA8) · [vs CU Boulder](https://www.youtube.com/watch?v=bcJr91DpB1Q) · [vs NU](https://www.youtube.com/watch?v=oc4RICCB7Sk) · [vs UCSD](https://www.youtube.com/watch?v=OgqKX7wMhmc) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Texas Aimbots autonomy entry test: find red LEDs in a video, then solve PnP](https://github.com/TAMU-Robomasters/Autonomy-Interview-Challenge) `EN` | template | Python take-home test with a supplied video, calibration folder and PnP sample. Applicants open the clip in OpenCV, draw rotated boxes around red LEDs, then print the panel center position in cm from those boxes. Each step links a tutorial. | Texas Aimbots (Texas A&M University) · 2027 | [Embedded challenge](https://github.com/TAMU-Robomasters/Embedded-Interview-Challenge) |
| ⭐ [Texas A&M Aimbots PCBWay sponsorship pitch](https://www.pcbway.com/project/sponsor/Texas_A_M_Aimbots_04c3e852.html) `EN` | website | PCB sponsorship request posted in October 2025. Introduces the contest, team, robots and results, then four board projects: supercapacitor system (H-bridge, current may exceed 15 A), CAN power sensor, Jetson power bypass and breakout boards. | Texas Aimbots (Texas A&M University) · 2026 |  |
| [Texas Aimbots subteam structure](https://www.texasaimbots.com/overview) `EN` | website | How a team founded in 2018 splits its work: six hardware subteams (one per robot type), firmware, software, electrical and marketing. Electrical designs supercap chargers and DC-DC converters; firmware and software share the sentry. | Texas Aimbots (Texas A&M University) |  |
| [Texas Aimbots support page: giving through a university foundation](https://www.texasaimbots.com/support-us) `EN` | website | Shows how one team takes tax-deductible gifts through the Texas A&M Foundation by card or check, with step-by-step donor directions and a reminder to use employer matching. A simple model for teams without their own nonprofit. | Texas Aimbots (Texas A&M University) |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Goose-Eyes: Texas A&M autonomy code base for 2026-27](https://github.com/TAMU-Robomasters/Goose-Eyes) `EN` | code | Early-stage Python code for Jetson Orin (JetPack 7), built as dora nodes and dataflow graphs. The README lists only a camera publisher and subscriber so far. Uses a pixi environment with partial macOS and x86_64 Linux support, plus a MkDocs site. | Texas Aimbots (Texas A&M University) · 2027 | [Docs site](https://tamu-robomasters.github.io/Goose-Eyes/) |
| [Texas Aimbots (Texas A&M) team site and social accounts](https://www.texasaimbots.com/) `EN` | website | Site of the Texas A&M team, set up in fall 2018. Covers all six robot types, the subteams, results by year and posts on the 2023 standard, hero and sentry builds. Instagram and LinkedIn are in the links. | Texas Aimbots (Texas A&M University) · 2026 | [Subteams](https://www.texasaimbots.com/overview) · [History](https://www.texasaimbots.com/history) · [Build news](https://www.texasaimbots.com/news) · [GitHub](https://github.com/TAMU-Robomasters) · [YouTube (match POV videos)](https://www.youtube.com/channel/UCsIyDAdrtFghQYCQ0ALalTA) · [Project page](https://www.instagram.com/texasaimbots/) |
| [Texas Aimbots official accounts](https://www.youtube.com/channel/UCsIyDAdrtFghQYCQ0ALalTA) `EN` | community | YouTube channel of the Texas Aimbots, linked from the team website along with an Instagram account. | Texas Aimbots (Texas A&M University) | [Instagram](https://www.instagram.com/texasaimbots/) |

## Events and results

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Texas A&M wins 1v1 and places third in 3v3 at RoboMaster North America 2023](https://news.engineering.tamu.edu/news/2023/07/26/texas-am-robomasters-robotics-team-awarded-at-international-event/) `EN` | article | University news story on the July 7-9, 2023 regional in Seattle, where Texas A&M faced 18 universities from six countries. Describes the 1v1 and 3v3 formats and mentions a 140-member team. | Texas Aimbots (Texas A&M University) · 2023 |  |
| [Texas A&M wins 1v1 and takes third in 3v3 at the 2023 North American regional](https://engineering.tamu.edu/news/2023/07/texas-am-robomasters-robotics-team-awarded-at-international-event.html) `EN` | article | School news on the July 7-9, 2023 event in Seattle, where the team faced 18 universities from six countries. Texas A&M won 1v1 for the first time and placed third in 3v3. Notes the team was founded in 2018 and had 140 members. | Texas Aimbots (Texas A&M University) · 2023 |  |
| [Texas Aimbots place second in 3v3 at RoboMaster North America 2022](https://engineering.tamu.edu/news/2022/07/texas-aimbots-place-second-at-2022-robomaster-competition.html) `EN` | article | School news on the June 25-27, 2022 event hosted at Texas A&M, with 15 universities from three countries. The team was undefeated until the final against the University of Washington. A late robot cut driver practice to a few weeks. | Texas Aimbots (Texas A&M University) · 2022 |  |
| [Texas Aimbots explainer: ARC Championship compared with RMUC](https://www.texasaimbots.com/about-the-competition) `EN` | website | Short introduction for newcomers. ARC has a 1v1 battle, a 3v3 battle and an engineer challenge, while the Chinese championship is a 7v7 battle with seven robots per team. | Texas Aimbots (Texas A&M University) |  |
| [Texas Aimbots history: competitions and results, 2019 to 2025](https://www.texasaimbots.com/history) `EN` | website | Milestones with photos: RMUC trips to Shenzhen, two 1v1 titles and several 3v3 podiums at RMUL, and hosting the first two RMNA events at Texas A&M. The page layout makes some years hard to match to results. | Texas Aimbots (Texas A&M University) |  |
| [Texas A&M hosts RoboMaster North America 2022 at its student center](https://engineering.tamu.edu/news/2022/06/robomaster-competition-hosted-at-memorial-student-center.html) `EN` | article | University notice for the June 25-27, 2022 event at the Memorial Student Center, with 18 universities, six of the teams from Italy and Canada. Explains the contest to the public and gives the schedule and stream link. | Texas Aimbots (Texas A&M University) · 2022 |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Texas Aimbots 2023 robot write-ups: Standard, Hero and Sentry](https://www.texasaimbots.com/news) `EN` | article | Three August 2023 articles. Standard: double barrel, two-motor yaw. Hero: omni-wheel X-drive, kicker wheel, relocated hopper. Sentry: first ground version, sharing the Hero's X-drive, with a double-barrel turret. No CAD files. | Texas Aimbots (Texas A&M University) · 2023 | [Meet the 2023 Standard](https://www.texasaimbots.com/news/august-2023-newsletter-meet-the-standard) · [Meet the 2023 Hero](https://www.texasaimbots.com/news/august-2023-newsletter-meet-the-hero) · [Meet the 2023 Sentry](https://www.texasaimbots.com/news/august-2023-newsletter-meet-the-sentry) |
| [Texas Aimbots (Texas A&M) YouTube channel](https://www.youtube.com/@TexasAimbots) `EN` | website | Eighteen videos from 2019 to 2023. Includes the 2023 standard robot reveal, highlights of the team's 1st place in 1v1 at RMUL 2023, a film of the 2021 league it hosted, a lab tour and early drivetrain and turret tests. | Texas Aimbots (Texas A&M University) | [2023 standard robot reveal](https://www.youtube.com/watch?v=uC7ffGV5Bmc) · [RMUL 2023 1v1 semifinal and final highlights](https://www.youtube.com/watch?v=brCY652yTNw) · [RMUL North America 2021 film](https://www.youtube.com/watch?v=RGTrpJQ_EDs) · [Lab tour](https://www.youtube.com/watch?v=4WLfKfXntbE) |
| [Texas Aimbots robot lineup: images and roles of six robot types](https://www.texasaimbots.com/the-robots) `EN` | website | Images and plain-English role summaries for standard, hero, sentry, engineer, dart and a 33 lb drone with a turret underneath. Helpful for explaining the robots to new members. No CAD downloads. | Texas Aimbots (Texas A&M University) |  |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [BALL-E: early ROS 2 code for a robot that picks up projectiles](https://github.com/TAMU-Robomasters/BALL-E) `EN` | code | Early prototype meant to help collect fired projectiles. Holds a ROS 2 workspace, Python IMU and motor test scripts, and a recorded ROS bag from January 2025. Three commits and no README. | Texas Aimbots (Texas A&M University) |  |
| [Discord bot for a team 3D print queue](https://github.com/CarterCummings/TAMURobomasters-Discordprintbot) `EN` | code | Single-file Python Discord bot that queues 3D print jobs, written for the hero group at TAMU Robomasters. No README or setup notes; last updated December 2022. | Texas Aimbots (Texas A&M University) |  |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Texas A&M RoboMasters (Texas Aimbots) GitHub organization](https://github.com/TAMU-Robomasters) `EN` | code | Main repo aimbots-dev is Taproot-based C++ firmware (GPL-3.0). Others cover the 2026-27 autonomy code, older vision code, a 2D Monte Carlo localization simulator with A* path finding, ESP32 sensor devices and interview challenges. | Texas Aimbots (Texas A&M University) | [aimbots-dev firmware](https://github.com/TAMU-Robomasters/aimbots-dev) · [Goose-Eyes (2026-27 autonomy)](https://github.com/TAMU-Robomasters/Goose-Eyes) · [cv_main (old vision code)](https://github.com/TAMU-Robomasters/cv_main) · [localization_sim](https://github.com/TAMU-Robomasters/localization_sim) · [ESP32 devices](https://github.com/TAMU-Robomasters/Aimbots-ESP32-Devices) · [sentry-nav](https://github.com/TAMU-Robomasters/sentry-nav) |
