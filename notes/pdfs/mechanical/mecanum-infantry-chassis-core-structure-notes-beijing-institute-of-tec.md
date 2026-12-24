# Mecanum infantry chassis core structure notes, Beijing Institute of Technology, RM2022

<!-- source: https://bbs.robomaster.com/article/9286 -->
<!-- section: mechanical/chassis -->
<!-- about: Short design note on a light plate-built mecanum infantry chassis with linked suspension and quick-change wheel modules. -->

A two-page design note from the Beijing Institute of Technology open-source release of its RM2022 infantry robot. It explains the reasoning behind the mecanum chassis frame, linked suspension and wheel modules. It gives no masses, dimensions or test data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202303/04/232044e3mwe3szhetszt1a.attach/%E6%AD%A5%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BA%95%E7%9B%98%E6%A0%B8%E5%BF%83%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/9286) · 2 pages · Beijing Institute of Technology · 2022

## Key points

- Low chassis mass and rotational inertia come first: when spinning, the chassis turns while the gimbal stays still, and in translation both move together.
- The team looks at the whole inertia tensor. Yaw inertia should be small, and the off-diagonal terms should be near zero, because imbalance creates inertial forces that make spinning unstable.
- The frame is a light central box joined from plate stock. Plates reach out in four directions to form flat top and bottom surfaces for mounting other mechanisms. The top has a gimbal interface, and several holes let wiring into the body.
- Single plates run the full length from front to back for strength. Carbon tubes serve as swing-arm shafts: they connect the wheel modules, bear the weight of the body and stiffen the frame side to side.
- The four independent suspensions are joined by a linkage, so a load on one affects the others. The goal is at least three wheels on the ground on slopes and similar terrain.
- For the suspension to settle in one stable position, its potential energy needs a single minimum. A virtual-work check on a planar four-bar case shows the horizontal bar must be shorter than the distance between the fixed pivots (a double-rocker).
- The integrated wheel module is meant to fix the outward twisting seen with front and rear swing-arm suspension.
- Custom mecanum wheels use a carbon fiber plate as the key between motor and hub, which enlarges the D-shaped contact area. The plate's bolts are loaded in tension, avoiding the bolt shearing seen with machined couplings.
- One M5 bolt in the end of the motor shaft holds the shaft to the hub, so a motor can be swapped quickly.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Design goals, inertia reasoning and plate-built main frame |
| 2 | Linked adaptive suspension, stability condition and mecanum wheel module |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
