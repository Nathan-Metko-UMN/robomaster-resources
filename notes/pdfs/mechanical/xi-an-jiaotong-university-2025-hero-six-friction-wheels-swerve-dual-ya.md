# Xi'an Jiaotong University 2025 hero: six friction wheels, swerve, dual yaw, fits the tunnel

<!-- source: https://bbs.robomaster.com/article/803407 -->
<!-- section: mechanical/hero -->
<!-- about: Design report for a 27 kg RM2025 hero that fits the tunnel, with six friction wheels, a 17-tooth center feeder wheel, dual yaw and swerve drive. -->

Mechanical design report, dated 2025-08-20, by the Duxing team of Xi'an Jiaotong University for its RM2025 hero. It covers the gimbal, six-friction-wheel shooter, 17-tooth feeder wheel, dual yaw and swerve chassis of a robot low enough for the tunnel.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5b1499e593944a91b37bac6f9b4132761755677068340/%E5%85%AD%E6%91%A9%E6%93%A6%E8%BD%AE%E8%BF%87%E6%B4%9E%E8%88%B5%E8%BD%AE%E5%8F%8Cyaw%E8%8B%B1%E9%9B%84%E8%AE%BE%E8%AE%A1%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6%E7%AC%83%E8%A1%8C%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/803407) · 25 pages · Duxing (Xi'an Jiaotong University) · 2025

## Key points

- Robot data: 600 x 530 x 435 mm, 27 kg, gimbal pitch 0 to 45 degrees, 67-round magazine, 33 degree chassis clearance angle. Claimed abilities include stable ramp jumps and lob shots at the base from 15 to 21 m.
- The layout needs a pitch axis only about 70-80 mm high, which normal side feed could hardly reach with six friction wheels. The team used a gooseneck feed chain at 75 mm and gave up aiming below horizontal.
- The shooter was shortened by 20 mm to clear the armor plate interference zone. Friction wheel spacing was adjusted, and both end bases went from 12 mm to 6 mm thick with milled pockets for the wheels.
- Tests showed that the gap between the preload rubber rollers and the first friction wheel stage strongly affects lob shot spread. The rollers therefore come off from outside by removing only a retaining block held by 5 screws.
- The older six-tooth center feed still had high chain drag and occasional jams at the University League. The new 17-tooth wheel, driven by an internal gear, lets projectiles enter the inward bend on a tangent and separates that bend from the vertical rise.
- Feeder control re-homes against a hard stop after each motor power loss. Ramping the target position cut the shaking of the large yaw stage, which had widened left-right spread.
- The small scope gimbal uses a kite-shaped four-bar linkage, folds flat for the tunnel and reaches 0-42 degrees. The team admits it lacks stiffness and repeatability, so operators cannot judge aim reliably from it.
- For LiDAR-assisted lob shots, yaw is driven by the error to the target, and pitch comes from LiDAR distance combined with a trajectory model. The team credits its very stable muzzle speed for making this good enough.
- Swerve modules use modified 14:1 3508 motors inside the wheels, with RC crawler tires on PLA hubs at 20% infill. Tires lasted about a month in training, and 25% of hubs on two robots were damaged within two months.
- Suspension sits above the steering axis, with a 110 mm shock and two MGN9C linear guides per module. The stock springs were too soft and were replaced with 3 mm wire springs.
- Both yaw axes use crossed roller bearings and 8 mm thick M5 timing belts, with mounting holes offset in 0.2 mm steps plus an idler. Too much tension can damage the DM 6006 motor's threaded holes, and a printed clamp keeps the motor from tilting.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Robot data and functions |
| 4-6 | Gooseneck feed chain and pitch motor mounting |
| 7-9 | Six-friction-wheel shooter: shortening, preload rollers, quick release |
| 10-11 | Small scope gimbal with kite linkage |
| 11-12 | UWB and LiDAR mount, LiDAR-assisted lob shots |
| 13-15 | 17-tooth center feeder wheel: reasons, layout, modules |
| 16 | Feeder control logic, upper frame |
| 16-17 | Curved magazine and onboard computer placement |
| 18-19 | Chassis frame, guide wheels, reinforced tubes |
| 20-22 | Swerve modules: wheel, steering, suspension |
| 23-24 | Yaw axes, belt tensioning, motor support |
| 25 | Referenced open-source designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
