# Chassis Power Limiting in Software from Supercapacitor Charge Feedback (RM2022 report)

<!-- source: https://bbs.robomaster.com/article/9092 -->
<!-- section: embedded/chassis-control -->
<!-- about: Cascaded PID method that limits chassis power by holding supercapacitor charge at a target, with formulas, a flowchart and tuning advice. -->

A 6-page open-source report from September 2022. The author gives a University of Liverpool email address; the team is not named. It covers a cascaded PID power limiter for chassis with a supercapacitor. It was written for the 2022 season, so check current power and buffer energy limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202308/09/192310vr0glffga34ho34g.attach/%E5%8A%9F%E7%8E%87%E6%8E%A7%E5%88%B6%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9092) · 6 pages · 2022

## Key points

- Purpose: their supercapacitor boards only cap the power drawn through the referee system, not what the chassis motors use. Software has to limit the motors, and this method needs no chassis power reading or extra current meter.
- Loop 1 holds referee buffer energy at 20 J. From the power limit and current buffer energy it computes the allowed input power and sends it to the capacitor board. They used P-only control, maximum output 50. It also turns the extra buffer energy from a ramp jump into fast recharging.
- Loop 2 is a PI loop that holds capacitor charge (or voltage) at a target by scaling the current commands of all four motors: k = (Pin x 250 - PID output) / sum of commands. No scaling is applied when k is above 1. Mind the sign: less motor output means more charge.
- The factor 250 (CAN command value per watt) is a rough assumption, so the integral term does most of the work. If it settles at a large positive value with the capacitor off and charge steady, lower the factor; if the reverse, raise it.
- Changing the target switches the capacitor on or off: a low target releases energy, a high one recharges. At regionals, with the capacitor in parallel with the chassis, they used 15 V for on and battery voltage minus 1 V for off. Chassis target speed also has two levels, one for each state.
- Lesson from regionals: with two fixed targets, turning the capacitor off at low charge cut motor power so hard that the operator nearly lost control of the chassis.
- Fix: with the capacitor off, the target is high (100% in the flowchart) only while the operator gives no command. On a move, spin or brake command, the present charge is latched as the target until the command ends. With the capacitor on, the target is a fixed 10%.
- Why charge must not run out: in the parallel layout the chassis bus can fall below 12 V and shut down the C620 ESCs. In the separate layout, an empty capacitor means input power can no longer be limited.
- Known weakness: different power limits need different PID gains, or the limiter is too weak or leaves the chassis sluggish. They suggest gains per power level, or capping loop 2 output at 30% of the initial base value.
- Evidence is thin: they report that charge stayed in range on slopes, bumpy road, ramp jumps and long drives, but show no plots. They tuned live in Keil over a wireless CMSIS-DAP probe.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Why the limiter is needed, two capacitor layouts, requirements |
| 4 | Buffer energy loop, capacitor charge loop and formulas |
| 4-5 | Fixed targets, the loss-of-control problem and the dynamic target |
| 5 | Flowchart of the full power control logic |
| 6 | Tuning advice, field results, limits and future work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
