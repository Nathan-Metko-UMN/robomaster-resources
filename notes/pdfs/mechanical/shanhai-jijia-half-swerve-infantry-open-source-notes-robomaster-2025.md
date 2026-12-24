# Shanhai Jijia half-swerve infantry open-source notes, RoboMaster 2025

<!-- source: https://bbs.robomaster.com/article/811147 -->
<!-- section: mechanical/infantry -->
<!-- about: Design notes for a 2025 infantry with two swerve and two omni wheels: zip-tie gooseneck feed, center feed jam fixes, quick-release yaw, and admitted mistakes. -->

Short design write-up dated 2025-09-20 by a member of team Shanhai Jijia who built several of its infantry and engineer robots. It covers their 2025 University Championship infantry with two swerve wheels and two omni wheels, started in late April 2025 and finished just before the event.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ce2c690e7fd84482bdbea49195f48d271758357262797/2025%E5%B1%B1%E6%B5%B7%E6%9C%BA%E7%94%B2%E5%8D%8A%E8%88%B5%E6%AD%A5%E5%85%B5%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.docx) · [Forum post](https://bbs.robomaster.com/article/811147) · Shanhai Jijia (pinyin; school not stated) · 2025

## Key points

- Chassis: two swerve wheels plus two omni wheels on simple slider-type suspension units. The author says the wheelbase grows while driving, which made steep climbs possible; the robot climbed a 43 degree slope in field testing.
- Design goals were reliability first, then a fast push to the enemy base, passing the tunnel, ramp jumps and no jams. The team reports zero jams in competition, but notes it played only a few matches.
- Shooter: a gooseneck ammo path was chosen over side feed to cut rotating inertia. The flexible transition uses two zip ties, an idea credited to Shenzhen University's 2023 robots; it needs correct spacing and a limited pitch range.
- The author had also built a rigid gooseneck and found it needs tighter assembly accuracy, a well-planned ammo chain curve and a reshaped barrel. Zip ties were simpler and easy to replace.
- Pitch uses a 4310 motor on the gimbal side plate with a parallelogram linkage. The 4310 was picked because the lab had no 6020 left and money was short; the author calls it his most regretted choice, as the robot could not hit the power rune.
- The linkage needs accurate assembly, so stiff parts such as thick carbon fiber plate or aluminum are advised. The head is mass-balanced, so no gravity compensation was added.
- The head shell is metal 3D printed, held by four bolts, and survived small projectiles fired from 3 m. The ammo chain is enclosed in 3D-printed parts without bearings to save weight and assembly work.
- Yaw is a self-contained module that comes off the chassis with 6 M4 bolts. It uses a 5M timing belt, one aluminum frame holding both pulleys and the motor, and threaded holes for a belt tensioner.
- The frame is 6 aluminum tubes joined by carbon fiber plates. Printed blocks with embedded nuts sit inside the square tubes, so parts come off quickly and hard-to-reach nuts are avoided.
- The center feed took at least 3 revisions. Projectiles jammed between the feeder teeth and the layer separator; the fix was starting the separator earlier and adding small bearings on screws sleeved in printed TPU, which flex to let a projectile pass.
- Reversing the feeder to clear jams is described as essential. The author notes that TPU separators with carbon plate inserted mid-print are now common, but had not tried them.
- Known weakness: the carbon plate under the swerve modules takes a rigid hit when landing a ramp jump. The planned fix is suspension below the swerve modules. Gearboxes were bought finished for lack of time; self-made ones are put at about 100-150 (likely RMB) each.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
