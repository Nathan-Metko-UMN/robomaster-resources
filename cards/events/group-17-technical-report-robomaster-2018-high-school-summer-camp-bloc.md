# Group 17 Technical Report, RoboMaster 2018 High School Summer Camp (block-stacking robot)

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school summer camp report on a 2018 block-stacking robot: claw, lift, sandwich-plate chassis, PID gains and a route-planning program. -->

Short report by a high school group at the RoboMaster 2018 summer camp on a robot that grabs, sorts and stores colored blocks, plus a route-planning program with a GUI. The camp used its own block-and-castle game, not RMUC or RMUL, so mainly the general design lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/200258wfx083fzp7anp47z.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-17%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 12 pages · Group 17, RoboMaster 2018 High School Summer Camp · 2018

## Key points

- The claw grips blocks from the front in the vertical orientation, because the field drawings showed gaps too narrow to drive through. It also had to rotate and grip horizontally for the second, defensive phase.
- Gaps between blocks were about 185 mm and blocks 122 mm wide, so the track width was set to 580 mm. That lets the two front wheels fit into the gaps beside the outer blocks.
- The lift uses 3508 motors pulling cable-driven slides. Six MG995 servos run the claws: four on the large claw and two on the small one. A storage cabinet holds blocks separately so a chosen color can be taken out.
- GM3510 motors drive the lead screws because they have no gearbox and spin fast, about 1200 rpm according to the manual.
- The chassis was designed after the elevator, so that it would not rule out storage and lift ideas early. It is two plates with the motors sandwiched between them; the team found it stiff, easy to wire and reliable in matches.
- Six PID controllers balance the left and right lift motors and hold lift position. Gains are listed, for example 3 / 0.1 / 0 for elevator balance and 1.5 / 0.03 / 0.5 for elevator position.
- Lift accuracy was disappointing. The team blames limit switches that were dropped because of bugs, and a heavy lift with no counterweight, which left the integral term too slow to remove static error.
- The claw almost never dropped a block, but the handoff between claw and storage cabinet worked only about 80% of the time.
- The planner finds paths linking same-colored castles so that the 64-cell board is filled. The C++ version without a GUI finds all routes in a few tenths of a second; the Java version with a GUI draws a best route in under 5 s.
- The first recursive search took 10-20 s on random boards. Caching earlier results cut the branching, and a 5 s cutoff returns a good answer when the best one takes too long. The team regrets not studying connection-state DP sooner.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task analysis, claw and storage requirements |
| 3-4 | Route search algorithm, two methods |
| 5 | GUI and embedded feature list |
| 6-7 | Claw, lift and chassis design |
| 7 | Dimensions, motor choice, PID gains |
| 7-8 | Algorithm complexity and improvements |
| 8 | Test results, problems, link to embedded code |
| 8-11 | Renders: claw, storage, first lift, second robot |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
