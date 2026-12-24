# SJTU Jiaolong RM2025 serial-leg balancing infantry: mechanical design notes

<!-- source: https://bbs.robomaster.com/article/803691 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Design report on SJTU Jiaolong's serial-leg balancing infantry: leg linkage choice, 360° hip, wheel gearbox, quick-release gimbal and version history. -->

Mechanical design report by the Jiaolong team of Shanghai Jiao Tong University, dated August 2025, on its serial-leg balancing infantry. It covers why the team left parallel legs, the leg, hip, wheel, chassis and gimbal design, and the versions built across the 2024 and 2025 seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c5e2c5c3b5bf4ae5a519c1b5ee0482ec1758112389778/RM2025%E4%B8%B2%E8%81%94%E8%85%BF%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90%20-%E4%B8%8A%E6%B5%B7%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6%20%E4%BA%A4%E9%BE%99%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/803691) · 26 pages · Jiaolong, Shanghai Jiao Tong University · 2025

## Key points

- Why a serial leg: one thigh and one shank leave room for the wheel to touch a step first, then the leg retracts and lifts the body over. A hip that turns 360° also lets the robot right itself after a fall. Jumping steps with the 2023 parallel leg was too unreliable to use much in matches.
- Three leg linkages were compared by motor load. The simplified linkage was built but controlled poorly, with uneven load on the two joint motors as the suspected cause. The open chain was dropped because 360° rotation was hard. The final similar-linkage leg solves like a five-bar with zero hip motor spacing.
- Leg sizing: the thigh is shorter than the shank so the knee clears the ground in a squat. A smaller thigh-to-shank ratio also cuts motor load from support force and gives the joint motors more travel during a jump.
- Leg build: a hollowed one-piece carbon fiber plate, a knee made from only four types of machined aluminum part, and paired cup-and-cone style bearings for axial and radial load. The hip uses a chain drive, tensioned by slotted motor holes and wedge-shaped printed parts.
- Hip axle: nested two-stage shafts with a through-bore slip ring on the shaft that carries the side armor plate. In 2024 the 20 mm slip ring bore forced a thin shaft that twisted in collisions. A custom 30 mm slip ring in 2025 made it stiffer and eased wiring.
- Wheel gearbox: planet gear bearings were the weak point and could burst under extreme load. For 2025 the bearings moved to between the steel pins and the housing, so larger ones fit. Smaller planet gears raised the reduction ratio from 13.3 to 16.3.
- Frame: aluminum square tube with 1 mm walls, about 2 kg. Cantilevered carbon fiber plates flex first in a ramp jump impact and protect the tubes. The guide wheel mounts went from fixed to hinged over three versions and now rarely need replacing.
- Quick release: the 2024 gimbal was held by 4 screws, but wiring still made service take over 1 hour. In 2025, connectors (XT30, DB9) moved to the sides of the magazine and two PCBs gathered the signal and power lines. The gimbal now separates within 5 minutes.
- Gimbal: ammo feeds from the chassis through a gooseneck path, for low and steady inertia. Listed costs are a higher jam risk, a through-bore yaw slip ring and pitch wiring that wears out from twisting. Magazine capacity grew from 600 to about 950 projectiles.
- Gimbal targets, stated as requirements and not test results: up to 20 Hz fire without jams, and 100% hits on a small armor plate at 5 m and a large one at 8 m. The shooter is mostly carried over from the 2023 balancing infantry.
- The 2024 national finals version cut mass from 23 kg to under 20 kg and added self-righting. The 2025 version added ToF distance sensors beside the front armor plate for automatic jumping, held by printed parts and acrylic because their connectors came loose easily.
- Open problem: the Type-C link to the onboard computer on the gimbal head. A printed clamp made it fairly stable, but the team advises looking for a better solution.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Reasons for the serial leg and the bottom-feed gimbal |
| 5-7 | Leg linkage options and load calculations |
| 7-8 | Gimbal options compared; shooter choice |
| 8-10 | Leg structure, knee and link length choice |
| 10-11 | Hip axle, chain drive and slip ring |
| 11-12 | Wheel module and gearbox, 2024 and 2025 |
| 12-15 | Chassis targets, frame, layout and ToF mounting |
| 15-16 | Gimbal quick release, wiring and PCBs |
| 17-18 | Impact protection and guide wheels |
| 18-20 | Gimbal targets, magazine and yaw axis |
| 20-22 | Gimbal frame, head and onboard computer cable clamp |
| 22-26 | Version history from jump rig to 2025 national finals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
