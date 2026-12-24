# Tianjin University Beiyang Mecha: hero gimbal with serpentine ammo feed, 2022-2023 seasons

<!-- source: https://bbs.robomaster.com/article/9624 -->
<!-- section: mechanical/hero -->
<!-- about: Hero gimbal design notes from Tianjin University covering a serpentine ammo feed, two-stage friction wheels, yaw and pitch drives, and the failures found in use. -->

Design notes by the hero gimbal designer of Tianjin University's Beiyang Mecha team, posted with the open CAD. They mainly cover the 2022 repechage gimbal, which never played a match, plus a short section on the 2023 version. Check dimensions and limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202403/10/142129ph90tnw5vwk000td.attach/%E5%A4%A9%E6%B4%A5%E5%A4%A7%E5%AD%A6%E5%8C%97%E6%B4%8B%E6%9C%BA%E7%94%B222%E8%B5%9B%E5%AD%A3%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BA%E4%BA%91%E5%8F%B0%E5%BC%80%E6%BA%90%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9624) · 11 pages · Beiyang Mecha, Tianjin University · 2022

## Key points

- Serpentine ammo feed: a chain of small hinged links replaces a continuous tube, so a large pitch change is split into small rotations and the feed path length problem during pitching is solved. The idea came from the snake-bone joint of a surgical endoscope.
- Link details: 3x6x2.5 mm bearings guide the projectile, and the two mounting holes that join neighboring links are 17 mm apart. The bearings sit loosely on M3 rivet rods, so a passing projectile can push them aside instead of jamming.
- Tuning the chain: too few links or too short a hole spacing locks the links and cuts the pitch range. Link count and spacing also set the chain's shape, which can create dead points that jam projectiles. The author tuned this by 3D-printed trial and error, not simulation.
- Admitted failure: link pins were held with hot glue, and the chain broke at a link joint during inspection at the 2022 Central regional in damp weather. Tongji University later suggested cotter pins, which replaced the glue in 2023.
- Admitted failure: 2 mm guards with cutouts under 15 mm let small projectiles wedge between guard and chain, and the hero could not pitch for one match. Later tests without guards did not jam. Solid guards were then used to protect the printed links from impacts. The 2023 aluminum links run without guards.
- Two-stage friction wheels: the first stage runs just fast enough to pass the projectile and steady its entry angle and speed, and the second accelerates it. The stages are 90 mm apart, found with printed barrels and not claimed to be optimal.
- Two-stage drawbacks: much more vibration than a single stage, so the shooter must be stiff, and more sensitivity to temperature. Spread was clearly smaller after running the wheels for a while before inspection. No spread figures are given.
- Friction wheels supported at both ends were tried on 3508 motors, but the chosen outer bearings failed at high speed. The author advises picking bearings rated for the speed. The video link is tilted relative to horizontal to suit lob shots from the sniper point.
- Drive layout: yaw uses a 6020 motor, timing belt, crossed roller bearing and slip ring around the ammo tube. Pitch uses a parallel four-bar linkage with the 6020 mounted at the rear to balance the front-heavy shooter, and the link set 5 degrees off horizontal at level pitch.
- The 2023 gimbal went back to single-stage friction wheels. It was meant as a test version but became the match robot. It adds an aluminum wheel base on carbon fiber plate, keyed to the barrel for stiffness and alignment. Its gravity compensation mechanism did not work well.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Background and photos of the 2022 and 2023 heroes |
| 4 | Yaw drive: slip ring, crossed roller bearing, belt |
| 5 | Gimbal support frame |
| 5-6 | Pitch four-bar linkage and hard stops |
| 6-8 | Serpentine ammo feed: design, failures, tuning |
| 8-9 | Two-stage friction wheel shooter |
| 9-10 | 2023 gimbal and shooter changes |
| 10-11 | Credits, and why the chassis is not shared |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
