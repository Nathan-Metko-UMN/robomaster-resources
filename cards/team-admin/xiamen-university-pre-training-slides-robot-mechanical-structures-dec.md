# Xiamen University pre-training slides: robot mechanical structures (Dec 2021)

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: team-admin/training -->
<!-- about: Beginner slides from Xiamen University's team on chassis, suspension, gimbal, shooter, gripper and transmission basics, with examples from its 2021 infantry. -->

Beginner slide deck from the Xiamen University robotics team, dated December 2021, that introduces new members to chassis, gimbal, gripper and transmission structures. It is an overview with few numbers. The suspension and feeder wheel sections each point to a 2021 infantry design.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TrainingCourseware/pre-training/%E5%85%88%E6%9C%9F%E5%9F%B9%E8%AE%AD-%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 41 pages · Xiamen University robotics team · 2022

## Key points

- Wheel modules are typically a 3508 motor driving a mecanum wheel. The slides note that some teams had already moved infantry to swerve, which they say makes the whole robot lighter.
- A mecanum chassis uses two left-handed and two right-handed wheels, ideally with the rollers forming an X. Wheels tend to splay outward after long use, which loads them unevenly, speeds up wear and hurts driving, so design against it.
- Shock absorber stiffness largely decides suspension quality. Too soft and the spring sits over-compressed, unable to absorb impacts; too stiff and it barely compresses, so it absorbs little.
- Double-wishbone (parallelogram) suspension gives long travel, high ground clearance and strong damping, but takes up chassis space and has many parts to maintain. Suggested for robots that often cross rough terrain.
- Trailing-arm suspension is compact with few parts and suits most robots. It limits obstacle crossing, and the shock absorber takes heavy direct loads, so it wears faster.
- A laterally hinged suspension also damps well and suits rough terrain, but introduces wheel camber. The 2021 infantry used a vertical suspension instead.
- The yaw axis sits in the chassis and uses a motor, a slip ring to stop cables twisting, and a ring bearing. Plan for easy motor access during maintenance.
- Chassis frames are built mainly from either plates or tubes. Either way, the frame should carry the other mechanisms, survive impacts without deforming, and leave enough room for boards, battery and other parts.
- The 2021 infantry feeder wheel uses a cone so projectiles fall to the bottom layer by gravity, and bearings as the hard stop to cut friction and prevent jams.
- Friction wheel spacing affects both muzzle speed and accuracy. A barrel bore that is too large hurts accuracy, and one that is too small causes jams.
- Keep the pitch mechanism simple, since extra weight raises gimbal inertia. The gripper example uses a motor for pitch and an air cylinder to clamp.
- Timing belts do not slip and can hold position accurately, much like gears. Open-ended belts suit lifting loads such as a gripper; closed loops suit continuous rotation.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Chassis parts, wheel modules and mecanum layout |
| 9-12 | Suspension basics and shock absorber stiffness |
| 13-16 | Four suspension types compared |
| 17-18 | Yaw axis and slip ring |
| 19-22 | Other chassis components; tube and plate frames |
| 24-29 | Shooter: feeder wheel, barrel, friction wheels |
| 30 | Pitch mechanism |
| 31 | Gripper |
| 33-35 | Transmission types, gears and linkages |
| 36-40 | Belt and chain drives, timing belts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
