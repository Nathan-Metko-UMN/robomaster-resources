# Nanchang University Passion: Engineer Robot Technical Document (RM2019)

<!-- source: https://bbs.robomaster.com/article/6376 -->
<!-- section: mechanical/engineer -->
<!-- about: 2019 engineer robot design with a mecanum-plus-track chassis that climbs 200 mm steps in about 2 s each and a one-flip pneumatic ammo box gripper. -->

Mechanical design write-up of the 2019 engineer robot by Team Passion, Nanchang University. It covers a wheel-plus-track chassis that climbs 200 mm steps and a gripper for ammo boxes. It is old: the ammo box task and field it was built for belong to the 2019 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/21/155843vrrknor9tg8ttrwr.attach/%E5%8D%97%E6%98%8C%E5%A4%A7%E5%AD%A6Passion%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/6376) · 31 pages · Passion, Nanchang University · 2019

## Key points

- Chassis idea: four mecanum wheels drive, and four short powered tracks sit just inside them. The tracks lift the body until each wheel center is above the 200 mm step edge, then the wheel takes over, so the robot keeps moving instead of stopping at each step.
- Key chassis sizes: 500 mm between front and rear wheels, 76.25 mm wheel radius, 195 mm front track arm. MATLAB plots drove the choice: beyond 500 mm, extra length barely reduces body tilt, which peaks at 21.8 degrees.
- Track drive: a dual-shaft 24 V motor (130 W rated output) turns the left and right pulleys together through a homemade clamp-plate rigid coupling and keyed shafts. The team estimated each pulley set needs at most about 120 N.
- The first chassis climbed only 150 mm. Fixes: front pulley center raised above 200 mm, a tensioning idler added, wide high-friction rubber bands glued to the timing belts, and a run-up of about 10 cm. Each 200 mm step then took about 2 s.
- Gripper: air cylinders clamp the box between plates that pivot up to 17 degrees. The box hangs upright as the arm turns, so it leaves its 100 mm deep slot in one flip without a separate lift. Bolts and weights return the plates by gravity.
- The gripper tolerates about 30 mm of chassis position error either way. A direct-drive motor does the flip and also throws empty boxes forward or backward; the team reports no box stuck in a match.
- Upper platform: three SMC cylinders lift 175 mm, two more extend 250 mm, and a motor with rack and pinion moves sideways 650 mm. One chassis stop reaches five boxes below the island.
- Swapping aluminum square tube and fiberglass plate for carbon fiber plate and tube in the upper structure greatly reduced shaking during box pickup.
- Match results were modest. In the single-event challenge it took 2 min 8 s for two boxes on the island and three below, a second prize. Step climbing was rarely needed in matches, and a long run-up stripped the climbing gearbox teeth.
- Admitted faults: heavy chassis, high center of gravity with tip-overs on descents, a tip-over risk if the tracks are switched on by accident near obstacles, slow pickup, and 2-3 projectiles left behind unless the ammo door is cycled twice.
- Schedule lesson: design began in October 2018, but the final version was ready only in early May 2019. That left too little time for control tuning, reliability tests and operator practice, and there was no real field to test on.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements and module layout |
| 5-8 | Step-climbing options compared and the wheel-track concept |
| 8-10 | Gripper concept and three-axis platform choice |
| 11-14 | Chassis geometry calculations |
| 14-16 | Track drive motor, shafts and chassis layout |
| 16-19 | Gripper flip radius, pivot angle and sizes |
| 20-22 | Three-axis platform, ammo bin and cameras |
| 22-24 | Finite element checks of pulley shaft and wheel side plates |
| 25-27 | Build history and climbing fixes |
| 27-28 | Driving modes, tests and match results |
| 29-30 | Known problems and planned improvements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
