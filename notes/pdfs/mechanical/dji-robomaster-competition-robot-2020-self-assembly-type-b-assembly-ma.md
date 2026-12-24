# DJI RoboMaster Competition Robot 2020, Self-Assembly Type B: Assembly Manual

<!-- source: https://github.com/yaofen99/Robomaster_DJI -->
<!-- section: mechanical/infantry -->
<!-- about: DJI's 2019 step-by-step assembly manual for the 2020 Type B mecanum robot kit, with parts list, screw key, numbered step drawings and cable table. -->

DJI's official build manual (October 2019) for its 2020 Type B robot kit, a 17 mm mecanum robot with a two-axis gimbal. It is mostly numbered step drawings with screw callouts. It is old: check referee module versions and build rules against the current season before copying anything.

[Chinese PDF](https://raw.githubusercontent.com/yaofen99/Robomaster_DJI/main/RoboMaster%20%E7%AB%9E%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%202020%E8%87%AA%E7%BB%84%E8%A3%85%E7%89%88%20B%E5%9E%8B-%E8%A3%85%E9%85%8D%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/yaofen99/Robomaster_DJI) · 38 pages · DJI RoboMaster (official) · 2020

## Key points

- The build runs through 60 numbered drawings in five stages: upper chassis, lower chassis, shooter, gimbal, then full assembly. Because parts are labeled by code (A-01 to D-26) and screws by number, the drawings are usable without reading Chinese.
- Drive: four M3508 gearmotors with C620 ESCs, two left-hand and two right-hand mecanum wheels, and a TB47S battery with its holder.
- Gimbal: one GM6020 motor each for yaw and pitch. The manual says to set motor IDs before installing them, and gives the same warning for the C620 ESCs.
- Shooter: two SNAIL 2305 brushless motors on C615 ESCs. Route the SNAIL motor wires through their hole before mounting the motors. The kit's single M2006 P36 gearmotor and C610 ESC go in later, during the gimbal stage.
- Electronics: one Type C development board, two Center Board 2 power boards (one on the chassis, one on the yaw axis), a DR16 receiver, and UV light boards with a constant-current driver. The receiver and driver are fixed with 3M adhesive.
- The wiring table is a handy reference for cable lengths. Chassis: XT30 at 500 mm and 150 mm, CAN at 710 mm. Gimbal: XT30 at 100 to 400 mm, CAN at 80 to 360 mm.
- Fasteners are socket head cap screws from M1.6x5 to M5x40, mostly M3. The manual asks for threadlocker on every screw, locknuts where shown, and slow, even pressing with no forcing.
- Referee modules in the kit: MC02 main controller, PM01 power management, FI02 field interaction, SM01 speed monitor, LI01 light bar, four AM02 armor modules, and VT02/VT12 video link. The UWB module was to be issued before matches.
- Limits: apart from a number beside a few part codes that looks like a length, such as A-03 (312), the text gives no part dimensions, materials, CAD files, firmware or tuning advice. Use it to study layout, assembly order and cable routing, not to machine parts.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Kit contents: motors, ESCs, boards, referee modules |
| 5-10 | Custom part codes A-01 to D-26 with quantities |
| 11 | Assembly rules, screw key, bearings, nuts, cable length table |
| 12-15 | Stage 1: upper chassis, armor and referee modules (steps 1-12) |
| 16-20 | Stage 2: lower chassis, wheels, battery, ESCs, power module (steps 13-28) |
| 21-24 | Stage 3: shooter, speed monitor, UV board, main controller (steps 29-37) |
| 25-30 | Stage 4: gimbal, yaw and pitch motors, receiver, video link (steps 38-56) |
| 30-32 | Gimbal wiring |
| 33-34 | Stage 5: full robot assembly (steps 57-60) |
| 35-36 | Chassis-to-gimbal wiring |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
