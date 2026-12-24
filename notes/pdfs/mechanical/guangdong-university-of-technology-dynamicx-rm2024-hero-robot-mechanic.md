# Guangdong University of Technology DynamicX: RM2024 hero robot mechanical design document

<!-- source: https://bbs.robomaster.com/article/715941 -->
<!-- section: mechanical/hero -->
<!-- about: Design notes for a 2024 lob-shot hero: two-stage four-wheel shooter, feed path, gimbal, gravity compensation, scope and chassis, with test method and known faults. -->

Mechanical design write-up of the RoboMaster 2024 hero by DynamicX (Guangdong University of Technology), dated May 2025. The robot was built around long-range lob shots at the enemy base. That focus rests on 2024 rules for experience, base damage and coins, so check the current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/9429c13b105147f28a58f6b98d05c6251748685900606/RM2024-%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6DynamicX-%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/715941) · 21 pages · DynamicX, Guangdong University of Technology · 2024

## Key points

- Results: the team reports 140 lob-shot hits, the most in China in 2024. It also ranked first in average damage and total lob hits at the 2024 Eastern regional, where the team finished second.
- Robot: 25.8 kg with referee system, 680 x 530 x 795 mm, 4 m/s driving and 10 rad/s spinning. It has mecanum wheels and a low ammo feed for a low center of mass. The magazine target was 80 large projectiles.
- Shooter: two friction wheel pairs in series, built from stacked carbon plates and located with reamed-hole bolts. The second pair corrects speed errors, giving a stated muzzle speed range of 0.05 m/s. A cross-shaped four-wheel layout was rejected because it needs a costly one-piece aluminum part.
- Friction wheels: four 3508 motors without gearboxes and 60 mm rubber-coated wheels, 98 mm between left and right motors and 65 mm between stages. Stage 1 is softer (50A) at 325 rad/s; stage 2 is 55A at 525 rad/s. The best speeds change with wheel type and spacing.
- Projectile centering: a chamfered groove and tension springs give three-point centering, with side guides wrapped in PTFE tape to cut friction. Springs that are too stiff cause jams; springs that are too soft cause double shots.
- Test method: 3 groups of 70 shots at 5 m, marking hits with carbon paper on A4 and logging each speed. Get the speed range under 0.1 m/s first, then tune centering, then repeat at 8 m.
- Jam fix: the 2022 feed path jammed at the pitch axis because the last two projectiles turned too sharply and the end had no bearings. Reshaping that section and adding bearings solved it.
- Gravity compensation: a zero-free-length spring mechanism balances the pitch axis at every angle, with the derivation included. Two springs in series replace one because stock die springs were too short, and the unit moved to the gimbal center plane to stop one-sided twisting.
- Admitted weak point: the 8 mm pitch shaft from the 2022 design broke from fatigue in a step-descent test, and its M3 screws stripped threads. Stronger hard stops share the load, but the authors say the joint still needs a redesign.
- Aiming: a short-focus camera tilted down 4 degrees covers the outpost and close range; a long-focus one at 14 degrees covers the base top armor. A modified phone monocular on the video link shows impacts beyond 20 m, but backlash in its 2006 motor sometimes shifts the view.
- Remaining problems: the chassis is heavy and slow, the mecanum wheels splay outward, and the robot was not designed for ramp jumps or tunnels. Accuracy drops sharply as friction wheels wear, and new wheels may not restore it without more testing.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Summary and match result |
| 4 | Tactical role of the hero |
| 5 | Robot specifications and shooter requirements |
| 5-7 | Four-wheel shooter, motors, wheel hardness and speeds, centering |
| 7-8 | Shooter test procedure and 5 m spread results |
| 8-10 | Feeder wheel, feed path and jam fix |
| 10-11 | Yaw and pitch axis design, shaft failure |
| 12 | Onboard computer box |
| 12-14 | Gravity compensation and derivation |
| 15 | Vision camera mounting and angles |
| 15-16 | Scope for long-range lob shots |
| 17-18 | Chassis frame, wheel modules, adaptive suspension |
| 19 | Results, weaknesses and future work |
| 20 | References to earlier open-source designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
