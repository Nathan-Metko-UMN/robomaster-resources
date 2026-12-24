# Hefei University of Technology Cangqiong team: infantry robot online review slides, 2021

<!-- source: https://github.com/DoongLi/Robomaster-skyteam -->
<!-- section: mechanical/infantry -->
<!-- about: Review slides for a first infantry prototype: chassis and gimbal design, two-board control layout, auto-aim and power rune flowcharts, and a 20-byte vision data frame. -->

Slides from Hefei University of Technology's Cangqiong (Skyteam) team for an online review of their first infantry prototype, covering mechanics, embedded control and vision. The file name suggests 2021. It is old, so check size, weight and power limits against current rules.

[Chinese PDF](https://raw.githubusercontent.com/DoongLi/Robomaster-skyteam/main/PPT-2021.pdf) · [Repo](https://github.com/DoongLi/Robomaster-skyteam) · 41 pages · Cangqiong (Skyteam), Hefei University of Technology · 2021

## Key points

- Listed infantry data: 20 kg or less, about 577 mm long, 542 mm wide and 527 mm high, wheelbase 386.61 mm, track 441.10 mm, center of gravity about 228 mm up, 150 projectiles on board, 60 degrees of gimbal pitch travel.
- The chassis is a welded aluminum square tube frame with a split two-layer floor of aluminum sheet metal and some carbon fiber plate. Armor wraps all the way around. The parallelogram independent suspension and wheel sets come from an open-source design.
- Easy servicing was a main goal: armor, frame and referee system are separate modules, outer panels come off quickly, the gimbal strips down in layers (base, support frame, magazine), and the floor has holes for wiring.
- They ran a static stress simulation in SolidWorks 2019 on the 6061 aluminum front floor plate, using 375 N for hitting a wall at 3 m/s. Added support posts kept peak stress below yield, and soft padding is planned where it bends most.
- Control is split over two boards. The A board runs the gimbal, feeder wheel, friction wheels and the onboard computer link; the B board runs the chassis and supercapacitor. They talk over CAN.
- Actuators: GM6020 motors for yaw and pitch, M2006 with C610 for the feeder wheel, 2312 motors with Skywalker ESCs for the friction wheels, and M3508 with C620 for the chassis. A microswitch detects each shot.
- Vision runs on a DJI Manifold 2 with a Daheng MER-139-210U3C camera. Armor detection separates color channels, finds and pairs light bars, checks with template matching, then picks the largest plate when several are seen. A YOLOv4 detector was also labeled and trained.
- Power rune code finds the fan blade by template matching and perspective transform, fits a circle to past armor centers, and rotates the hit point along it to predict the aim position.
- The computer-to-STM32 frame is 20 bytes: header 0xA5, command ID, CRC8, then pitch, yaw and distance as 32-bit floats, and five flag bytes (two unused). Command IDs choose red or blue auto-aim or power rune mode.
- The team says this version is built from open-source designs. Driving, shooting, feeding, gimbal rotation and laser aiming worked; the rest was still in testing, and a second-generation infantry was planned for the offline event.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Design goals, main dimensions and 3D model views |
| 7-11 | Chassis, gimbal, shaft layout, single-shot feeding and weight reduction |
| 12 | Stress simulation of the front floor plate |
| 13-14 | Quick-removal panels and wiring space |
| 16 | Hardware list and pin/peripheral assignment |
| 17-18 | Gimbal and chassis hardware block diagrams |
| 19-24 | Problems solved and key hardware designs (mostly images) |
| 25-26 | Firmware structure and flowcharts (images) |
| 28-30 | Vision overview and armor detection flow |
| 31-32 | Power rune detection and prediction flow |
| 33-34 | PnP angle solving |
| 35 | Serial frame between computer and STM32 |
| 37-38 | YOLOv4 labeling and training |
| 40 | Prototype photos and current status |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
