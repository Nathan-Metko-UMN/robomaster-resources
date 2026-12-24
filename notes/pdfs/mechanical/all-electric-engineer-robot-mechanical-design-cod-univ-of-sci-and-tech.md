# All-electric engineer robot mechanical design, COD (Univ. of Sci. and Tech. Liaoning), 2022

<!-- source: https://bbs.robomaster.com/article/9122 -->
<!-- section: mechanical/engineer -->
<!-- about: Design notes for COD's 2022 all-electric engineer: double-travel lift and slide, cable-driven claw, ore rotator, linked suspension, and the stiffness problems found in use. -->

Mechanical notes for the 2022 all-electric (no pneumatics) engineer robot by team COD, released with the open-source design in October 2022. Ore, rescue and obstacle tasks follow 2022 rules; later seasons changed them, so treat it as a source of mechanisms, not a full concept.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/05/191125wig2fkcpbv3pzm2b.attach/%E8%BE%BD%E7%A7%91%E5%A4%A7RM2022%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E6%8A%80%E6%9C%AF%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9122) · 22 pages · COD, University of Science and Technology Liaoning · 2022

## Key points

- Basic data: 36.3 kg, 590 x 590 x 595 mm, center of mass 230 mm high. Actuators are fourteen 3508 motors, three 2006 motors, one servo and one 50-size ducted fan.
- Signature mechanism: a double-travel sideways slide whose 3508 stays fixed. A timing belt moves a carbon strip carrying guide rollers and Kevlar line, so the claw moves twice as far as the belt and clears the chassis.
- The slide was sized to grab gold ores 2 and 4 on the large resource island, 640 mm apart, from one parking position. Drawer slides were too loose and flexible to guide the claw, so the team switched to paired MGN9C linear rails.
- The lift is a two-stage chain design with double travel. Elastic bands stretched between the stages when lowered act as gravity compensation; the team saw clearly better lifting in comparison tests.
- The claw closes by cable, like a bicycle brake, so its 3508 sits away from the claw and saves weight there. Steel cable runs in brake housing, flexible Kevlar winds on the motor, and a slack spare line is ready if the first snaps.
- A ducted fan on the claw blows ore into the exchange station once the RFID is read, and can also blow at darts. Hook-side Velcro on the fingers adds grip.
- The ore rotator has rollers on two perpendicular axes, driven by two 3508 and two 2006 motors. The 194 mm roller gap is slightly under ore size; spring couplings, elastic bands and a rolling gear let the rollers give way.
- Suspension links all four wheels: a rail joins front and rear arms on each side, and two bicycle brake cables join left and right. It leaves the chassis center free, and cables only needed tensioning at assembly.
- Wheels mount on one side only, with a clamping coupling and thrust bearing. To stop them splaying outward, keep the wheel-center offset close to the arm plate spacing, shorten the motor-to-pivot distance and add arm beams.
- Admitted failures: the second lift stage was not stiff enough and the forward drawer slides had play, so the sideways slide risked twisting and was never used in matches. The first lift stage also leaned forward and needed diagonal bracing.
- The robot was planned to carry three ores, one of them in the claw, but was built to carry two. The extra ore guides needed precise assembly, jammed and broke easily, and forced a full lift for each rotation; two ores were judged enough for the team's economy.
- Lift height was marginal for taking small-island ore while parked on the ground, and alignment was demanding; working from the ring highland went well. For the next version the team wanted suction cups, more stiffness, more lift height and vision.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Role and required functions |
| 5 | Robot data and actuator list |
| 6-7 | Wheel modules and preventing wheel splay |
| 8-9 | Cable-linked adaptive suspension |
| 10-11 | Double-travel lift and elastic gravity compensation |
| 11 | Rack-and-pinion forward extension |
| 12-13 | Fixed-motor double-travel sideways slide |
| 14-15 | Cable-driven claw and ducted fan |
| 16-17 | Two-axis ore rotator and storage decision |
| 18-19 | Tow rescue and card rescue mechanisms |
| 19 | Obstacle block carrier |
| 20 | Two-axis video link gimbal |
| 21 | Known problems and next steps |
| 22 | Other teams' designs used as references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
