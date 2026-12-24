# South China Normal University PIONEER: Omni-Wheel Infantry Technical Report, RM2023

<!-- source: https://bbs.robomaster.com/article/9454 -->
<!-- section: mechanical/infantry -->
<!-- about: RM2023 report on PIONEER's omni-wheel infantry with a barrel-switching gimbal, covering mechanics, electronics, firmware, auto-aim and an honest match review. -->

Full technical report on the omni-wheel, twin-barrel infantry that team PIONEER of South China Normal University built for RMUC 2023. It covers mechanics, hardware, firmware, vision and a frank post-season review. Rules on barrels, power and the power rune are those of 2023, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/15/214720rhxsof9oi953iovh.attach/%E5%8D%8E%E5%8D%97%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6PIONEER%E6%AD%A5%E5%85%B5%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9454) · 97 pages · PIONEER, South China Normal University · 2023

## Key points

- Omni wheels were chosen over mecanum because spinning costs less power, they cope better with bumpy floor, and they suit a round bumper that lets the robot keep spinning when blocked. In matches this robot was never pinned and survived far better than the team's own mecanum infantry.
- The first gimbal had two shooters, two feeders and a doubled drive. It was too heavy, responded slowly and its motors heated up easily. The team replaced it with one shooter and a rotating barrel switcher, and moved the drive motor low with a linkage.
- The yaw axis moved from a bare carbon plate mount, which wobbled badly, to a thin-wall deep groove ball bearing in a machined aluminum seat. Crossed roller bearings were rejected for weight and price; a carbon plate seat was too flexible for ramp jumps.
- Barrel-less shooting beat a barrel in their tests: no clear gap at the first of three distances, then about 20% and 30% wider spread with the barrel at the other two. A resin-printed centering sleeve helped, but too tight a gap jammed projectiles.
- Suspension keeps the parallelogram layout with shorter vertical and longer horizontal links, giving more wheel travel and letting a motor be swapped without dismantling the linkage. Threaded pivot bolts that kept loosening were replaced by shoulder bolts.
- A free-rotating outer bumper ring was dropped: it sat lower than other robots' bumpers, so it never made first contact. A plain round chassis did the job.
- Firmware covers a linear state observer added to cascade PID on the gimbal, attitude estimation with high-g and stationary detection, and supercapacitor-based power limiting. A drag-free trajectory solution is considered accurate enough for infantry.
- Auto-aim finds light bars by grayscale threshold, reads numbers with a small neural network, and uses an extended Kalman filter to track the whole enemy robot (center, yaw, speed, radius), so it can pre-aim at the next plate.
- Admitted vision limits: very good against robots spinning in place, but the filter converges slowly and fails when both robots move fast. The classical-vision power rune detector gave false detections and was not usable in matches.
- Other admitted faults: the low bumper and poor approach angles caused rollovers when going down steps, larger wheels were weak starting on slopes, the barrel switcher sometimes let shots scrape the barrel, and the supercapacitor power board was unreliable.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Goals, battlefield role and requirements |
| 6-8 | Review of other schools' chassis and twin-barrel designs |
| 12-18 | Chassis frame, electronics mounting, load-bearing plates |
| 18-21 | Omni wheels and suspension |
| 22-25 | Yaw axis and bearing choice |
| 26-32 | Gimbal, barrel switcher, linkage drive |
| 33-34 | Shooter, projectile stop, barrel-less tests |
| 35-39 | Slip ring board and supercapacitor boards |
| 40-49 | Firmware framework, observer, power control, attitude |
| 49-54 | Trajectory solver and software tests |
| 55-74 | Auto-aim, tracking filter, serial protocol |
| 75-82 | Power rune detection and prediction |
| 83-90 | Iteration history and shooter tests |
| 91-92 | Version log and key problems solved |
| 94-96 | Match performance review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
