# SJTU Jiaolong Mechanical Group Training Handbook V1.0: common robot parts (October 2020)

<!-- source: https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook -->
<!-- section: mechanical/design-skills -->
<!-- about: Beginner handbook of common robot parts from SJTU's mechanical group, with plate thickness, tolerance, fastener, bearing and motor advice. -->

Beginner parts guide by the mechanical group of Shanghai Jiao Tong University's Jiaolong team, dated October 2020. It surveys materials, fasteners, bearings, springs, pneumatics, motors and transmissions. Much is generic (Baidu Baike is its only citation); the team's own habits are the useful part.

[Chinese PDF](https://raw.githubusercontent.com/SJTU-RoboMaster-Team/Robomaster-training-handbook/main/RobomasterV1.pdf) · [Repo](https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook) · 29 pages · Jiaolong, Shanghai Jiao Tong University · 2021

## Key points

- Carbon fiber plate: 4 mm is the default (loads around 100 kg). Use 1 mm for unloaded parts with no stiffness need, 2 mm for light loads around 10 kg, and 8 mm for heavy load, high stiffness or big impacts.
- Hole tolerances differ by material. Carbon plate holes come out about 0.1 mm small, so draw an M4 hole at 4.1 mm. Laser-cut acrylic holes come out about 0.1 mm large, and 3D-printed parts run about 0.5 mm oversize.
- Aluminum square tube is the main frame material, with 1-3 mm walls. At equal mass, a larger tube with a thinner wall is stronger, so increase the section before the wall thickness. Simulate strength before cutting lightening holes.
- Bolts through hollow tube can dent the wall: add washers, do not overtighten, and fill the tube with acrylic or a machined insert if it needs more crush resistance.
- Fiberglass plate is slightly weaker and heavier than carbon but cheaper, so the team uses it for test versions and for final robots when money is short. Acrylic is for prototypes only. Round all plate corners to limit stress concentration.
- Fasteners are mostly M3, M4 and M5 socket head cap screws with locknuts. Model the bolts in CAD, because head, nut and tool clearance clashes are easy to miss. T-nuts in aluminum extrusion have no anti-loosening feature.
- Bearing choices: flange bearings are widely used because they locate themselves axially, and crossed roller bearings are common on the gimbal yaw axis. Linear bearings need smooth, hard steel shafts; matte carbon tube is too rough.
- For shaft torque the handbook prefers keys, saying D-shaped shafts cannot guarantee concentricity or precision. Motor plates need a locating hole that fits the motor's round boss, and must leave lights, switches and connectors reachable.
- Pneumatics follow a simple chain: a bottle (usually steel, rated 30 MPa), a regulator set to about 1 MPa, solenoid valves, then usually double-acting air cylinders. Check current rules before copying these pressures.
- Motor figures given for the M3508 with C620 ESC: 220 W and 5 N·m peak, 150 W and 2.8 N·m continuous. The M2006 has similar speed in a much smaller, lighter package; the GM6020 is the usual direct-drive gimbal motor.
- Two details are wrong. Bolt grades 8.8 and 10.9 are given as shear strengths in GPa; use a standard fastener table instead. The spring rate formula lists G as 8000 (steel wire) and 7200 (stainless) in MPa, about ten times too low, so results in N/mm would be too low as well.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Aluminum square tube, carbon tube, aluminum extrusion |
| 6-8 | Carbon, fiberglass and acrylic plate: thickness and tolerances |
| 8-9 | Machined and 3D-printed parts |
| 9-11 | Bolts, nuts and screw types |
| 11-14 | Brackets, flanges, couplings, hinges, pins, keys, rivets |
| 14-17 | Bearing types and uses |
| 17-19 | Springs, with compression spring rate formula |
| 19-21 | Pneumatics: bottle, regulator, solenoid valve, air cylinder |
| 21-24 | Motor terms; M3508, M2006, GM6020; motor mounting |
| 24-25 | Servos |
| 25-27 | Timing belts, chains, ball screws, gears |
| 28-29 | Retaining rings, standoffs, linear rails |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
