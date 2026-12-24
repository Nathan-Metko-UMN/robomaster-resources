# Dalian University of Technology (Ling BUG) 2022 Hero Robot Mechanical Report

<!-- source: https://bbs.robomaster.com/article/9146 -->
<!-- section: mechanical/hero -->
<!-- about: Mechanical report on a 2022 hero robot with linked suspension, 42 mm shooter design, jam analysis and spread test results. -->

Mechanical report on the 2022 season 42 mm hero from Dalian University of Technology's Ling BUG team, dated October 2022. Covers suspension, shooter, gimbal, ammo feed and spread testing. Lob-shot and sniper-point choices follow 2022 rules, so check current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/08/232017gvdf86262od86b6e.attach/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A-%E5%A4%A7%E8%BF%9E%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E6%8A%80%E6%9C%AF%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9146) · 29 pages · Ling BUG, Dalian University of Technology · 2022

## Key points

- Shooter: two 60 mm straight friction wheels at 98 mm spacing on 3508 rotors, clamped by three plates totalling 12.5 mm of fiberglass. Targets were 16 m/s maximum, speed range within 0.5 m/s, 10 Hz, and every shot on a small armor plate at 8 m.
- Fiberglass beat carbon fiber for the friction wheel mount. With carbon plates, muzzle speed dropped periodically in continuous fire and vertical spread grew. The team suspects the layered composite but did not prove the cause.
- Friction wheels wear out at about 400-600 shots. After that, spread worsens and no adjustment fixes it, so the gimbal leaves room for quick wheel changes.
- A projectile that touches the barrel or speed module after the friction wheels spreads much more. To find contact, chalk the front inner wall of the speed module, fire 50 rounds and read the marks, then re-center it with its M3 clamp screws.
- Slow-motion video and a 1000-round test showed that some projectiles leave the one behind before reaching the wheels, roll in on inertia and land lower. Feeder push therefore affects vertical spread; muzzle speed varied by about 0.5 m/s.
- Two layout rules came from this. Put the waiting projectile's center on the pitch axis so its distance to the wheels never changes, and have it touch the wheels just as it clears the single-shot stop.
- Before firing, a spring-loaded hinged stop presses each projectile into a 90 degree V-groove that is one piece with the aluminum barrel. A soft spring is enough, and the stop must be symmetric or it wears one guide rail faster.
- Ammo jams when the push between projectiles points too far from the feed path's tangent, even in a continuous path. Movable path sections were added at the top and bottom of the feed joint for steep pitch; the target range is -30 to 45 degrees.
- Suspension: a gas spring links the front and rear mecanum wheels on each side, with a damper at each wheel. For a 19-21 kg robot dropped 0.5 m, they give 97-107 N per wheel, 284 N per damper and 267 N in the gas spring. Recheck: their 1.5 s landing time gives only about 56-62 N per wheel by our math.
- Admitted faults: the feeder has no closed-loop position, so error builds up (about 10 mm after 100 shots) and causes double or empty shots; they suggest an infrared switch. Height mismatch where the curved feed path meets the feeder tray had to be filed down.
- Best test result was 8 of 10 on a small armor plate at 11 m, yet regional results disappointed. The team blames poor management, uneven group progress, and stress and multi-condition tests dropped in the last one to two months.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Role, requirements and core parameters |
| 5-9 | Chassis layout, linked suspension and force calculations |
| 9-10 | Mecanum wheel shaft design and bearing problems |
| 10-11 | Feeder wheel structure and carbon plate optimization |
| 11-14 | Shooter targets, friction wheels, single-shot stop, V-groove |
| 15-17 | Locating the barrel and motors, wear and repair |
| 17-18 | Finding and fixing barrel or speed module contact |
| 18-20 | Gimbal targets, layout, video link and long-focus camera |
| 20-21 | Feed path forces, jams and movable sections |
| 22 | Gimbal frame, pitch limits, yaw and pitch shafts |
| 23-24 | Feeder preset position, magazine and materials |
| 25-27 | 42 mm test rig, spread experiments and layout rules |
| 28 | Results, management mistakes and next steps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
