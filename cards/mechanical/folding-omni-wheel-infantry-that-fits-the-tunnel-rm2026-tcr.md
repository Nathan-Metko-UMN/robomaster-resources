# Folding omni-wheel infantry that fits the tunnel (RM2026, TCR)

<!-- source: https://bbs.robomaster.com/article/1943679 -->
<!-- section: mechanical/infantry -->
<!-- about: Design note on an omni-wheel infantry that folds to 245 mm, covering battery mount, suspension, ammo feed and known faults. -->

Six-page design note from team TCR on the mechanical structure of its RM2026 omni-wheel infantry, whose gimbal folds so it can drive through the tunnel. Started a month before the southern regional and revised before the national finals, for two iterations in total.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/09acfefd7d7f4e07a72b0a3a6e5455fa1787734490289/%E3%80%90RM2026-%E8%BF%87%E6%B4%9E%E6%8A%98%E5%8F%A0%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E5%BC%80%E6%BA%90%E3%80%91%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%E5%98%89%E5%BA%9A%E5%AD%A6%E9%99%A2-TCR%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/1943679) · 6 pages · TCR, Xiamen University Tan Kah Kee College · 2026

## Key points

- Height drives the whole design: the folded robot is held to 245 mm to clear a 250 mm tunnel. The folded gimbal must also stay clear of the chassis so the robot can keep spinning while folded. A third goal was simple cable routing, with hard-to-reach areas needing almost no maintenance.
- The gimbal comes from the team's earlier active-suspension infantry. That robot could lower its suspension and this omni chassis cannot, so the folded gimbal's intrusion into the chassis space had to be reworked.
- The team calculated 50 mm ground clearance and a 374 mm wheelbase as good values for climbing slopes. They note real wheels touch over an arc, so the wheelbase need not be that short, and guide rollers under the chassis can prevent high-centering.
- The battery lies sideways on a hinged plate that swings out for changes, and a mechanical stop traps it once closed. The team cites a battery coming loose at a 2024 event as the lesson. Upside-down mounting was rejected because a stuck projectile might switch the battery off.
- The battery plate is locked with several M4 screws. Latch-style quick releases were considered and dropped. The team found screws simple and very reliable, and says its crew could still change batteries quickly mid-match.
- The outer bumper frame is 12 mm thick POM, chosen because it is self-lubricating and absorbs impacts well, since the operator fights at close range and collisions are expected.
- Wheel modules use a single-stage NW planetary gearbox in place of the stock 3508 gearbox, for a better-suited ratio and higher efficiency. The layout follows an open-source wheel module credited to 'Wudahu' (Five Great Lakes).
- Suspension is a linear slider with 90 mm all-metal aluminum shocks. The team removed the rod-end bearings' inner rings and replaced the M3 mounting screws with 6 mm shoulder bolts. It reports only 2-3 loose-screw incidents in 19 University Championship matches.
- The ammo feed uses ACE's open-source bearing-type feeder wheel with a 2006 motor to save space. The U-bearing hard stop was too stiff and caused jams, so the robot competed without the single-shot stop.
- Admitted faults: the gimbal uses a DM4310 because the DM4340 was out of stock, and it shakes when upright and spinning unless braced against its hard stop. The electronics bay limits pitch, so the robot cannot hit the outpost. The folding axis can deform under outside force and needs strengthening.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Height limit, design goals and overall approach |
| 1-3 | Chassis layout, slope clearance and hinged battery mount |
| 3-4 | POM bumper frame, ammo feed, wheel modules and suspension |
| 5 | Gimbal origin and motor substitution |
| 6 | Known problems to fix before copying the design |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
