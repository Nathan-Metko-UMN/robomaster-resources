# DJI RMUC 2024 Robot Building Specifications V2.0, comparison edition (V1.2 vs V2.0)

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/robot-spec -->
<!-- about: Official RMUC 2024 robot building rules V2.0 set side by side with V1.2: size, weight, power, armor and referee module mounting limits. -->

DJI's official 2024 robot building rules, V2.0 (4 July 2024), with the older V1.2 page placed before each matching V2.0 page so changes can be spotted. It applies to RMUC 2024; RMUL 2024 stayed on V1.1.1. Later seasons have their own specs, so use it for history and design background only.

[Chinese PDF](https://raw.githubusercontent.com/SUT-DTS/DJI-database/main/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/2024/RMUC/RMUC%20%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83V2.0%20%E5%AF%B9%E6%AF%94%E7%89%88%EF%BC%88%E5%A4%96%E5%8F%91%EF%BC%89.pdf) · [Repo](https://github.com/SUT-DTS/DJI-database) · 203 pages · DJI RoboMaster Organizing Committee · 2024

## Key points

- V2.0 changes listed in the log: surface gloss, laser safety class, robot paint colors, drone guard pole and navigation lights, a new drone safety rope rule, and positioning module mounting.
- Paint (S37): V1.2 banned the opposing side's color outright. V2.0 allows up to 4 areas in that color, each no larger than 60 x 60 mm.
- Weight limits exclude the referee system but include batteries: hero and engineer 35 kg, infantry and sentry 25 kg, drone 15 kg, dart launcher 25 kg, dart 0.35 kg without its 0.02 kg trigger device.
- Start / maximum extended size in mm: hero 800 cube / 1200 cube; engineer 600 cube / 1200 x 1200 x 1100; infantry 600 x 600 x 500 / 800 cube; sentry 700 cube / 800 cube. The drone may be up to 1700 x 1700 x 800.
- Ground robots are limited to 265 Wh and 30 V; the drone gets 800 Wh and 52 V. Supercapacitors on hero, infantry and sentry are capped at 2000 J nominal and 2200 J measured.
- Chassis wiring must stay separate from gimbal and shooter power. Boards on the two sides may only share signal wires of 24 AWG or thinner, with 50 mA total at most. Bypassing the power management module for chassis power is banned.
- Armor: the struck face's normal sits 75 degrees from vertical, direction error within 5 degrees, lower edge 60-400 mm above ground, plates within 100 mm of each other in height. Keep 105 degrees clear below and 145 degrees clear above and at the sides; one engineer plate may be partly blocked beyond set distances.
- Positioning module (S161): the bracket is tested with a 40 N push. V1.2 asked for no visible deformation; V2.0 instead allows up to 10 degrees of tilt. Keep it 100 mm from motors and magnets and 150 mm from the video link.
- Drone: full propeller guards must survive a 1.2 m/s wall impact and a 42 mm projectile at 12 m/s from 2 m. V2.0 replaces the older navigation light placement rule with a light strip shape over 1000 mm in both length and width, visible from above.
- Shooters: magnetic barrel materials are banned, and strong magnets may shift the speed module's angle reading by no more than 2 degrees. For the short barrel mount, insert 23 mm at most; an outer diameter near 21 mm is advised, since a loose fit widens spread.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Change logs for V1.2 and V2.0 |
| 24-39 | General rules: power, radio, lasers, looks, shooters, custom controllers |
| 40-45 | Use of open-source robots and what counts as a redesign |
| 46-55 | Hero, engineer and infantry limits; balancing infantry definition |
| 54-63 | Drone limits, propeller guards, safety rope, lights |
| 62-65 | Sentry limits |
| 64-77 | Dart and dart launcher |
| 76-81 | Radar station |
| 82-87 | Referee system overview and modules per robot |
| 87-107 | Main control and power management modules, wiring rules |
| 108-139 | Light bar and armor plate mounting, blocked zones, IDs |
| 140-157 | Speed module mounting and barrel dimensions |
| 156-169 | Field interaction module and video link |
| 168-175 | Positioning module |
| 174-187 | 17 mm UV charging device and supercapacitor module |
| 188-201 | Adapter part drawing and armor sticker drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
