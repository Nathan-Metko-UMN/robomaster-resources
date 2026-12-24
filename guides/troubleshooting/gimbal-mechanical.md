# Gimbal mechanics: common problems

Mechanical gimbal faults: balance, yaw bearings, slip rings, wobble and drives. Check first that the center of mass sits close to the pitch axis and that a bearing, not the motor, carries the gimbal.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Pitch balance and load](#pitch-balance-and-load) · [Yaw bearing and mounting](#yaw-bearing-and-mounting) · [Slip rings](#slip-rings) · [Wobble and vibration](#wobble-and-vibration) · [Yaw drive and motors](#yaw-drive-and-motors) · [Layout and ammo feed](#layout-and-ammo-feed)

## Pitch balance and load

**The pitch motor overheats or is overloaded. How do I reduce the load?**  
Move the center of mass onto the pitch axis: enter real part masses in CAD, then add counterweight until the axis stays still at any angle. Keep inertia low. If the required torque still exceeds the GM6020 rating, add a linkage, belt, gears or lead screw. With top feed the load changes as ammo is used, so add feedforward in software. If balance is good, check the firmware. <sub>2018 to 2022 · threads [1](https://bbs.robomaster.com/article/9016), [2](https://bbs.robomaster.com/article/8293), [3](https://bbs.robomaster.com/article/6380), [4](https://bbs.robomaster.com/article/5832)</sub>

**How do I size a spring or cam to cancel gravity on the pitch axis?**  
Use k = m*g*L/(h1*h2). L is the distance from pitch axis to center of mass; h1 and h2 are the distances from the axis to the two spring mounts. The spring must act as if it had zero free length; a plain extension spring leaves an error. A cam that cancels gravity torque at every angle is another option, but its author had not tested it for long. Both avoid added counterweights. <sub>2021 to 2025 · threads [1](https://bbs.robomaster.com/article/760942), [2](https://bbs.robomaster.com/article/9322), [3](https://bbs.robomaster.com/wiki/4571/8561)</sub>

**The hero head drifts in pitch when the chassis moves or the robot fires. What helps?**  
Check that the shaft clamp is tight before adding a second GM6020: one team suspected a loose clamp was its real fault. Then balance the gimbal, add a constant-force spring, or drive pitch with a self-locking lead screw. For tuning, close the speed loop on gyro rate until the head stays where you push it by hand, then raise the position gain slowly. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/9643), [2](https://bbs.robomaster.com/article/6390)</sub>

**The muzzle kicks up or the gimbal shakes during continuous fire. How do I reduce it?**  
Make the barrel axis cross the pitch motor axis, and put the pitch axis in the same plane as the friction wheel centers, so recoil makes little torque about it. One team that changed its barrel axis reported some improvement, not a full cure. Also move the center of mass toward the axis and reduce inertia. Then check the friction wheel mounting and any speed difference between the two wheels. <sub>tested; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6721), [2](https://bbs.robomaster.com/article/4502)</sub>

**The pitch motor drives into its hard stop and heats up at power-on. Why?**  
Cut power at once. The encoder wraps from 8191 to 0 inside the pitch travel, so the loop drives the wrong way and stalls. In the reported case level read about 8000 and the lowest position about 230. Calibrating with the barrel inside the 0-230 range stopped the stall but cost upper travel, so it is only a workaround. The zero crossing itself is the cause. <sub>tested; 2016 · thread [1](https://bbs.robomaster.com/article/2524)</sub>

## Yaw bearing and mounting

**The screws on the GM6020 yaw motor shear or loosen and the gimbal falls off. How do I prevent it?**  
Let a separate bearing carry the gimbal and let the motor supply torque only. Use a crossed roller bearing, or a bearing seat with ordinary bearings, which is lighter. Never use the slip ring as the bearing. If you must keep the direct mount, add a part that clamps around the rotor shell; one team reported a big improvement. Do not overtighten it, or the motor can be damaged. <sub>tested, staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8272), [2](https://bbs.robomaster.com/article/7435), [3](https://bbs.robomaster.com/article/6749), [4](https://bbs.robomaster.com/article/6157)</sub>

**Which bearing should I use for the yaw axis?**  
Best but most expensive: crossed roller, such as RA9008 (90x106x8 mm, 120 g) or RAU9005 (90x101x5 mm, 56 g). Cheaper: four-point contact KA035XP0 (88.9x101.6x6.35 mm, 82 g), usually with more play, or two thin-wall ball bearings clamped between plates. A large deep groove bearing worked on one 2021 hero; some doubt it for infantry or ramp jumps. Lazy Susan bearings are cheap, but their play grows. <sub>2020 to 2024 · threads [1](https://bbs.robomaster.com/article/9593), [2](https://bbs.robomaster.com/article/9577), [3](https://bbs.robomaster.com/article/8656), [4](https://bbs.robomaster.com/article/7707)</sub>

**Our crossed roller bearing is stiff to turn. Is that normal?**  
No, it should turn with low resistance. The usual cause is clamping: too much pressure on the outer ring removes the internal clearance. Remove the screws and refit them evenly in a diagonal pattern. If it was just packed with grease, take some out, because too much grease also makes it stiff. <sub>2021 · threads [1](https://bbs.robomaster.com/article/8236), [2](https://bbs.robomaster.com/article/8128)</sub>

**How should I connect the yaw motor to a gimbal that already has its own bearing?**  
Use a coupling or a flexible spiral-shaped plate, not a rigid mount. The motor and the bearing are never perfectly coaxial and square, so a rigid joint over-constrains and squeezes the motor. The SJTU 2020 infantry uses an RA9008 bearing with a flexible plate. Plan how the joint will be assembled and taken apart. <sub>staff; 2017 to 2020 · threads [1](https://bbs.robomaster.com/wiki/4571/7501), [2](https://bbs.robomaster.com/article/6157), [3](https://bbs.robomaster.com/article/2975)</sub>

**Bearings are loose in their seats, or must be hammered in. How should I design the seats?**  
Choose a fit for every seat and shaft and write the tolerance on the 2D drawing; equal nominal sizes alone give random fits. Against tilting, space two deep groove bearings apart with a sleeve on the inner rings. Let the shaft shoulder cover about 2/3 of the inner ring so the bearing can be removed. A 0.5 mm recess locates a bearing axially, not sideways. Clearance fits allow slight wobble. <sub>2015 to 2017 · threads [1](https://bbs.robomaster.com/article/2975), [2](https://bbs.robomaster.com/article/298)</sub>

## Slip rings

**Which slip ring fits a GM6020 yaw axis, and how do I mount it?**  
Use a 15.5 mm outer diameter ring; it slides into the hollow center of the GM6020. A 24-wire version at 2 A per wire is a common choice. If it has no flange, make a sleeve with a flange that bolts to the motor or gimbal, or fix it with glue or an interference fit. Before buying, compare current, voltage, number of circuits and hole pattern. <sub>tested; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/811243), [2](https://bbs.robomaster.com/article/8314), [3](https://bbs.robomaster.com/wiki/4571/7501), [4](https://bbs.robomaster.com/article/7028)</sub>

**Slip ring wires keep breaking, or swapping the ring takes too long. What should I change?**  
Avoid bare wire-to-wire solder joints: the stiff end snaps when bent. Put aviation connectors on both ends, pot the joints with epoxy and carry spare sets. The GX16-10 plugs in thread 1 pass through the GM6020 hollow shaft (18 mm), but some GX16 plugs are too wide, so measure before you order. One 2021 hero used 3.5 mm bullet connectors instead. Also check the current per wire: one team blamed overload for broken wires. Split each power line over several circuits. <sub>tested; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/811243), [2](https://bbs.robomaster.com/article/8415), [3](https://bbs.robomaster.com/wiki/4571/7501), [4](https://bbs.robomaster.com/article/4026)</sub>

**How should I assign the wires of a 24-wire slip ring?**  
Example from a 2025 regional, 2 A per wire: referee cable 4 (CANH, CANL, 12 V, GND), referee serial 3 (TX, RX, GND), user CAN 2, Ammo-Booster 24 V 3 and gimbal 24 V 3 (one spare in each), mini PC 24 V 3, shared power ground 6. The referee cable has its own M8-4 connector; the rest use a GX16-10. To save wires, put a controller on each side and link them over CAN. <sub>tested; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/811243), [2](https://bbs.robomaster.com/article/4441)</sub>

**Can I run a USB camera cable through the slip ring to a computer in the chassis?**  
Avoid it; put the computer on the gimbal. One team found a USB slip ring very unstable in 2020. A maker's engineer said USB 3.0 cannot pass a through-bore ring without fiber conversion. If you must, order a ring made for that protocol, since the internal isolation differs. Test every signal line before building around it: one ring passed power but no usable signal. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8487), [2](https://bbs.robomaster.com/article/6475), [3](https://bbs.robomaster.com/article/3468)</sub>

**How do I get a slip ring with a large bore for a bottom-fed robot at low cost?**  
Stack two cheap off-the-shelf rings one above the other. A 2024 sentry got 16 wires this way for about 300 yuan instead of about 2000 for a custom ring. Its 4-wire ring has a 26 mm bore, 52 mm outer diameter and 2 A per channel, and passed the referee communication check. Search by dimensions. For custom rings check the outer diameter: a 67 mm bore was quoted at over 200 mm. <sub>tested; 2018 to 2024 · threads [1](https://bbs.robomaster.com/article/9663), [2](https://bbs.robomaster.com/article/5033)</sub>

**Can we build our own PCB slip ring?**  
Yes. ARTINX (SUSTech) shared a 2026 design for about 22 yuan: two PCBs with battery spring contacts, bearings 61705 and 61707, PETG prints and grease. Use tin plating on the inner board and immersion gold on the outer. Solder the springs on a hot plate with little solder. It ran 12 h at 3 rev/s, but one failed after about half a season. It may not fit the 2027 armor plate spacing. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/1969968)</sub>

## Wobble and vibration

**The gimbal nods or wobbles in a regular rhythm while the robot spins. What should I check?**  
Level it over the suspension. Put a phone level on the gimbal, separate gimbal and chassis motion, turn one full circle, and adjust the spring preload on the side that leans. Or put each wheel on a scale and adjust until the loads match. Then check that the yaw axis is square to the chassis, that no suspension parts are loose, and that the center of mass is near the axis. <sub>2022 to 2024 · threads [1](https://bbs.robomaster.com/article/9627), [2](https://bbs.robomaster.com/article/8905)</sub>

**Mecanum wheel vibration reaches the gimbal and hurts accuracy. Is suspension tuning enough?**  
Probably not. Even unworn mecanum wheels shake the robot periodically, because the contact point moves. Stiffen the whole path: frame, yaw axis, gimbal frame and pitch axis, so that the first vibration mode moves away from the wheel frequency. Suspension with a hard stop and no preload, or without damping, also behaves differently from a simple spring-damper model. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7585)</sub>

## Yaw drive and motors

**Should yaw use a direct-drive GM6020 or an M3508 with a timing belt?**  
Direct GM6020 suits light, top-fed gimbals. For a heavy or bottom-fed gimbal, use an M3508 with a belt: more torque, and a free center for ammo and slip ring. Dongguan University of Technology ran a 3:1 belt for over a year with a gimbal of nearly 4 kg and found it faster and easier to tune than its GM6020. It needs a high mounting point, and 2018 replies warn of play from M3508 gearbox backlash. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7921), [2](https://bbs.robomaster.com/article/7435), [3](https://bbs.robomaster.com/article/5849), [4](https://bbs.robomaster.com/article/5838)</sub>

**How does a belt-driven M3508 yaw axis find its zero after a power cycle?**  
Add a homing sensor. With a reduction stage, the motor encoder alone does not give the absolute yaw angle after a restart. One proven design puts a reflective photoelectric sensor beside the driven pulley for homing, then uses the M3508 encoder. An absolute encoder on the axis also works but costs more. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7435)</sub>

**The yaw timing belt climbs up the pulley or runs loose. How do I fix it?**  
Climbing: the pulleys are probably not in one plane. The locking bushing pulls the motor pulley upward as you tighten it, so allow for that and check alignment again afterwards. Loose: make the center distance adjustable, or press a movable tensioner on the belt; a bearing on a bolt is enough. For a joint with limited travel, cut the belt and clamp its ends. <sub>2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7435), [2](https://bbs.robomaster.com/article/3920)</sub>

**Is an M2006 good enough for a gimbal, and what are the alternatives?**  
No. It is too weak for an infantry gimbal, and its gearbox backlash makes tuning hard; on a drone, the aim drifted after a few shots. Use a GM6020, or at least an M3508. The Damiao DM6220 is a cheaper option for a small test gimbal, but its screw pattern and size differ, so GM6020 parts do not fit. A harmonic reducer is probably not needed: balance the gimbal first. <sub>2018 to 2026 · threads [1](https://bbs.robomaster.com/article/2205645), [2](https://bbs.robomaster.com/article/7370), [3](https://bbs.robomaster.com/article/6799), [4](https://bbs.robomaster.com/article/4715)</sub>

## Layout and ammo feed

**Should ammo feed from the top, from the chassis, or from a magazine above the yaw axis?**  
Top feed is simplest, but heavy, and balance shifts as ammo is used; 750 projectiles weigh about 2.4 kg. Bottom feed gives a light gimbal that is easier to tune, but the long path causes jams, empty shots and uneven muzzle speed, and may take over a season to make reliable. Semi-bottom feed shortens the path but adds yaw inertia, so use a geared or belt yaw drive. <sub>2018 to 2022 · threads [1](https://bbs.robomaster.com/article/9194), [2](https://bbs.robomaster.com/article/9171), [3](https://bbs.robomaster.com/article/7921), [4](https://bbs.robomaster.com/article/5195)</sub>

**Large projectiles jam in the gap at the hero pitch axis. How do I close the gap?**  
Cover the lower gap with a piece of 11 mm wide steel tape measure. Fix one end to a printed part and let the other slide in a printed channel along the feed tube. Mount it convex side up, so it resists projectile pressure but still bends into the channel. The team reports -20 to +40 degrees of pitch. The upper gap still needs a guide rod. <sub>tested; 2021 · thread [1](https://bbs.robomaster.com/article/8346)</sub>

**How do I keep a folding two-stage pitch gimbal stiff once it is extended?**  
Use a self-locking linkage on the large pitch stage, so the linkage holds the load mechanically when extended. The South China Agricultural University team Taurus used this on three robots with good results and shared its 2026 files. First decide whether you really need a large pitch range: on a robot that must fit the 250 mm tunnel it requires folding, which adds complexity. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1970152)</sub>
