# Drone (aerial robot)

[Home](../README.md) › [Guides](README.md)

**In short:** For 2027, build a small, fully automatic, fully guarded quadcopter that rams targets; shooters are no longer allowed<sup>[1](https://bbs.robomaster.com/article/1969149) [2](https://bbs.robomaster.com/article/1969149)</sup>. Published plans weigh about 168 to 184 g, and most use 2-inch propellers<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432) [4](https://bbs.robomaster.com/wiki/78920236/1990287) [5](https://bbs.robomaster.com/wiki/79795306/2006034)</sup>. Get one drone to take off, hit, return and land before you add more drones or a hangar (the ground station that launches them)<sup>[6](https://bbs.robomaster.com/wiki/86858058/1988796)</sup>. The 2027 team numbers below are plans or bench tests, not match results.

## Start with this design

- **Size:** Plan for 110 to 120 mm per side and 170 g or less. A 100 mm outline hardly fits guarded 2-inch propellers<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.
- **Thrust:** Aim for total thrust of at least 1.8 times weight, measured with guards on. That is about 79 g per motor for a 175 g drone<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.
- **Battery:** Start with 2S (two cells in series). VGD (Chang'an University) found that 1S doubles the current and 3S weighs more<sup>[5](https://bbs.robomaster.com/wiki/79795306/2006034)</sup>. HERO (HIT Weihai) still chose 3S, at 350 mAh<sup>[7](https://bbs.robomaster.com/wiki/86243714/1991885)</sup>.
- **Electronics:** Use one board that combines flight controller and motor drivers. It weighs about 10 g, against 20 to 25 g for separate boards, but one burned driver scraps it, so carry a spare<sup>[5](https://bbs.robomaster.com/wiki/79795306/2006034)</sup>.
- **Guards:** Fit a separate ring around each propeller, so a hit does not scrap a one-piece cover<sup>[4](https://bbs.robomaster.com/wiki/78920236/1990287)</sup>. If you use netting, pull it tight and secure loose ends<sup>[8](https://bbs.robomaster.com/wiki/104016864/2152026)</sup>.
- **Flight time:** Expect about 107 to 160 s, by one team's estimate for a 3.33 Wh battery<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.

## Pick the motor by measured thrust

"1103" means a motor core 11 mm wide and 3 mm tall. KV is speed per volt.

| Motor and propeller | Thrust per motor | Verdict |
|---|---|---|
| 1102, 1.6-inch | 50 to 55 g, tested<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> | Too weak to fly<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> |
| 1103, 1.8-inch | 75 to 83 g, tested<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> | Only takes off and hovers<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> |
| 1103 17000KV, 2-inch | 65 g, tested<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> | Battery voltage sags<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> |
| 1103 13000KV, 2-inch | About 100 g, tested<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> | Workable; the press-fit propeller may slip, so replace it regularly<sup>[9](https://bbs.robomaster.com/wiki/78984133/2002946)</sup> |
| 1304 8000KV, 2-inch | About 250 g peak, listed<sup>[5](https://bbs.robomaster.com/wiki/79795306/2006034)</sup> | Most margin on paper; test it first |

Test with your own battery and guards, because both change the result.

## Design to these 2027 limits

These follow rules V1.0.0. Check the current manual before you order parts.

| Item | Limit | What to do |
|---|---|---|
| Size | From 150 to 249 g, side in mm = (0.3225 - kg) / 0.001225; below 150 g, 141 mm<sup>[2](https://bbs.robomaster.com/article/1969149)</sup> | Weigh early: 175.5 g allows 120 mm, 187.75 g only 110 mm<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup> |
| Battery | 4 Wh, 30 V<sup>[2](https://bbs.robomaster.com/article/1969149)</sup> | About 541 mAh at 2S or 360 mAh at 3S<sup>[5](https://bbs.robomaster.com/wiki/79795306/2006034)</sup> |
| Guards | Openings under 17 mm; must survive 500 mm drops<sup>[2](https://bbs.robomaster.com/article/1969149)</sup> | Reserve weight; one plan allows 22 g<sup>[4](https://bbs.robomaster.com/wiki/78920236/1990287)</sup> |
| Control | Hover 10 s; motors stop if the remote signal is lost<sup>[2](https://bbs.robomaster.com/article/1969149)</sup> | Set one remote to stop all your drones<sup>[2](https://bbs.robomaster.com/article/1969149)</sup> |
| Impact | 200 damage; the hit force needed is undecided<sup>[10](https://bbs.robomaster.com/article/1969149)</sup> | Make the bumper cheap and swappable<sup>[4](https://bbs.robomaster.com/wiki/78920236/1990287)</sup> |

## Build and test in this order

Move on only when a step passes<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.

1. Propellers off: check wiring, emergency stop and motor direction<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.
2. Hold the drone down and measure thrust with guards on<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.
3. Rehearse inspection: try to pass a 17 mm ball through the guards, drop the drone on its bottom, side and top, and switch the remote off<sup>[2](https://bbs.robomaster.com/article/1969149)</sup>.
4. Hover indoors, tethered to a fixed ground point. Outdoor flight is forbidden<sup>[11](https://bbs.robomaster.com/article/1969149)</sup>.
5. Add short moves, still-target recognition, one slow hit, recovery, then repeated cycles<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018432)</sup>.
6. Rehearse the RMUC (main championship) test: one minute of automatic strikes at 5 m and 10 m<sup>[12](https://bbs.robomaster.com/wiki/20204847/1971755)</sup>.

## Avoid mistakes from older drones

Drones up to 2026 were larger and carried shooters, so do not copy their motors or gimbals. These lessons still apply.

- **Guards cost thrust:** A full guard cost around 20% in one bench test. Put support ribs on the intake side (3% loss), not the outflow side (17%)<sup>[13](https://bbs.robomaster.com/article/43411)</sup>.
- **Loose wires and lost signal cause crashes:** These caused both 2025 crashes at Huanan Tiger (SCUT). Glue connectors and test signal loss<sup>[14](https://bbs.robomaster.com/article/803676)</sup>.
- **Rushed battery swaps burn batteries:** RCS (Xiamen University) lost six in 2026 and blamed homemade terminals and poor planning<sup>[15](https://bbs.robomaster.com/wiki/79252748/1977037)</sup>.
- **Late changes hurt:** SCUT took unverified parts to its 2026 regional. Set a freeze date<sup>[16](https://bbs.robomaster.com/wiki/50467823/1969858)</sup>.

## Read next

- **[RM2027 aerial system design: small autonomous drones and hangar](https://bbs.robomaster.com/wiki/79476243/2198823)**: Start here: a complete 2027 small-drone and hangar design covering hardware, electronics, sensors and software (Chinese).
- **[RM2027 autonomous impact micro-drone design with stereo VIO](https://bbs.robomaster.com/wiki/78919082/1980387)**: Explains the reasons behind 2027 micro drone frame, motor, controller, energy and vision choices (Chinese).
- **[Propeller Guard Thrust Loss Tests under RM2023 Rules (Harbin Engineering University)](https://bbs.robomaster.com/article/43411)**: Bench test of thrust lost to different guard layouts that you can repeat with your own guards (Chinese).
- **[RM2027 drone navigation simulation with PX4, Gazebo and stereo VIO](https://github.com/MalzaharGeng/RM27_drone_sim)**: Code for simulating 2027 drone navigation with PX4 and Gazebo before you fly, plus a parts list.
- **[The Great Lakes Compact High-Lift Drone Structural Design Report (RM2026)](../translations/mechanical/drone/great-lakes-compact-drone-2026/great-lakes-compact-drone-2026.pdf)** `EN`: English 2026 report on power, frame and guards, with measured against calculated hover power; written for the older drone rules.
- **[RMUC 2026 Drone Mechanical Report (Shenzhen Technology University, HanJiang)](../translations/mechanical/drone/sztu-hanjiang-drone-2026/sztu-hanjiang-drone-2026.pdf)** `EN`: English 2026 build report with thrust margin sums and battery current limits; written for the older drone rules.

<details><summary>Sources (16)</summary>

1. [RoboMaster 2027 University Series Rule Changes Preview (September 2026)](https://bbs.robomaster.com/article/1969149), 2026
2. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
3. [RM2027 small autonomous ramming drone design plan](https://bbs.robomaster.com/wiki/103309542/2018432), IRobot (Xidian University), 2027
4. [Autonomous impact drone and hangar design for RMUC 2027](https://bbs.robomaster.com/wiki/78920236/1990287), Artisans (Anhui Institute of Information Technology), 2027
5. [Autonomous micro drone and hangar design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/2006034), VGD (Chang'an University), 2027
6. [WDR analysis of the RMUC 2027 rule changes](https://bbs.robomaster.com/wiki/86858058/1988796), WDR (Hefei University of Technology, Xuancheng), 2027
7. [HERO 2027 autonomous impact drone and battery-swap hangar design](https://bbs.robomaster.com/wiki/86243714/1991885), HERO (Harbin Institute of Technology, Weihai), 2027
8. [Small ramming drone and hangar plan for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2152026), Cangqiong (Hefei University of Technology), 2027
9. [RMUC 2027 mini drone parts selection: motors, props, battery and autopilot](https://bbs.robomaster.com/wiki/78984133/2002946), Qiqi (Shandong University of Technology), 2027
10. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
11. [RMUC 2027 Participant Manual V1.1.0 (December 2026)](https://bbs.robomaster.com/article/1969149), 2026
12. [RMUC 2027 final robot assessment criteria](https://bbs.robomaster.com/wiki/20204847/1971755), RoboMaster Organizing Committee, 2027
13. [Propeller Guard Thrust Loss Tests under RM2023 Rules (Harbin Engineering University)](https://bbs.robomaster.com/article/43411), 2025
14. [SCUT South China Tiger: Aerial Robot Mechanical Design Report (2025)](https://bbs.robomaster.com/article/803676), 2025
15. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
16. [South China Tiger quality management process and fault severity levels](https://bbs.robomaster.com/wiki/50467823/1969858), South China Tiger (South China University of Technology), 2026

</details>

<sub>Written from 919 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
