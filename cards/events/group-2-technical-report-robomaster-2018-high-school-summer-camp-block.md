# Group 2 Technical Report, RoboMaster 2018 High School Summer Camp (block-stacking robot)

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: 2018 high school summer camp report on a block-gripping mecanum robot, with sizing, PID gains, a map-filling algorithm and frank build mistakes. -->

Report by a seven-student group at the RoboMaster 2018 high school summer camp, on a mecanum robot that grips and lifts toy-brick blocks onto an 8x8 map. The task was specific to that camp and is not an RMUC or RMUL game, so only the general build lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/191329t3vkvpsi3s6vspz3.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 17 pages · RoboMaster 2018 High School Summer Camp, Group 2 · 2018

## Key points

- Layout: four M3508 motors with C620 ESCs drive the chassis, one M3508 runs the belt lift, and one M2006 with a C610 ESC turns the gripper screw. A 6623 motor moves a single-axis (pitch) gimbal that carries the main controller and video link.
- The robot carries one block at a time. The group judged that gripping takes far longer than driving, and that block storage would make the robot too wide for the resource area.
- Sizing: blocks are about 124 mm wide with 188 mm gaps, so the group capped robot width at 500 mm. They used a 270 mm wide plate, 330 mm track and 360 mm over the wheels, leaving about 70 mm per side to neighboring blocks.
- The gripper uses a screw with opposite threads at each end, plus a guide rod to stop the jaws rotating. It was compact and easy to make, but screw friction and limited M2006 torque made gripping slow.
- In matches the gripper sometimes closed too loosely or so tightly that the block slipped out, which they tie to abnormal M2006 position feedback. Their suspected, unproven cause: the C610 terminal resistor is off by default, unlike the C620.
- The first lift belt (5M, 15 mm wide) needed a pulley so wide that it blocked the screw holes between the M3508 and its mount. They switched to a belt from camp stock and traded with another group for a matching pulley.
- When told to strafe, the robot pivoted around one rear wheel. The upper plate was bending the lower plate and lifting a wheel; removing several connections between the plates reduced the problem a lot.
- Lift, gripper and pitch each use nested position and speed PID loops, and the report lists the gains. The lift is tuned to move gently so blocks do not slip; the gripper is tuned as fast as possible without shaking.
- A depth-first search fills the map by linking same-color castles, solving contest-size maps in milliseconds. It was tested on more than 180 levels from the FreeFlow game.
- They wrote OpenCV map readers that split the image into 64 cells and classify color, but did not plan to use them in matches: two minutes were allowed for data entry and vision needed good image quality.
- Admitted problems: slow, error-prone SolidWorks work by beginners, loose screws and misplaced parts when nobody checked assembly, and mechanical delays that held up tuning. The technical lead also regrets criticizing teammates too harshly.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task analysis and why the robot carries one block |
| 2 | Wiring and overall electrical layout |
| 3-4 | Chassis, belt lift and screw gripper |
| 4 | Firmware changes and key controls |
| 4-6 | Map-filling search algorithm |
| 6-7 | User interface and vision map readers |
| 7-8 | Width calculation, gripper and belt choices |
| 8-9 | Strafing fault and its fix |
| 9 | PID gains for lift, gripper and pitch |
| 9-10 | Build and test process |
| 10-11 | Self-assessment by technical area |
| 11-17 | Personal reflections from members |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
