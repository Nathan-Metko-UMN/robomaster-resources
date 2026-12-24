# RoboMaster 2018 High School Winter Camp: Group 2 Technical Report (Battle Robot)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: Short high school winter camp report on a small mecanum robot, with practical lessons on suspension, plate flex, friction wheel startup and gimbal faults. -->

Eight-page report by a seven-person high school group on the small mecanum robot they built in about three days at the 2018 RoboMaster winter camp. It is beginner level and has no calculations. Check its muzzle speed, fire rate and armor height choices against current rules before reusing them.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155640flw62ovwcpyl22vr.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 8 pages · 2018

## Key points

- Ammo feed: they dropped a bottom-feed design because it would take too long and was too uncertain. They used a top magazine instead, enlarged from the official one and given a lid to stop projectiles spilling.
- Suspension: independent suspension was tried first, but the frame was so soft it risked splitting in two. The final non-independent design has front and rear lower chassis halves joined by a metal shaft, with two springs per half.
- The team admits the suspension breaks some design principles. They kept it because the large top magazine made the robot unstable.
- Rough driving tests flexed the fiberglass plates until screws pulled out. Aluminum strips added to the front and rear plates fixed the weak point.
- Shooter tuning ended at about 4 rounds per second and 21 to 24 m/s, set just under the point where the referee system deducts health.
- The friction wheel ESCs made abnormal noises when the start speed was set too high, because both wheels could not start at once. The fix was a low initial speed that ramps up on each pass of the gimbal loop.
- A gimbal motor burned out after a screw jammed the gimbal. The only later symptom was failed calibration in debug mode, and replacing the motor solved it.
- An overfilled top magazine made the gimbal stick at steep downward angles. Carrying fewer projectiles and adding an aluminum hard stop cured it.
- The chassis would not run on its own until they found and commented out an osThreadSuspend(NULL) call that suspended the chassis task.
- Their own lessons: plan all screw holes before cutting to avoid hand drilling, read the rules early (their armor plates were first mounted too high), and finish assembly sooner to leave time for code and PID tuning.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Schedule and work split |
| 2 | Ammo feed and suspension choices |
| 3-4 | Mechanical modules, changes and durability test |
| 5-6 | Software threads, remote and keyboard controls |
| 6-7 | Gimbal, chassis and shooter debugging |
| 8 | Lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
