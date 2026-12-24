# SJTU RoboMaster mechanical training handbook: common machine parts (October 2020)

<!-- source: https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook -->
<!-- section: mechanical/design-skills -->
<!-- about: Beginner guide to materials, fasteners, bearings, springs, pneumatics, motors and transmissions for RoboMaster mechanical members, with practical tolerance and thickness tips. -->

A 29-page illustrated parts primer for new mechanical members, dated October 2020, from the Shanghai Jiao Tong University team's training handbook repository. It covers materials, fasteners, bearings, springs, pneumatics, motors and transmissions. It is an introduction, not a design manual.

[Chinese PDF](https://raw.githubusercontent.com/SJTU-RoboMaster-Team/Robomaster-training-handbook/main/Robomaster.pdf) · [Repo](https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook) · 29 pages · Shanghai Jiao Tong University (SJTU) RoboMaster team · 2021

## Key points

- Aluminum square tube is the default frame material, with 1-3 mm walls. For equal mass, a larger tube with a thinner wall is stronger, so increase the outer size before the wall thickness.
- Bolts through hollow tube can dent it: use washers, do not overtighten, and fill the tube (acrylic or a machined insert) where it must resist crushing. Tube holes usually come out slightly oversize, so no extra clearance is needed.
- Carbon fiber plate thickness guide: 1 mm for unloaded parts, 2 mm for light loads (around 10 kg), 4 mm as the normal choice (around 100 kg), 8 mm for high load, stiffness or impact.
- Holes in carbon plate come out about 0.1 mm small, so draw an M4 hole at 4.1 mm when precision is not critical. Round every corner to avoid stress concentration.
- Fiberglass plate is slightly weaker and heavier than carbon but cheaper; the team uses it for test versions, or final parts when money is short. Laser-cut acrylic is mainly for prototypes: holes run about 0.1 mm large and sheets are often under nominal thickness.
- 3D-printed parts run about 0.5 mm oversize by the team's estimate, and the handbook says not to use them as load-bearing structure. On machined parts, mark tolerances on every critical fit or the parts may not assemble.
- The team mostly uses M3, M4 and M5 socket head screws with lock nuts. Put bolts in the CAD model to catch head, nut and tool-access clashes, and always plan against loosening with lock nuts or threadlocker.
- Bearing choices: flanged bearings are widely used because they locate themselves axially; crossed roller bearings suit the gimbal yaw axis because one takes load from all directions. Linear bearings need smooth, hard steel shafts, not matte carbon tube.
- The pneumatic chain is a bottle (steel, rated to 30 MPa), a pressure reducing valve, a solenoid valve and usually a double-acting air cylinder. Working pressure is typically about 1 MPa; check current rules before relying on it.
- Motor roles: M3508 with C620 ESC for drive (listed at 2.8 N·m and 150 W continuous), M2006 with C610 where size and weight matter, GM6020 for gimbals. Mounting plates need a tight pilot hole for centering and must leave lights, switches and wires reachable.
- Two errors to avoid: page 9 reads bolt grades 8.8 and 10.9 as GPa of shear strength; they mean roughly 800 and 1000 MPa nominal tensile strength. Page 17 lists spring shear modulus G as 8000 (steel) and 7200 (stainless) MPa; those are kgf/mm² values, so use about ten times more in MPa.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Aluminum square tube, carbon tube and extrusion |
| 6-9 | Carbon, fiberglass and acrylic plate; machined and 3D-printed parts |
| 9-11 | Bolts, nuts and special screws |
| 11-14 | Brackets, flanges, couplings, hinges, pins, keys, rivets |
| 14-17 | Bearing types and uses |
| 17-19 | Springs, with the compression spring rate formula |
| 19-21 | Pneumatics: bottle, reducing valve, solenoid valve, air cylinder |
| 21-23 | Motor types and how to read motor parameters |
| 23-24 | M3508, M2006, GM6020 and motor mounting plates |
| 24-25 | Servos |
| 25-27 | Timing belts, chains, ball screws, gears |
| 28-29 | Retaining rings, standoffs, linear rails, further reading |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
