# SJTU Jiaolong: how to design light, strong structural parts (serial-leg infantry hip, RM2025)

<!-- source: https://bbs.robomaster.com/article/803691 -->
<!-- section: mechanical/design-skills -->
<!-- about: Step-by-step method for light, strong structural parts, shown on a balancing infantry hip joint with load estimate, simulation and impact test. -->

An 8-page design guide by a member of Shanghai Jiao Tong University's Jiaolong team, released with their RM2025 serial-leg infantry CAD. It follows one machined aluminum hip part from load estimate to impact test. The text refers to the 2024 season balancing infantry.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4c539aa475a642f2a6b311ffbdaa0f5d1760023960315/%E7%BB%93%E6%9E%84%E4%BB%B6%E8%AE%BE%E8%AE%A1%E6%B5%81%E7%A8%8B%E7%BB%8F%E9%AA%8C%E6%80%BB%E7%BB%93.pdf) · [Forum post](https://bbs.robomaster.com/article/803691) · 8 pages · Jiaolong, Shanghai Jiao Tong University · 2025

## Key points

- The team works in five stages: load cases, structure, simulation, physical test, iteration. They rate the first two as most important, because later stages only tune details and cannot rescue a bad basic layout.
- The governing load for the hip part is a side hit on the wheel. The long lever arm from wheel to hip axis creates a large tipping moment. Hits on the gimbal, armor plates and joint motors, plus chain tension and motor torque, are secondary.
- Worst case assumed: an equal-mass robot hits the wheel sideways at 3 m/s with the leg fully extended. The collision is perfectly inelastic, and the half of the kinetic energy that is lost all becomes elastic energy in the leg.
- To turn energy into force, they treat the thigh as a leaf spring. In SolidWorks Simulation they fix the hip end, load the knee along the joint axis at several forces, and fit the stiffness k from the deflections.
- The estimate gives about 700 N of impact force, which the hip sees as a 700 N load plus a 280 Nm tipping moment.
- Material goes along the load path. Force enters through 6 holes at the hip shaft, then runs down to the chassis crossbeam and up to the gimbal support, so two thick full-height beams link those points. Ribs for secondary loads are much thinner.
- Add material in the bending direction: the guide credits depth there with a cubed effect and width with only a linear one. This is why the main beams are flat in section and the joint motors sit inside wide, thin rings.
- Make room for other parts last, then reinforce. Holes for the motor tensioning mechanism had to cut into both main beams, so the beams were thickened around them.
- In simulation, aim for even stress along the whole load path instead of an exact strength limit, since loads and material data are uncertain. The 6061 aluminum part peaked slightly below half of yield, a safety factor above 2.
- For the physical test they mounted the shaft assembly and thigh, then struck the thigh end with a heavy object. The part was strong enough. They later designed a drop-weight rig, where mass and height set the impact force.
- Admitted trade-off: the process chases minimum weight and largely ignores machining cost. If weight matters less, split the part into several pieces and skip fine lightening cuts to make it cheaper and easier to machine.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, five-stage process, views of the hip part |
| 2-3 | Load cases and worst-case force estimate |
| 3-4 | Structure rules and load paths |
| 4-5 | Bending direction and flat main beams |
| 5 | Making room for other parts and reinforcing |
| 6-7 | Simulation setup and stress result |
| 7-8 | Impact test |
| 8 | Iteration, lessons and cost trade-off |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
