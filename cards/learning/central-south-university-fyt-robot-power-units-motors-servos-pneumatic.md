# Central South University FYT: robot power units (motors, servos, pneumatics), RM2025 training

<!-- source: https://bbs.robomaster.com/article/345274 -->
<!-- section: learning/mechanical-courses -->
<!-- about: Beginner slides on choosing robot actuators: air cylinders, servos, M3508, M2006 and GM6020 motors, springs and rubber bands. -->

A 16-slide beginner lecture for new mechanical group members, dated December 2024, from the FYT team at Central South University. It is part of their RM2025 training set (07 on the cover slide, 08 in the file name) and surveys the actuators used on RoboMaster robots.

[Chinese PowerPoint file](https://bbs-web-static.robomaster.com/bbs-prod/2814a19f4be041a19c06cefb8b192466/08_%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%AE%BE%E8%AE%A1_%E5%8A%A8%E5%8A%9B%E5%8D%95%E5%85%83.pptx) · [Forum post](https://bbs.robomaster.com/article/345274) · 16 slides · FYT, Central South University · 2025

## Key points

- Pneumatics suit simple mechanisms: air cylinders are fast and mechanically simple but only move between two end positions, and the design must leave room for their length.
- Cylinder force is pressure times piston area. The slides give about 0.2 s for an unloaded stroke and warn that it slows under load.
- Mount cylinders to the frame with rod-end (fisheye) bearings or flat I-shaped joints. Decide which end is fixed and which moves, then plan the air lines and solenoid valve.
- Servos are only for very light loads that need a set angle. They burn out easily if stalled, and most cannot turn a full revolution, so check the range (90, 180 or 360 degrees).
- M3508 with C620 ESC is the usual choice for friction wheels and drive wheels. Listed figures: 482 rpm no-load, 469 rpm rated, 3 N·m rated torque, 4.5 N·m maximum.
- M2006 P36 with C610 ESC fits tight, low-torque spots such as the infantry feeder wheel or the hero's scope. Listed figures: 500 rpm no-load, 416 rpm and 1 N·m rated.
- GM6020 is the usual gimbal motor and is also used in arms. Its ESC is built in and it has an 18 mm hollow shaft. Listed figures: 320 rpm no-load, 132 rpm and 1.2 N·m rated.
- Springs and rubber bands give burst force. Springs are awkward to anchor to the frame, and rubber band stiffness changes a lot with temperature.
- Hydraulic drive is listed as banned in the competition. Check the current rules before relying on this.
- Check motor details against the datasheets: the M3508 slide calls the planetary gearbox the stator, which is a loose description.

## Where to look

| Slides | Topic |
|---|---|
| 2-3 | Parts of a machine and types of drive |
| 4-8 | Air cylinders: types, parts, mounting and use |
| 9 | Servos and their limits |
| 10 | Motor types, encoders and ESCs |
| 11 | M3508 and C620 |
| 12 | M2006 P36 and C610 |
| 13 | GM6020 |
| 14 | Mounting motors |
| 15 | Springs and rubber bands |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
