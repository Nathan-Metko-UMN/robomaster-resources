# Linked front-rear air cylinder suspension for a hero chassis, HIT Weihai (2021 talk)

<!-- source: https://bbs.robomaster.com/wiki/697214/7947 -->
<!-- section: mechanical/chassis -->
<!-- about: Slides on a hero chassis suspension that links front and rear wheels through one sealed air cylinder per side, with spring versions compared, a force curve and ANSYS checks. -->

Slides from a guest talk at the RMUL Shandong regional exchange, dated February 2021, by a member of the Harbin Institute of Technology, Weihai team. They explain why the team's mecanum hero chassis replaced slide-mounted springs with one sealed double-rod air cylinder per side.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202102/04/151526od661d36sdr8z9r1.attach/%E5%93%88%E5%B7%A5%E5%A4%A7%E5%A8%81%E6%B5%B7-%E6%B1%9F%E5%AE%88%E8%BE%BE%EF%BC%9A%E7%BA%B5%E5%90%91%E8%81%94%E5%8A%A8%E5%8D%8A%E7%8B%AC%E7%AB%8B%E5%BC%8F%E6%B0%94%E7%BC%B8%E8%BF%9E%E6%9D%86%E6%82%AC%E6%8C%82.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7947) · 18 pages · Harbin Institute of Technology, Weihai · 2021

## Key points

- Layout: each side has one horizontal cylinder between the front and rear wheels. Each wheel sits on a pivoting arm, and a short link joins the arm to one end of the piston rod. A bump at one wheel therefore pushes the other wheel down.
- Why link front and rear: both wheels stay pressed on uneven ground, so grip is kept. It also avoids the rebound hop of fully independent shocks, which the author says shifts the trajectory when shooting on the move.
- Version 1, springs on a slide rail, coped with small fast bumps but briefly stopped working on large slow hits such as dropping off a step or a ramp jump. The cause was the extra fore-aft freedom of the slide. A sketched fix uses two sliders and three springs.
- Version 2 added dampers: HITI-85-24-30-20-2-MNS shocks, ACD-2030-1 dampers and a dual-shaft slide rail. The team lists its faults as bulky, heavy, complex, and hard to assemble or repair because everything sits inside one mounting sleeve.
- Final part: a MAD-25x30 double-rod cylinder (by the usual naming, 25 mm bore and 30 mm stroke) replaces the rail and slider. Sealed air pushes back like a spring that stiffens with travel. The team says it handles both small fast and large slow hits, and is lighter and much easier to repair.
- Tuning needs one variable, the air pressure in the cylinder. Stiffness can be set steplessly for a different robot weight or terrain, which keeps testing cheap. Photos show hand valves on the air lines.
- Calculated force curve with a 1 atm (0.101 MPa) fill: about 50 N near zero travel, about 200 N at 23 mm and about 340 N at 27 mm. The team says the 200 N value meets its need, but calls it theoretical.
- ANSYS static check of the arms with four 93.28 N bearing loads gives a peak stress of about 29 MPa. The rod, fixed at the piston with 110.6 N at each end, shows about 38 MPa and 0.137 mm deflection. These are static loads, not landing impacts. The runs are dated May 2020.
- Limits: the slides claim high reliability but give no measured drop, ramp or leak data. The motion and ramp videos appear only as still pictures, and no CAD or full dimensions are included.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Spring and slide rail version, its failure on big hits, three-spring fix |
| 6-7 | Spring-damper version: force diagram, CAD view, parts used, drawbacks |
| 9 | Cylinder choice |
| 10-12 | Cylinder linkage diagram, working principle, advantages, chassis photo |
| 14-15 | ANSYS loads, stress and rod deflection |
| 16 | Force against travel curve and formulas |
| 17 | Ramp climbing photo |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
