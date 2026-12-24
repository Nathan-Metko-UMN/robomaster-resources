# Capital Normal University PIE Team: RM2021 Season Summary (first offline season)

<!-- source: https://bbs.robomaster.com/article/8461 -->
<!-- section: team-admin/knowledge -->
<!-- about: Season summary from a small first-time team: infantry, hero and sentry faults with fixes, plus team rules, roles, tools and frank management lessons. -->

A 47-page season summary by the PIE team of Capital Normal University (Beijing), dated August 2021, after its first in-person RoboMaster season. Mostly team management, with 2 pages of robot faults and fixes. It is old: check match tactics and rule-dependent advice against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/25/160249klia5flm7yzo7fbm.attach/%E9%A6%96%E9%83%BD%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6%20PIE%E6%88%98%E9%98%9F%20%E6%80%BB%E7%BB%93%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8461) · 47 pages · PIE, Capital Normal University · 2021

## Key points

- Ramp jump: early infantry tests landed on the aluminum tubes first, sometimes costing armor plate HP. More speed alone still led to a rollover. Moving the guide wheels closer to the front tubes at a shallower angle made guide and mecanum wheels touch down together.
- The 3508 gearbox was changed from 1:19 to 1:14 for more ramp speed. This improved the takeoff attitude, but the operator must line the robot up precisely in the run-up zone.
- Main infantry fixes: 0.5 mm shims stopped plates rubbing in pitch, threadlocker cured loose friction wheel screws, and trimming a protruding 1.5 mm carbon fiber guard ended a jam at the feeder wheel exit.
- Static on the chassis was blamed on conductive copper standoffs under the supercapacitor driver board. The team switched to nylon standoffs and screws, with glue.
- Hero could not fire in a match: referee system power dropped at match end and reset the gimbal C board but not the chassis C board, so their shooting states went out of sync. The fix was an operator key that clears the state.
- Venue lighting disturbed the sentry's infrared rail sensors, and it hit the rail ends repeatedly. The team replaced interrupt triggering with polled IO reads and switched the detection order by red or blue side.
- The supercapacitor charging module failed twice, once after board washing and once between matches. Cause unproven; a loose center pad was suspected. The team advises more solder there, and a TPS43060 footprint change to WQFN-16 worked.
- Planned power change: in over-power mode the supercapacitor fed the chassis alone, wasting the power management module's allowance. The next version should only supply the part above the power limit.
- Staffing was the main weakness: just over 10 members, 4 people on drawing and assembly, and 1 embedded member who tuned three robots and also operated. That left almost no operator practice, so tactics were made up on site.
- Mechanical work took nearly the whole season and left about one week for embedded and vision tuning. The team wants stricter progress checks and early warnings from embedded when a design is hard or impossible to control.
- A skilled first-year was given vision code without the full training course. Disagreements and time conflicts then delayed power rune work, so the team now wants every recruit to finish all training.
- Reusable admin content: a six-stage development flow (1-2 weeks concept, 1 month CAD, 1 month build, 1-2 weeks test), task tracking in ONES, weekly group meetings, spending flows, and role descriptions with headcounts.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Open-source posts, training videos and instrument lending |
| 7-8 | Infantry mechanical faults and fixes |
| 8 | Embedded faults on sentry and hero; circuit faults and planned changes |
| 9 | Operator selection and 3V3 infantry tactics |
| 11-13 | Development stages, task review and decision rules |
| 14-17 | Meetings, attendance, spending, penalties, training and leaving rules |
| 18-20 | Equipment, lab and cleaning rules |
| 20-24 | Role descriptions, headcounts and recruiting criteria |
| 25-26 | Workspaces, machine tools and parts inventory |
| 27-34 | Collaboration tools: NAS, WeCom, Git, Inventor shared views, MindMaster |
| 35 | Knowledge handover: what is archived and where |
| 36-37 | Publicity channels and sponsorship flyer |
| 39-40 | Overall schedule and how groups should coordinate |
| 41-46 | Schedules and management problems by group: mechanical, embedded, vision |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
