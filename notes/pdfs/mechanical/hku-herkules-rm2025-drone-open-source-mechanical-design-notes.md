# HKU HerKules RM2025 drone: open-source mechanical design notes

<!-- source: https://bbs.robomaster.com/article/803420 -->
<!-- section: mechanical/drone -->
<!-- about: HKU HerKules 2025 drone: 13 kg carbon tube and printed-joint frame, six TB47S batteries, gooseneck gimbal, crash results and a parts cost table. -->

Design write-up of the University of Hong Kong HerKules drone for the 2025 season, by its only mechanical designer, dated August 2025. It was built around the 2025 rules (13 kg limit, no mid-match reload), so check the current rules. It did not pass the complete-form review and flew few tests.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/18eabfb526d4418baf7d9bebfa4f6e561756101672853/%E9%A6%99%E6%B8%AF%E5%A4%A7%E5%AD%A6HerKules%E6%88%98%E9%98%9FRoboMaster2025%E8%B5%9B%E5%AD%A3%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E7%BB%93%E6%9E%84%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/803420) · 14 pages · HerKules, The University of Hong Kong · 2025

## Key points

- Specs: 1449 x 1449 x 691 mm, 13.0 kg empty with batteries but without the referee system, 25 rounds/s rated fire rate, gimbal yaw +/-61 deg and pitch -35 to +10 deg, A3 flight controller, Jetson Orin NX for auto-aim.
- Propulsion: four reused Hobbywing X6 Plus motors, stripped of their housings to save weight, with one-piece 24-inch carbon propellers (2480) in place of the stock folding ones.
- Power: six TB47S batteries replace the 2024 layout of four TB48S plus one TB47S, which overloaded the flight packs and made the drone lose height at low charge. The goal was to hover for the whole match.
- Frame: an X layout plus an outer frame of carbon tubes and 3D-printed joints, inspired by the DJI T70 farm drone. Arms are 30 mm tubes with 1 mm wall in off-the-shelf clamps. It is light, cheap and leaves room for hands and tools.
- Printed joints act as fuses. In two test crashes the landing gear joints broke, plus one propeller in the crash without guards, while the gimbal, landing gear tubes and upper frame survived. The cost is landing gear that flexes sideways.
- Print advice: plain PLA was enough for the frame and propeller guard joints. The author warns against ABS and PLA-CF there because they crack, and shows which print orientation avoids splitting along layers.
- The one-piece propeller guard weighs about 1.2 kg and comes off with 12 screws. It also lets the drone stand on its side for storage and carrying.
- Gimbal: about 2 kg with gooseneck ammo feed, GM6020 yaw motor and LK 4010 pitch motor. POM feed walls did not slide well and Teflon tape wore out, so small 2 x 5 x 2.5 mm bearings now line the path.
- A 5 mm carbon fiber plate holding the pitch motor twisted and hurt pitch accuracy. A CNC part fixed it.
- Magazine: 1 mm cut-out carbon fiber plate covered with PC tape. It holds about 1,700 projectiles, but only about 1,500 are usable because a chute to guide them down was left out to save weight. The feeder wheel is based on a Shanghai Jiao Tong University design.
- Cost: about 7,469 RMB for the drone, or 4,314 RMB without reused parts. Screws, the main controller, the reused A3 flight controller and some competition motors are not counted. The author would use fiberglass plate for the magazine to save more.
- Admitted problems: weight sits right at the 13 kg limit, wiring is messy, the DJI Guidance positioning unit was never installed, and the gimbal should aim further down. A one-piece power distribution board is planned.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Goals and 2025 rule changes |
| 4 | Requirements, motor choice and battery layout |
| 5 | Frame, propeller guard, feeder wheel and gimbal concepts |
| 6 | Spec table and photo of the real drone |
| 6-8 | Frame, landing gear, battery mount and magazine |
| 8-9 | Arms, motor mounts and propeller guard |
| 9 | Gimbal, ammo feed and motor choices |
| 9-10 | Print material, print orientation and screws |
| 10-11 | Power distribution board, 48 V to 24 V module, adapter cable |
| 11-13 | Cost-saving methods and parts cost table |
| 13 | Known problems and next steps |
| 14 | Links to the open-source designs it borrows from |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
