# DJI RoboMaster Type A 2020 Self-Assembly Robot: assembly manual (November 2020)

<!-- source: https://github.com/6Fanjing/RoboMaster -->
<!-- section: mechanical/infantry -->
<!-- about: DJI's bilingual assembly manual for the 2020 Type A mecanum robot kit, with 60 build steps, screw and cable lists, and wiring order. -->

DJI's official build manual for its 2020 Type A kit, a mecanum-wheel robot with a 17 mm shooter. The text is already bilingual, so English readers can use it directly. It dates from November 2020; check referee module models and robot limits against current rules before copying it.

[Chinese PDF](https://raw.githubusercontent.com/6Fanjing/RoboMaster/main/RoboMaster%20%E7%AB%9E%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA2020%E8%87%AA%E7%BB%84%E8%A3%85%E7%89%88%20A%E5%9E%8B-%E7%94%A8%E6%88%B7%E8%A3%85%E9%85%8D%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/6Fanjing/RoboMaster) · 41 pages · DJI RoboMaster (official) · 2020

## Key points

- The build runs through 60 numbered steps in five stages: top of chassis, bottom of chassis, shooter, gimbal, whole robot. Callouts give the screw type and count; most of the content is in the drawings.
- Drive uses M3508 P19 gear motors with C620 ESCs on left- and right-handed mecanum wheels. Yaw and pitch each use a GM6020, an M2006 P36 with a C610 ESC is fitted in the gimbal stage, and SNAIL 2305 motors with C615 ESCs drive the shooter.
- The kit is incomplete by design. 29 glass fiberboard part numbers from the A, B, C and D groups are not supplied; page 13 lists them, and teams must make their own drawings from DJI's open-source 3D model.
- Teams must also supply the referee system modules (main controller MC02, power management PM02, armor AM02, speed monitor SM01, RFID, light bar, UWB, video link), the RFID cards and the charger AC cable.
- Set the motor IDs before mounting the GM6020 motors, the M2006 and its C610 ESC. The manual repeats this warning in the gimbal steps.
- Power layout: PM02 feeds two ESC Center Board 2 units over XT30 cables, 150 mm to the chassis board and 500 mm to the yaw-axis board. The yaw board then powers the Type C development board and both GM6020 motors.
- Signal layout: a 710 mm 3-pin UART cable links PM02 to the Type C board, and a 710 mm 2-pin CAN cable links the chassis center board to it. A 360 mm 4-pin CAN cable joins the yaw center board to the Type C board.
- Fasteners are 20 cap head screw types from M2x5 to M5x40, plus M2.5, M3 and M5 locknuts. DJI asks for thread-locking fluid on the screws and slow, even pressing with no excessive force.
- Two bearing sizes are used: four of 17 mm bore, 26 mm outside, 5 mm thick, and one of 20 mm bore, 27 mm outside, 4 mm thick.
- The 17 mm fluorescent projectile charger has two parts: a UV light plate fitted in the shooter stage, and an LED driver fitted in the gimbal stage and powered from any output port of ESC Center Board 2. Pass the SNAIL motor cable through its hole first.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Box contents: motors, ESCs, electronics, and which items teams supply |
| 6-10 | Pictures and quantities of parts A-01 to D-26 |
| 11 | English assembly notes, screw, bearing and nut types, cable table |
| 13 | Fiberboard parts not in the kit, and 3D model link |
| 15-18 | Stage 1: top of chassis, armor, light bar, main controller |
| 19-23 | Stage 2: bottom of chassis, wheels, battery, ESCs, PM02 |
| 24-27 | Stage 3: shooter, speed monitor, UV charger, Type C board |
| 28-33 | Stage 4: gimbal motors, feeder motor ESC, receiver, video link |
| 33-35 | Gimbal cabling steps |
| 36-37 | Stage 5: whole robot assembly |
| 38-39 | Final chassis and gimbal cabling steps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
