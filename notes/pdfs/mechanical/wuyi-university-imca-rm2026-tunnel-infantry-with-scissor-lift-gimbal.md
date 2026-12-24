# Wuyi University IMCA: RM2026 tunnel infantry with scissor-lift gimbal

<!-- source: https://bbs.robomaster.com/article/1970482 -->
<!-- section: mechanical/infantry -->
<!-- about: Design note for an RM2026 infantry that lowers its gimbal on a scissor lift to 241 mm for the tunnel, with sizing numbers and fixes. -->

An 8-page mechanical design note from Wuyi University's IMCA team, released with its RM2026 open-source mecanum infantry. The robot lowers its gimbal on a scissor lift to fit the 250 mm tunnel, then raises it to shoot. The sizing relies on RM2026 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ee1dd37bbb4840578dec1e08a5ca5ee01790597987222/%E9%9A%A7%E9%81%93%E6%AD%A5%E5%85%B5%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1970482) · 8 pages · IMCA, Wuyi University · 2026

## Key points

- Why build it: RM2026 cut infantry barrel heat limit and cooling, while the new 250 mm tunnel gives 50 defense and 2x cooling for 2 minutes. The team reasoned that a burst-focused infantry could collect its cooling there, and started work in December.
- Lift choice: a fixed low robot had poor ramp clearance and too little downward aim. A folding parallelogram pitch linkage was fast, but had too little travel and shook on ramp jumps. The scissor lift gave the most travel in the same height.
- Main results: 241 mm tall when lowered, 170 mm of lift, 340 mm wheelbase, 35 mm ground clearance, 25 degree approach angle and 550 small projectiles. The wheels are 153 mm mecanum.
- Height budget: 250 mm minus 35 mm clearance, 12 mm timing pulley and 8 mm margin leaves 195 mm for the gimbal. Sinking the yaw motor into the 40x20 aluminum square tube frame saved 40 mm.
- Lift geometry: 295.22 mm scissor arms swing from 7.8 to 45.3 degrees, moving from about 40 to 210 mm high. An M2006 drives a T8x8 lead screw with about 85 mm of travel; a full lift takes 3 s or less.
- Failures fixed: straight scissor links broke in the middle during ramp-jump tests, so the weak area was reinforced. The gimbal also swayed sideways while rotating, so a tie bar was added between the two scissor sides.
- The magazine rides on the lift and does not pitch, feeding through a sliding-slot link, which cuts pitch inertia. The onboard computer sits inside the feeder wheel layer. A DM4310 drives pitch directly.
- Yaw sizing: 0.16 kg m2 reaching 300 deg/s in 0.15 s needs about 5.6 N m, or roughly 11.4 N m with a safety factor of 2. They chose a DM4310P with 12 N m peak through a 1:1 belt, so there is little margin left.
- The yaw plate changed from T300 carbon fiber, which was not stiff enough, to 6061-T6 aluminum. Simulation with a 240 N landing load gave 28.9 MPa peak stress.
- Check the math before copying: yaw sizing uses a 4 kg gimbal, but the lift check uses 29.4 N (about 3 kg). That check already needs 0.98 N m from the M2006. The 55 MPa yield quoted for 6061-T6 also looks far too low.
- Method: they fixed the hard limits first (rules, motors, wheels, magazine size), then solved lift, ramp and suspension geometry in 2D parametric sketches before 3D modeling. They credit this with saving at least 3 rounds of rework.
- Reported tests: stable on a 23 degree slope and a 350 mm drop, with no structural failures through regional and national finals. The contents list promises a section on remaining problems, but the text ends with an innovation summary instead.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Rule changes behind the design, and target specs |
| 3-4 | Comparison of three low-profile gimbal concepts |
| 4 | 2D parametric sketch sizing method |
| 5 | Chassis height budget, scissor-lift dimensions, frame and suspension |
| 6 | Lift drive, link reinforcement, yaw motor sizing and anti-sway bar |
| 7 | Magazine decoupling, lead screw check, yaw plate simulation and test results |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
