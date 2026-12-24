# RM2019 Regional Competition Notes V1.0: safety, inspection and match-day rules (DJI)

<!-- source: https://bbs.robomaster.com/article/5896 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2019 regional notice on safety, match conduct, power wiring spot checks and pre-match robot inspection. -->

Official notice from the RoboMaster Organizing Committee, dated 9 May 2019, for teams at the 2019 regionals. It covers venue safety, match conduct, anti-cheating spot checks and pre-match inspection. It is old: later seasons changed the rules, so check current manuals before relying on any number.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201905/10/175446rrttp9xjxbmbbrts.attach/%E5%88%86%E5%8C%BA%E8%B5%9B%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9V1.0%EF%BC%8820190509%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/5896) · 16 pages · RoboMaster Organizing Committee (DJI) · 2019

## Key points

- Power wiring check: on robots with a chassis power limit, the chassis load ground must not connect directly to other grounds. Unplug the communication lines, then use a multimeter to test continuity from chassis ground to the gimbal, shooter, mini PC loads and frame.
- If a signal cable would join those grounds, the committee gives two fixes: use a link with no ground wire, such as CAN, or put 0.5 ohm in series with the signal ground (two 1 ohm resistors in parallel).
- Supercapacitors may be charged only from the power management module's chassis port, and a power-limited chassis may not draw from any other source. Cheating found in spot checks costs the team its 2019 season eligibility.
- Muzzle speed module: several fast green blinks at power-on mean it is not calibrated. Keep its front away from motors and high-current wires, avoid magnetic barrel materials such as iron or stainless steel, and cover less than 1/5 of its light bar.
- Reliability advice: strap batteries with hook-and-loop, avoid mounting them facing up or else shield the switch from falling projectiles, handle lost remote-control packets to prevent runaways, and make sure wheels cannot come off.
- Inspection preparation: keep firmware ports such as the main controller's Micro USB reachable, update modules beforehand, keep the RFID module away from power and signal wires, and be able to fire by remote or laptop for the speed test.
- Main event timing: arrive 60 minutes before each match. Pre-inspection is capped at 20 minutes per team and match-day inspection at 10 minutes; robots not finished in time can be failed.
- Main event inspection order: size and weight, strength test, ID, armor, video link, power, appearance, muzzle speed, sentry, miscellaneous. Each passing robot displays a PASS card, which must not be stuck on a referee system module.
- Single-robot challenges: arrive 30 minutes early, or 50 minutes for the hero long-range shooting challenge. Pre-inspection is capped at 10 minutes, and the shorter check covers size and weight, video link and other referee modules.
- Drone rules: lowest point at least 1300 mm above the field floor, and barrel no higher than the field fence. Each reload lasts 30 seconds at most; the loader wears long sleeves, goggles and a helmet, and the pilot must put the remote down.
- Match conduct: a match has a three-minute setup, a 20-second self-check and seven minutes of play. Ground robots may not transform during setup, the sentry may not fire before the start, and 42 mm projectiles may not be used on the power rune.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety rules for the pit, field and drone reloading |
| 4-5 | Venue and match procedure, drone conduct |
| 6 | Spot checks: power wiring, supercapacitors, batteries |
| 7-8 | Main event: preparation before inspection |
| 8-9 | Main event: inspection steps, PASS cards, time limits, module replacement |
| 9-11 | Single-robot challenges: preparation before inspection |
| 11-12 | Single-robot challenges: inspection steps and time limits |
| 13-14 | Appendix 1: main event inspection form (no readable text extracted) |
| 15-16 | Appendix 2: single-robot challenge inspection form (no readable text extracted) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
