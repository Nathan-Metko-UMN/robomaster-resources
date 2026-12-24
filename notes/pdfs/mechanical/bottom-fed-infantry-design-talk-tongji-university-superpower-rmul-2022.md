# Bottom-Fed Infantry Design Talk, Tongji University SuperPower, RMUL 2022 Jiangsu exchange

<!-- source: https://bbs.robomaster.com/wiki/697214/8879 -->
<!-- section: mechanical/feeder -->
<!-- about: Tongji SuperPower's 2022 slides on a bottom-fed infantry robot: feed path through the slip ring, chassis packaging, path lengths and jam testing. -->

Slides from a 2022 talk by Tongji University's SuperPower team on its infantry robot with the magazine in the chassis. They cover why the team left top feed, how projectiles pass through the yaw axis, and where jams occur. The talk is from the 2022 season, so check size and build limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/23/220723dzya4ddnwgr9zq3b.attach/%E7%AC%AC%E4%B8%89%E6%9C%9F%20%E4%B8%8B%E4%BE%9B%E5%BC%B9%E6%AD%A5%E5%85%B5%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8879) · 20 pages · SuperPower, Tongji University · 2022

## Key points

- Top feed (magazine on the pitch axis) is simple, short and easy to refill, but the pitch center of mass moves as projectiles are loaded and fired. The shift can exceed what the PID loop can correct.
- The team thought mid feed (magazine on the yaw axis, as on the official infantry) was the best option in theory. Several of its own versions worked poorly, so it chose bottom feed, helped by hero bottom-feed designs maturing at the time.
- Bottom feed gives a simple gimbal, low center of mass and low yaw inertia. The costs are a long feed path full of projectiles that cannot be fired, a crowded chassis, and harder refilling because projectiles can bounce out of the magazine.
- Projectiles pass straight through the bore of a 12-wire slip ring (20 mm inner, 69 mm outer diameter), with yaw driven by a timing belt. The pulley needs cutouts for wiring, and the part joining it to the slip ring rotor is the weakest, so make it strong.
- The chassis frame is two layers of large-section aluminum tube in a nine-cell grid, for bending stiffness and internal height. The wheel modules still take so much room that wiring space is too small. The team suggests hub motors, or 3508 motors inside the mecanum wheels.
- Feed path length is about 210 mm in the chassis including yaw (about 12 projectiles) plus about 224 mm in the gimbal (about 13). That is about 434 mm in total, holding 25 projectiles.
- The joint between the chassis magazine and the yaw feed path is assembled last, so chassis and yaw errors add up there and alignment is difficult. The team smooths joints and corners with small bearings and tapered bores.
- A sliding chute ahead of the friction wheels keeps the feed path length constant as pitch moves. It is the weakest part of the gimbal, needs pitch hard stops to protect it, and still tends to jam at maximum elevation.
- To leave fewer projectiles stranded, shorten the path. The team estimates that the center-feed layout open-sourced by Beijing Institute of Technology would save about 100 mm, or about 6 projectiles.
- To balance pitch, the 6020 motor sits at the rear of the pitch assembly and drives through a linkage. Poorly placed base bolts make the yaw joint hard to assemble. An earlier gimbal had a folded feed path that held too many projectiles, and its flexible parts caused jams.
- Find jams by testing in stages: chassis path, then chassis plus yaw or the gimbal path alone, then the whole robot. Usual causes are segment joints, corners, single-shot stop bearings set too close, and parts that flex.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Top, mid and bottom feed compared |
| 8 | Why the team chose bottom feed |
| 10 | Yaw axis: hollow slip ring and timing belt |
| 11-12 | Chassis frame, packaging and planned changes |
| 13 | Chassis feed path and assembly problem |
| 14 | Gimbal feed path, sliding chute, total length |
| 15 | Gimbal layout and pitch balancing |
| 16-17 | Reducing projectiles left in the feed path |
| 18 | How to find and prevent jams |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
