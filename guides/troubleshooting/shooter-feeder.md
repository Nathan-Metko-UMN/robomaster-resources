# Shooter and feeder: common problems

Covers 17 mm and 42 mm shooters: jams, feeders, spread, muzzle speed and friction wheels. First check that every projectile reaches the friction wheels centered and at the same position; most spread and speed faults start there.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Ammo jams](#ammo-jams) · [Feed path and feeder wheel](#feed-path-and-feeder-wheel) · [Feeder control](#feeder-control) · [Spread](#spread) · [Muzzle speed](#muzzle-speed) · [Friction wheels](#friction-wheels) · [Shooter layout](#shooter-layout)

## Ammo jams

**Projectiles jam somewhere in the feed path. How do I find and fix the spot?**  
Run the feeder at the rate where jams just begin, then look for wear marks. Chalk dust on the projectiles also shows contact points. Put small bearings where projectiles rub, above all at the feeder outlet and barrel entry, so they roll instead of slide. Smooth rough parts and slightly enlarge the bore at joints. Test feeder and hopper off the robot first. Do not oil the projectiles. <sub>tested; 2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8042), [2](https://bbs.robomaster.com/article/7849), [3](https://bbs.robomaster.com/article/5718), [4](https://bbs.robomaster.com/article/5766)</sub>

**17 mm projectiles jam at the feeder wheel outlet. What should I change?**  
Set the wheel height so the teeth push the ball near its center; a wheel that sits too high traps the ball. Shape wheel and outlet guide as curves so the angle between them stays obtuse; a straight tangential exit pinches. Interleave a multi-layer wheel with the guide, and make the guide one piece with the housing. A soft flap over the inlet stops balls dropping in at the wrong moment. <sub>2015 to 2020 · threads [1](https://bbs.robomaster.com/article/7366), [2](https://bbs.robomaster.com/article/6373), [3](https://bbs.robomaster.com/article/5323), [4](https://bbs.robomaster.com/article/4776)</sub>

**Why do glowing 42 mm projectiles jam when white ones feed smoothly?**  
Widen the feeder wheel pockets and channel. Some glowing 42 mm projectiles (introduced in 2023) are larger than the white ones. Sort them with a gauge: one team found about 60% of those it checked failed. Sorting alone did not cure every jam. A stopgap on one center-feed hero was to remove the bearings in the lifting section and line its plates with PTFE tape. <sub>2025 to 2026 · threads [1](https://bbs.robomaster.com/article/1884015), [2](https://bbs.robomaster.com/article/9348)</sub>

**Projectiles stack up in the hopper and do not drop into the feeder wheel. What helps?**  
Add dividers or an agitator so projectiles cannot form a stable pile. Avoid a rough printed hopper floor. Check the gap under the feeder wheel: projectiles can wedge there if it is larger than their radius. Test with a full load, especially with 42 mm. For the official centrifugal feeder, fill the hopper before starting the motor and lower its speed. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/6509), [2](https://bbs.robomaster.com/article/6334), [3](https://bbs.robomaster.com/article/6373), [4](https://bbs.robomaster.com/article/6193)</sub>

**The shooter jams mainly when the gimbal pitches up. How do I fix it?**  
Find the exact point where projectiles stick, then add bearings there so contact is at the middle of the projectile and the push is horizontal. Without them the wheel can touch the upper half of the ball and lock. Cut the fixed contact points on the projectile to 2. One team cured it with a baffle inside the feed next to the feeder wheel. <sub>tested; 2015 to 2020 · threads [1](https://bbs.robomaster.com/article/7366), [2](https://bbs.robomaster.com/article/5766), [3](https://bbs.robomaster.com/article/698)</sub>

**The splitter in a 17 mm center-feed feeder wheel cuts or jams projectiles, or wobbles. What works?**  
Make the tip flexible and the part behind it stiff. One team prints it in TPU 95A with a cavity and inserts plate stock mid-print; it ran at 25 Hz with a 9-tooth wheel on an M2006. Another soft-splitter design ran 5 hours without a jam but broke at the soft-hard joint after about 20 hours, so carry spares. If the splitter shakes, add a fixing point; one team also went to thicker metal. <sub>2024 to 2025 · threads [1](https://bbs.robomaster.com/article/715915), [2](https://bbs.robomaster.com/article/55221)</sub>

**How should software handle a jam, and why does jam detection trigger at motor start-up?**  
Detect the stall, reverse the feeder wheel briefly, then feed again. A stalled feeder motor draws very high current, so this also protects the motor. Start-up looks like a stall: add a start-up flag that skips the jam routine until the motor is running. The source gives no delay value, so tune it on your feeder. Fix the mechanical cause as well. <sub>tested; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5718), [2](https://bbs.robomaster.com/article/5612), [3](https://bbs.robomaster.com/article/4282), [4](https://bbs.robomaster.com/article/4528)</sub>

**What must we retest when we get a new batch of projectiles?**  
Retest feeding, muzzle speed and spread, and leave margin below the speed limit. Size, weight and friction change between batches: in 2015-2016 teams measured 17 mm balls at about 16.7-16.8 mm and saw more jams with new, stickier ones. In 2016 a base robot lost health for overspeed because event projectiles left faster than practice ones. Measure a sample of your own. <sub>tested; 2015 to 2016; older gear · threads [1](https://bbs.robomaster.com/article/2712), [2](https://bbs.robomaster.com/article/2713), [3](https://bbs.robomaster.com/article/2363), [4](https://bbs.robomaster.com/article/1938)</sub>

## Feed path and feeder wheel

**How do I design the curved feed tube of a bottom-fed robot so projectiles do not jam?**  
Use few bends with a large radius and put bearings in them. The projectile should just touch each bearing; too high or too low both jam. Route the tube through the yaw and pitch axes so its length stays constant as the gimbal moves. Plan the pitch motor, transmission, feeder wheel and tube together. 3D-printed bends are good enough for most teams. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8185), [2](https://bbs.robomaster.com/article/7479), [3](https://bbs.robomaster.com/article/7462), [4](https://bbs.robomaster.com/article/6923)</sub>

**Which flexible or rigid tube should carry projectiles to the shooter?**  
For 17 mm, teams used soft spring tube of size 45 (presumably mm); it bends far, but worked only if the twist angle was not too large. For 42 mm, one reply names spring-reinforced hose with 45 mm inner diameter; rigid aluminum or printed sections also work. Avoid corrugated hose, above all right after the feeder wheel: its ribs slow projectiles, it deforms, and it limited yaw travel for one team. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8265), [2](https://bbs.robomaster.com/article/7878), [3](https://bbs.robomaster.com/article/5645), [4](https://bbs.robomaster.com/article/5636)</sub>

**Should we choose bottom feed or top feed?**  
Get top feed working first if you are a new team. Bottom feed takes weight off the gimbal and hardly changes accuracy, but adds some firing delay, leaves the last projectiles in the tube, uses chassis space and makes jams harder to reach. Half-bottom feed, with the ammo box on the yaw stage, is a compromise; the official infantry uses it. <sub>2017 to 2022 · threads [1](https://bbs.robomaster.com/article/9171), [2](https://bbs.robomaster.com/article/7479), [3](https://bbs.robomaster.com/article/6973), [4](https://bbs.robomaster.com/article/3858)</sub>

**How can a 17 mm feeder wheel exceed 20 rounds per second?**  
Give projectiles more time to drop in. One side-feed wheel has fewer teeth, with two projectiles per gap: on an M2006 it was steady at 20 Hz, had 0.8% jams at 23 Hz and 1.6% at 28 Hz. Drive the wheel through a coupling, not by screws into the M2006, and check printed parts monthly. Measure the real rate: one team's claimed 30 Hz was probably 25-28 Hz. <sub>2025 to 2026 · threads [1](https://bbs.robomaster.com/article/1883442), [2](https://bbs.robomaster.com/article/715915)</sub>

**Which motor should drive the feeder wheel?**  
Start with the M2006: small, light and strong enough for most infantry and sentry feeders, including bottom feed. If it stalls, smooth the ammo path before you change the motor. Some teams use an M3508 for more torque. In a rotating bottom feeder, leave clearance around the rotor and plan quick removal; one team's rotors seized in a tight printed housing. <sub>2018 to 2023 · threads [1](https://bbs.robomaster.com/article/9390), [2](https://bbs.robomaster.com/article/6973), [3](https://bbs.robomaster.com/article/5718), [4](https://bbs.robomaster.com/article/4174)</sub>

**Our hero's fork-type feeder jams or touches the projectile as it fires. What should we change?**  
Make the fork arms as long as possible, because short arms push the ball into the tube wall. Round the edges but keep the upper side of the tip flat. In CAD, place a ball where it just touches the friction wheels: the front arm must already be clear of the firing path. One team added stacked MR63ZZ bearings in the bend and replaced weak printed forks with CNC metal ones. <sub>tested; 2019 · thread [1](https://bbs.robomaster.com/article/5432)</sub>

## Feeder control

**The robot fires two projectiles, or a spray, instead of one. How do I get single shots?**  
Use a position loop: turn the wheel 360 degrees / number of pockets per shot. The M2006 has a 36:1 gearbox, so multiply by 36 for the rotor angle. Add a stop before the friction wheels so only the feeder moves projectiles. Correct accumulated angle error with referee system shot data. A feeder that turns too fast also pushes several through. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/7711), [2](https://bbs.robomaster.com/article/8056), [3](https://bbs.robomaster.com/article/4795), [4](https://bbs.robomaster.com/article/3241)</sub>

**How do I hold a projectile ready and centered just before the friction wheels?**  
Fit two spring ball plungers facing each other; they need only tapped holes, and two replies prefer them to four bearings for centering. Other options are a spring-loaded bearing on a pivot arm, a plastic spring tab, or a stiff microswitch. Too deep a stop jams the feeder, too shallow leaks projectiles, so adjust in small steps. Keep the stop slightly away from the wheels. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8056), [2](https://bbs.robomaster.com/article/7849), [3](https://bbs.robomaster.com/article/7300), [4](https://bbs.robomaster.com/article/6017)</sub>

**How do I fire fast without exceeding the barrel heat limit?**  
Fire a burst sized from the remaining heat, then hold cooling / 10 shots per second, as a 17 mm shot adds 10 heat (Tongji University). Keep a margin of a few shots: heat data arrives late, about 100 ms after the speed data on the 2018 system. A plain stop threshold is only enough below 10 shots per second. Run the task at 10 Hz or faster and reset the timer on release. <sub>tested, staff; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/630409), [2](https://bbs.robomaster.com/article/4462)</sub>

**How long should the delay from fire command to shot be, and how do I cut it?**  
Aim for about 100 ms. In 2018 the best of about 40 teams averaged 60-110 ms and many sat at 160-300 ms. Hold the next projectile just in front of the friction wheels and place the feeder close to them. To measure, log the command time and the speed monitor report time for at least 50 single shots, 0.5 s or more apart, and check the variation too. <sub>tested, staff; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5953), [2](https://bbs.robomaster.com/article/6119), [3](https://bbs.robomaster.com/article/6112), [4](https://bbs.robomaster.com/article/4503)</sub>

**Our hero's first shots are blank or late because the 42 mm feed tube is not full. What helps?**  
Put a photoelectric sensor in the curved feed tube and run the hopper feeder until it sees a projectile. Two feeding stages help: one motor keeps pushing heavy 42 mm balls to the outlet, and a second motor near the barrel releases each shot. The designer of the sensor version reported no jams when refilling while firing. <sub>tested; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/4643), [2](https://bbs.robomaster.com/article/4080)</sub>

**The M2006 loses its position at power-off. How do I find the feeder wheel's start angle again?**  
Add an external encoder that turns with the feeder wheel, or an optical or Hall sensor on a part that turns less than one revolution over the travel. Setting the angle by hand before loading is not enough, because the count is also lost when the robot dies and revives. Linear axes can home against a hard stop or switch at each power-up. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7591)</sub>

## Spread

**What causes large spread, and what should I fix first?**  
Fix projectile entry first: hold it on the wheel center line, at the same position and with no sideways motion. Off-center entry slows the wheels unequally, which turns and spins the shot. Then match both wheel speeds with closed-loop control, and check wheel gap, wheel concentricity, plate stiffness and gimbal shake. A steady drift to one side means the wheel and projectile centers do not line up. <sub>2017 to 2025 · threads [1](https://bbs.robomaster.com/article/9596), [2](https://bbs.robomaster.com/article/9595), [3](https://bbs.robomaster.com/article/8808), [4](https://bbs.robomaster.com/article/7849)</sub>

**Is a friction wheel shooter more accurate with or without a barrel?**  
Often without. Friction wheels stop pushing once the ball leaves them, so a barrel adds no speed and random wall contact adds spread. A precise, smooth, well-aligned barrel can also work. Test it: fire about 500 rounds, look for wear marks and two hit groups, then remove the barrel and compare. The speed monitor must still be mounted; check the current building rules. <sub>tested, staff; 2019 to 2023 · threads [1](https://bbs.robomaster.com/article/9584), [2](https://bbs.robomaster.com/article/6132), [3](https://bbs.robomaster.com/article/7390), [4](https://bbs.robomaster.com/article/6959)</sub>

**Shots scatter up and down at a high fire rate. Is it recoil?**  
Usually not. Check for flexing motor plates and loose or cracked printed parts, contact with the barrel or a speed monitor that is not coaxial, varying entry position, wheel speed drop at high rate, and worn projectiles. Vertical spread mostly comes from unstable muzzle speed. A line of fire that crosses the pitch axis reduces what recoil there is. <sub>2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8923), [2](https://bbs.robomaster.com/article/8670)</sub>

**The hero's gimbal shakes and the chassis moves on each 42 mm shot. How do I reduce it?**  
Put the barrel axis through the pitch axis; any offset turns each shot into a torque on the gimbal. Then check that the pitch PID is not too soft and the gimbal structure is stiff. If the wheels roll, the chassis control is not holding position. Very soft suspension adds movement. Some recoil will remain. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7455)</sub>

**How do I test spread so results can be compared from day to day?**  
Fix the test setup, change one variable at a time, and record wheel gap, hardness, material, muzzle speed and conditions. Log friction wheel speed as well as hits. Test stages separately: before, at and after the friction wheels. Hits in a horizontal band point to yaw jitter, not the shooter. Compare robots by the smallest circle that holds every hit. <sub>staff; 2015 to 2020 · threads [1](https://bbs.robomaster.com/article/6927), [2](https://bbs.robomaster.com/article/5998), [3](https://bbs.robomaster.com/article/6226), [4](https://bbs.robomaster.com/article/4920)</sub>

**Would rifling or deliberate spin make shots more accurate?**  
No, according to nearly all replies. Rifling needs the projectile squeezed into the grooves, and it makes muzzle speed less steady. Tilted friction wheels push the ball into the barrel wall. Teams that ran the two wheels at different speeds for lift saw little gain at 1 to 5 m. Aim for constant speed and as little spin as possible. <sub>2015 to 2024 · threads [1](https://bbs.robomaster.com/article/9596), [2](https://bbs.robomaster.com/article/6112), [3](https://bbs.robomaster.com/article/5380), [4](https://bbs.robomaster.com/article/1304)</sub>

## Muzzle speed

**The friction wheels barely fire the projectile. What should I check?**  
Reduce the gap between the friction wheels first; too wide a gap is the usual cause, not a weak motor. Then check that the mounting plates do not bend outward as the ball passes, that both motors really reach speed, that the coating is not too hard, and that the barrel has no steps inside. A slow-motion phone video helps. For 42 mm, 36-38 mm gaps are typical. <sub>tested; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6156), [2](https://bbs.robomaster.com/article/6781), [3](https://bbs.robomaster.com/article/6371), [4](https://bbs.robomaster.com/article/5800)</sub>

**Muzzle speed climbs during the first minutes of firing. Why, and how do I stay legal?**  
Set the speed with warm wheels and leave margin below the limit. The wheels heat up: one team with 72 mm Shore 60A polyurethane wheels in a 25 C room went from 13.5 m/s to 16.0 after 4 minutes and 16.6 after 8. It then lowered the wheel speed setting slightly to hold about 16.1 m/s. Give the operator a key that lowers wheel speed during the match. <sub>2019 to 2022 · threads [1](https://bbs.robomaster.com/article/9020), [2](https://bbs.robomaster.com/article/6371)</sub>

**Muzzle speed drops or jumps from shot to shot. How do I find the cause?**  
Plot wheel speed while firing and look for dips that match the bad shots. Use closed-loop control with speed feedback. Check projectile wear, a steady feed into the wheels, wheel gap and barrel contact. If the motors already run at full speed, reduce the gap. Advice on wheel inertia conflicts: one reply wants heavier steel cores, another lower inertia. <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/8808), [2](https://bbs.robomaster.com/article/6927), [3](https://bbs.robomaster.com/article/6156), [4](https://bbs.robomaster.com/article/5325)</sub>

**Why does the shooter get worse in cold or humid weather?**  
Test and re-zero in conditions close to the venue's. Cold hardens the wheels: at a few degrees C one team's shots barely left the barrel until it warmed the wheels with a heat gun. At 11-12 C, 42 mm balls coated the wheels with white wear after about 20 shots; clean it off. In rain, one three-wheel hero's spread at 5 m grew from about 15 x 10 to 25 x 15 mm. <sub>tested; 2020 to 2026 · threads [1](https://bbs.robomaster.com/article/1883258), [2](https://bbs.robomaster.com/article/7936), [3](https://bbs.robomaster.com/article/7837)</sub>

## Friction wheels

**Which motor should drive the friction wheels?**  
Use an M3508 with its gearbox removed and the wheel fitted directly on the rotor. It gives speed feedback for closed-loop control, which older motors such as the Snail 2305 and 2312E lack. Snail was reported discontinued in 2019, and one team measured a limit of about 24 m/s with it. Wheels made for the M3508 fit only that motor; any other needs a custom wheel. <sub>2019 to 2023 · threads [1](https://bbs.robomaster.com/article/8454), [2](https://bbs.robomaster.com/article/7939), [3](https://bbs.robomaster.com/article/6752), [4](https://bbs.robomaster.com/article/6390)</sub>

**Should M3508 friction wheels be driven by CAN or PWM through the C620?**  
Use CAN. It returns real speed, so a PID speed loop can hold the wheels during firing and keep them in sync. C620 IDs 1-4 share one command frame, so the motors get commands almost together, and wiring is simpler. PWM is easier to code, but you cannot see the speed drop when a projectile loads the wheel. <sub>2019 to 2023 · threads [1](https://bbs.robomaster.com/article/9368), [2](https://bbs.robomaster.com/article/5325)</sub>

**What wheel hardness, diameter and gap should a 42 mm shooter start with?**  
Start with Shore 60A polyurethane, 56-72 mm diameter and a gap of about 38 mm. A 2019 hero contest winner used 72 mm U-groove wheels with 108 mm between motor axes. A smaller gap gives more speed, but too much compression slows the wheels sharply. Softer wheels lower the speed; harder ones may fail to fire. Build an adjustable mount and test several gaps. <sub>2019 to 2020 · threads [1](https://bbs.robomaster.com/article/7742), [2](https://bbs.robomaster.com/article/6887), [3](https://bbs.robomaster.com/article/6781), [4](https://bbs.robomaster.com/article/6371)</sub>

**The friction wheels or their plate vibrate at speed. How do I fix it?**  
Check that each wheel is straight and concentric with the motor axis, and replace eccentric ones. Then fix the motor rigidly and stiffen the plate. Take the motor off and shake it by hand: a rattle suggests a worn bearing. Change the speed to test for resonance, which only occurs in a narrow band. Rough printed brackets were also blamed. <sub>staff; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/5509), [2](https://bbs.robomaster.com/article/5774), [3](https://bbs.robomaster.com/article/3278), [4](https://bbs.robomaster.com/article/2078)</sub>

**One friction wheel motor runs hotter or slower than the other. What should I check?**  
Look for rubbing or a stalled wheel first. Then log the torque current of both M3508 motors and compare; a stall shows as unusually high current. Check that both speeds match. Swap the motor, then the ESC, to see whether the fault moves with the part. <sub>staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8284), [2](https://bbs.robomaster.com/article/5998)</sub>

**How should I stop the friction wheels without a back-EMF voltage spike?**  
Do not brake them with a closed speed loop set to 0. Switch the motor output off and let the wheels coast down, or ramp the speed down slowly over a long enough time. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714428)</sub>

## Shooter layout

**Is a two-stage, four-wheel hero shooter worth it, and how should the stages be set?**  
Yes, if you have the space. One reply gives a speed range of about 0.8 for one stage and 0.2-0.4 for two (probably m/s). The first stage does most of the acceleration; run it slower than the second, so balls enter the second at a steady speed. Tianjin University advises against overspeeding the first stage. Keep both pairs in one plane; pairs at 90 degrees need much tighter positioning. <sub>2023 to 2026 · threads [1](https://bbs.robomaster.com/article/1501043), [2](https://bbs.robomaster.com/article/9596), [3](https://bbs.robomaster.com/article/9383)</sub>

**Should friction wheels be mounted horizontally or vertically?**  
Start with horizontal mounting; it is the more common choice, though nobody posted test data. Turning the wheels does not cure spread and may only turn up-down error into left-right error. Vertical mounting makes sense when two barrels must sit close together, because motors lying flat can force a gap wider than a small armor plate. <sub>2019 to 2023 · threads [1](https://bbs.robomaster.com/article/9595), [2](https://bbs.robomaster.com/article/8649), [3](https://bbs.robomaster.com/article/7449), [4](https://bbs.robomaster.com/article/7062)</sub>

**What should we know before building a double-barrel shooter?**  
Swapping barrels in turn is lighter and needs fewer motors than two fixed barrels. Let magnets set each end position and use a limit switch only to check arrival; a slightly tilted barrel ruins spread. With three wheels and a shared middle one, allow about 300 ms to reverse from -3800 to +3800 rpm. Fixed parallel barrels are hard to zero and to balance. <sub>tested; 2020 to 2024 · threads [1](https://bbs.robomaster.com/article/9322), [2](https://bbs.robomaster.com/article/9194), [3](https://bbs.robomaster.com/article/8438), [4](https://bbs.robomaster.com/article/7342)</sub>

**Are springs, pneumatics or a piston gearbox better than friction wheels?**  
Build friction wheels first. Springs are hard to fire quickly and to adjust, and an airsoft-style piston shakes the robot and disturbs auto-aim. Pneumatics are a real alternative but rare: one 17 mm design reached about 30 m/s at 0.4 MPa, so check your speed limit. Reports on its spread disagree. If friction wheels perform badly, change wheel material, gap or motor. <sub>2016 to 2025 · threads [1](https://bbs.robomaster.com/article/714274), [2](https://bbs.robomaster.com/article/7321), [3](https://bbs.robomaster.com/article/6752), [4](https://bbs.robomaster.com/article/6387)</sub>
