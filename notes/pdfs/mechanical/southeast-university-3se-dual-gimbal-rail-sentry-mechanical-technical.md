# Southeast University 3SE dual-gimbal rail sentry: mechanical technical notes (2021)

<!-- source: https://bbs.robomaster.com/wiki/697214/8880 -->
<!-- section: mechanical/sentry -->
<!-- about: Mechanical notes on Southeast University 3SE's 2021 dual-gimbal rail sentry: feeder jams, friction wheels, yaw axis and spring braking. -->

Short mechanical write-up of the 2021 rail-mounted sentry with two gimbals, by team 3SE of Southeast University, dated August 2021. It covers shooter, ammo feed, gimbal frame and chassis. It is old: later seasons replaced the rail sentry with a ground robot, so the chassis part is mostly historical.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/24/161207mzd4ez4gnpeuxmu4.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A_%E4%B8%9C%E5%8D%97%E5%A4%A7%E5%AD%A6%E5%93%A8%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E6%8A%80%E6%9C%AF%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8880) · 8 pages · 3SE, Southeast University · 2021

## Key points

- Firepower came first: two gimbals, upper and lower, add to each other's fire, an idea kept from the 2020 sentry. The magazines hold 300 projectiles (upper) and 500 (lower). The team says this sentry helped 3SE reach the top four at its regional.
- Shooter targets: up to 30 rounds per second without jams, muzzle speed no higher than 30 m/s, and every shot on a small armor plate at 8 m. These are listed as requirements; no test data is given.
- The feeder wheel is a single layer with 10 fingers, the same type as on the team's infantry, and driven by a 2006 motor. Ten fingers help projectiles drop into the wheel faster.
- Most feeder faults in earlier tests were jams at the outlet, caused by badly positioned projectiles. The fix was a bearing guide above the outlet, added to the existing guide plate.
- Feed tube advice: avoid sharp bends, put bearings at the bends, leave some clearance, cut a side window to check the ammo supply, and add dust holes at low points.
- The friction wheels run on 3508 motors with the gearbox removed. Custom concave wheels that match the projectile shape gave the most consistent spread in the team's tests.
- Small rollers on the barrel center each projectile before it reaches the friction wheels. The team says this clearly improved spread, and the rollers also act as a stop.
- Heat from the purple lamp in the projectile charging module warms the friction wheels, which expand and make muzzle speed drift. Mount that module as far from the wheels as possible.
- The lower gimbal yaw axis uses an RA7008 crossed roller bearing and a 6020 motor through a timing belt, with carbon fiber plate bearing seats to save weight. The slip ring has a loose fit so it carries no load. Ammo and cables share one path.
- The chassis has two drive motors above the rail, so the robot's full weight presses on the wheels and limits slip. The drive wheels are rubber coated, Shore hardness 50 to 60.
- The sentry has a low chassis power limit, so it recovers energy: a spring running through the chassis hits the post at the rail end, stops the robot and gives the energy back on restart. The team calculates about 20% less buffer energy used.
- Admitted problems: poor control of total weight and an unfinished brake. A second version, with springs and a clamp to stop partway along the rail, was not completed or tested because the national finals were cancelled and Nanjing had an epidemic outbreak.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Summary and match performance |
| 4 | Shooter requirements and ammo feed design |
| 5 | Shooter design, charging module heat, gimbal requirements |
| 6 | Lower gimbal yaw axis |
| 7 | Chassis drive and spring energy recovery |
| 8 | Known problems and unfinished second brake version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
