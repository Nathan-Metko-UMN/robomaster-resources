# Infantry Mechanical Design Talk, Harbin Engineering University, RMUL 2022 Heilongjiang

<!-- source: https://bbs.robomaster.com/wiki/697214/8814 -->
<!-- section: mechanical/infantry -->
<!-- about: Harbin Engineering University slides on infantry gimbal and chassis design, with target angles, feed trade-offs, motor placement and protection tips. -->

Slides from a talk by Harbin Engineering University's team at the RMUL 2022 Heilongjiang regional exchange, covering infantry gimbal and chassis design. The chassis half is mostly headings in the extracted text. It dates from the 2022 season, so check speed limits and field details against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/24/210821tdqmnfboq6zbqbqb.attach/2.17%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%E8%AE%BE%E8%AE%A1%E5%90%88%E5%B9%B6%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8814) · 25 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2022

## Key points

- Gimbal targets: continuous 360-degree yaw, at least 30 degrees up and 20 degrees down in pitch, low rotational inertia and no backlash. The reasons given are slopes of 13 and 15 degrees, sentry and power rune shots, and stable auto-aim response.
- Shooter: to reach 30 m/s, the slides say most teams drive the friction wheels directly with 3508 motors. They also name a hard stop that pre-positions each projectile as a key structure.
- Ammo feed trade-off: a semi-bottom feed is unaffected by pitch angle and puts no projectile load on the pitch motor. A top feed is more compact, fires with less delay and can lower yaw inertia.
- Yaw is driven directly by a 6020 motor. A crossed roller bearing takes the impact loads, and a spiral-shaped carbon fiber plate links motor to gimbal so the motor's screw holes see less axial load.
- Pitch motor placement: a 6020 inside the gimbal arm reduces yaw inertia. On semi-bottom-feed gimbals, mounting it at the rear balances the center of mass, and a hero-style timing belt can add yaw torque.
- Protection: shield the gimbal control board from projectiles and treat the camera housing as the last barrier in a forward rollover. A stray projectile caught in a spinning friction wheel can ruin it, and a magazine lid cuts ammo loss on jumps and bumps.
- Schedule and budget: finish the gimbal before the chassis, since auto-aim can be tuned on it alone. Spend on key parts such as the yaw bearing, save on covers, and share custom parts with the sentry and drone.
- After delivery, test accuracy, maximum ammo load and gimbal strength, and log the results at once. Check gimbal and chassis together, because chassis layout also limits how far the gimbal can pitch down.
- Chassis targets: 30-degree approach angle for obstacle blocks, 30-degree breakover angle for steps, a strong frame and suspension for ramp jumps, and good suspension for bumpy road.
- Chassis choices named: thin-wall, large-section aluminum square tube for the frame, carbon fiber or fiberglass plate, clamping couplings and thrust bearings in the wheel modules, ordinary suspension to save time, and guide wheels for ramp jumps.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Gimbal requirements |
| 8 | Shooter and friction wheels |
| 9 | Semi-bottom feed versus top feed |
| 10-11 | Yaw and pitch drive, bearing, motor placement |
| 12 | Protecting board, camera, friction wheels and magazine |
| 13 | Gimbal schedule, cost, testing and records |
| 15-17 | Chassis requirements and obstacle angles |
| 18-20 | Drive options, materials and frame |
| 21 | Wheel modules |
| 22-24 | Suspension and ramp-jump guide wheels |
| 25 | Schedule and cost reminders |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
