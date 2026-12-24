# Northeastern University TDT: RM2022 balancing infantry open-source report (award winner)

<!-- source: https://bbs.robomaster.com/article/9246 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Why TDT chose a sliding-mass chassis over wheel legs for its RM2022 balancing infantry, with suspension, anti-collision ring, gimbal and barrel mount details. -->

Ten-page mechanical review of the RM2022 balancing infantry by team TDT of Northeastern University (Shenyang, China), tied to an annual technical breakthrough award. Published September 2022. It relies on 2022 rules for the balancing infantry challenge, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202301/04/122136bl8xhc1csaayibe3.attach/RM2022%20%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%20%E4%B8%AD%E9%B8%BFTDT%20%E5%B9%B4%E5%BA%A6%E6%8A%80%E6%9C%AF%E7%AA%81%E7%A0%B4%E5%A5%96%20%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E5%8D%95%E9%A1%B9%E8%B5%9B%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/9246) · 10 pages · TDT, Northeastern University (China) · 2022

## Key points

- The team built a wheel-legged chassis with active suspension and jumping, then kept it only as a backup. The competition robot used a sliding-mass chassis: an inverted pendulum with a movable weight that shifts the center of mass.
- Reasons for dropping the legs: long cantilevered links flexed and splayed the wheels outward, collisions threatened link life, and the lab's existing joint motors could not sustain long-term running.
- The sliding weight is a 6020 motor, milled aluminum parts and ball slider blocks. The motor drives a gear along a rack, so its own mass serves as ballast and its angle and speed control are precise enough for the job.
- Ramp jump lesson: holding a steady posture lost a lot of kinetic energy on contact with the ramp. They switched to an aggressive posture, within what the rules still count as balancing, to reach top speed first.
- The national finals chassis guides each wheel on linear rails with a shock absorber, so wheels move up along the rail over obstacles and landings. The team says it saves space and damps better than its regional version.
- After opponents boxed the robot in at a regional, they added a large ring on bearing sets around the chassis, like a hula hoop. The robot can keep balancing and spinning while the ring is pinned.
- The yaw axis uses a 61816 ball bearing (about 20 yuan) instead of an RA9008 crossed roller bearing (about 600 yuan). Two 4 mm carbon fiber plates with 1.8 mm pockets and eight POM spacers clamp it to remove play.
- Pitch is driven by a single link. The link holes need an interference fit, because any clearance badly hurts PID tuning. The milled pitch connector was lightened with Fusion 360 topology optimization.
- The barrel mount holds the projectile between upper and lower V-groove bearings (626zz) in an FDM printed part. A bearing spacing of 28.34 mm worked best, with accuracy of roughly half a small armor plate at 8 m.
- For the wheel-legged chassis, they turned 2 mm off the 1:19 gearbox of the 3508 motor and put a 2 mm laser-cut alloy steel plate between stator and gearbox, to reduce cantilever deflection.
- Main lesson: once the required functions work, put stability ahead of peak performance. Many strength problems only appeared through repeated testing, driving practice and repair.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Challenge route, design goals, what was built |
| 3-4 | Why the wheel-legged chassis was dropped, lessons |
| 5 | Wheel-legged motor change, sliding-mass chassis, rail suspension |
| 6 | Rotating anti-collision ring |
| 6-7 | Yaw axis and bearing choice |
| 8 | Gimbal frame, pitch link, wiring cover |
| 9 | Magazine lid, barrel mount, outer frame and lead screw |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
