# Southeast University 3SE: Dual-Gimbal Sentry Embedded Control Talk (RMUL 2022 Jiangsu)

<!-- source: https://bbs.robomaster.com/wiki/697214/8880 -->
<!-- section: mechanical/sentry -->
<!-- about: Slides on dual-gimbal sentry control: sharing referee data between gimbals over CAN, and avoiding bus overload that makes motors lose control. -->

Short slide deck from Southeast University's team 3SE on moving a sentry from one gimbal to two, seen from embedded control. Shared at the RMUL 2022 Jiangsu regional exchange, dated March 2022. It assumes the old rail-mounted sentry, so its tactics may not fit later rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/24/161206l3sazsbmtg7bbbgu.attach/%E4%B8%9C%E5%8D%97%E5%A4%A7%E5%AD%A63SE%E5%93%A8%E5%85%B5%20%E7%94%B5%E6%8E%A7.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8880) · 14 pages · 3SE, Southeast University · 2022

## Key points

- Motor control logic per gimbal stays basically the same as on a single-gimbal sentry. The added work is in coordinating the two gimbals, splitting tasks between them, and communication.
- The second gimbal adds another microcontroller and shooter, plus more motors, ESCs and wiring.
- The upper gimbal sits high and handles long range, covering targets near both outposts. The lower gimbal can aim steeply down, which reduces blind spots that enemies could attack from.
- At medium range both gimbals can fire on the same approaching robot for a short burst of heavy fire. The deck gives no hit rates or test data.
- Rail tactics: park at the far right so the upper gimbal can protect your own outpost and hit enemies on the high ground. Or park at the far left to attack the enemy outpost, which gives up the sentry's health-recovery trait.
- The referee system, remote control receiver and power management module each connect to only one gimbal, yet both gimbals need their data. The team shares it over CAN using self-defined IDs and data structures.
- CAN load is the main risk. At 1 Mbps with 108-bit frames (64 data bits), the team estimates a ceiling of about 9000 frames per second, while each motor reports at 1 kHz by default.
- With many motors on the bus, high load hurts real-time control. If message priorities are also badly assigned, some sends fail and motors can go out of control.
- Their fix is to lower the feedback rate of some motors in RoboMaster Assistant.

## Where to look

| Pages | Topic |
|---|---|
| 2-5 | Overview of what changes from one gimbal to two |
| 6 | Gimbal control logic |
| 7 | Coordinated shooting and rail positions |
| 8 | Why the microcontrollers must exchange data |
| 9-11 | Benefits: view, firepower, tactics |
| 12 | System block diagram with slip rings, controllers and onboard computers |
| 13-14 | Problems and fixes: CAN link, bus load, loss of motor control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
