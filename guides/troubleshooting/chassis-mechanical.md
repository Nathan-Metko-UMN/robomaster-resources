# Chassis mechanics: common problems

Covers wheels, suspension, swerve modules, wheel-legged joints and chassis frames. First check for play: couplings, set screws, hinges and wheel bearings cause many shaking and splayed-wheel faults.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Wheel mounting](#wheel-mounting) · [Driving faults and wheel control](#driving-faults-and-wheel-control) · [Suspension](#suspension) · [Ramp jumps, slopes and tipping](#ramp-jumps-slopes-and-tipping) · [Mecanum and omni wheels](#mecanum-and-omni-wheels) · [Swerve modules](#swerve-modules) · [Wheel-legged and balancing robots](#wheel-legged-and-balancing-robots) · [Frame, wiring and simulation](#frame-wiring-and-simulation)

## Wheel mounting

**Can I mount a wheel directly on the M3508 shaft?**  
Carry the hub on external bearings. Bending and axial loads damage the motor. One team used two thin-wall bearings on the motor side plus a pillow block outside, over four robot generations. Do not omit the motor-side bearings. One reply gives 210 N as the shaft's maximum dynamic radial load, which landing on one wheel could endanger. <sub>tested; 2016 to 2022 · threads [1](https://bbs.robomaster.com/article/7309), [2](https://bbs.robomaster.com/article/8938), [3](https://bbs.robomaster.com/article/4752), [4](https://bbs.robomaster.com/article/2502)</sub>

**The wheel works loose or has play on the motor shaft. Which connection holds?**  
Use a keyless expansion or clamping sleeve. A 10x20x13 sleeve is quoted at 19 N.m, against 5 N.m maximum for the M3508; it self-centers and slips if overloaded. A key on the D-shaft and a part press-fitted to the D flat both developed play. For set screws, use medium-strength threadlocker, not 502 instant glue. Avoid 3D-printed wheel mounts. <sub>tested; 2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7309), [2](https://bbs.robomaster.com/article/5182), [3](https://bbs.robomaster.com/article/5590), [4](https://bbs.robomaster.com/article/4645)</sub>

**The wheels tilt or splay outward under load. How do I fix it?**  
Remove hinge play and use as few hinges as possible. Make the joints stiff at their contact faces and the wheel axis level with the ground. Two small dampers per wheel with stiffer springs reduced the tilt enough for one team. Dampers on both sides of each wheel also worked, but made the robot wide and heavy. Check the layout under load, as soft couplings and four-bar arms can also splay the wheels. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/5078), [2](https://bbs.robomaster.com/article/8365), [3](https://bbs.robomaster.com/article/5544)</sub>

**How do I protect wheel motors that stick out of the chassis?**  
Fit a guard that leaves the armor plate uncovered. A low engineer robot can ram that spot and destroy two motors in one hit, and the motors can strike the edge when the robot drops off a step. One user recommends a bent sheet-metal guard. A two-piece 3D-printed cover was also designed, but not tested with hard hits. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6211), [2](https://bbs.robomaster.com/article/3945)</sub>

## Driving faults and wheel control

**Why does the chassis shake or tremble while driving?**  
Check for a loose coupling first. Then check wheel fit, shock absorbers, intermittent electrical connections and PID tuning. If it shakes only at certain speeds, the wheels are probably exciting the suspension's resonance: correct toe-in or toe-out and worn rollers, then change spring stiffness or damping, or avoid those speeds, including when spinning. <sub>2015 to 2020 · threads [1](https://bbs.robomaster.com/article/979), [2](https://bbs.robomaster.com/article/5821), [3](https://bbs.robomaster.com/article/7585)</sub>

**Why does the chassis veer to one side when it starts moving?**  
Compare the speed response of all four wheel motors and tune each PID separately. Then check for unequal rolling resistance and adjust the suspension spring preload. It may show more with keyboard control, because the speed command jumps faster than with sticks. No one confirmed which fix worked. <sub>2024 · thread [1](https://bbs.robomaster.com/article/9437)</sub>

**The robot is slow, or it exceeds the chassis power limit. What should I change?**  
Fix power control in the chassis code first; replies say wheel weight has little to do with exceeding the limit. For more speed, cut weight, lower the center of gravity, use a stronger supercapacitor setup and check the wheel kinematics. Above a certain power the wheels slip, so include wheel-to-ground friction in the drive calculation. <sub>2018 to 2024 · threads [1](https://bbs.robomaster.com/article/6539), [2](https://bbs.robomaster.com/article/9641), [3](https://bbs.robomaster.com/article/4810)</sub>

**Which way should mecanum wheels be mounted, and how do I find the motor signs?**  
Judge the layout from below: teams use type A by the rollers touching the ground (it looks like type B from above), as it gives more turning torque. Set the wheels in a true rectangle. To find motor signs, push the unpowered chassis forward, sideways and in rotation, and note which way each wheel turns. Command the same directions, then add the three parts. Signs depend on your motor numbering. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6335), [2](https://bbs.robomaster.com/article/4411), [3](https://bbs.robomaster.com/article/5544)</sub>

**How do I make the chassis translate while it spins, and is there example code?**  
Compute the wheel speeds for the translation and for the rotation, then add them for each wheel. Hangzhou Dianzi University PHOENIX shares plain C code for mecanum, swerve and omni in forum thread 8651. Set WHEEL_PERIMETER to the real wheel circumference and CHASSIS_DECELE_RATIO to the real reduction ratio. <sub>staff; 2019 to 2023 · threads [1](https://bbs.robomaster.com/article/6526), [2](https://bbs.robomaster.com/article/8651), [3](https://bbs.robomaster.com/article/5792)</sub>

## Suspension

**Does the robot need suspension at all?**  
Usually yes. It keeps all four wheels on the ground despite machining error and frame bending, and steadies the gimbal. A rigid chassis is lighter but needs all wheels in one plane. A 2026 team ran a low infantry both ways: without suspension it was about 500 g lighter and usable, but shook more and struggled going down the double step. <sub>2018 to 2026 · threads [1](https://bbs.robomaster.com/article/5596), [2](https://bbs.robomaster.com/article/4599), [3](https://bbs.robomaster.com/article/3792), [4](https://bbs.robomaster.com/article/7251)</sub>

**Which suspension type should a first-time team build?**  
Build independent suspension; with omni wheels, four-bar wheel modules are simpler than adaptive suspension. Opinions differ on arms: transverse arms have more joints and are called fragile, while trailing arms load the hinge heavily and can disturb the gimbal on hard starts and stops. Start from a complete open-source robot and work out why each part was made that way. <sub>2018 to 2023 · threads [1](https://bbs.robomaster.com/article/6854), [2](https://bbs.robomaster.com/article/9307), [3](https://bbs.robomaster.com/article/5585), [4](https://bbs.robomaster.com/article/5078)</sub>

**How do I choose springs and shock absorbers?**  
Choose the shock by length and travel, then change spring and oil. Start at 1-2 cm static compression under full weight; one asker still needed stiffer springs. Buy several wire diameters, since listed data is often missing. Oil numbers 350 to 600 are usual. Then drop the robot from 30 cm: look for moderate bounce, fast settling and low impact. Many cheap shocks are plastic and too soft. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/7085), [2](https://bbs.robomaster.com/article/6342), [3](https://bbs.robomaster.com/article/5417), [4](https://bbs.robomaster.com/article/8320)</sub>

**Springs are too stiff on slopes but too soft for ramp jump landings. What can I do?**  
Make the suspension progressive. Add a shorter second spring in parallel that engages only after some travel, so the rates add on landing. Or change the spring mounting angle so stiffness at the wheel rises with travel. A rubber block only cushions the end of travel. No one reported a tested final fix. <sub>2020 · threads [1](https://bbs.robomaster.com/article/7085), [2](https://bbs.robomaster.com/article/7532)</sub>

**The chassis nose-dives under braking. How do I reduce it?**  
Lower the center of gravity and raise the pitch moment center: in side view, trailing arms should form an upright trapezoid, not an inverted one. Stiffer springs help but will not solve it alone. One analysis says transverse arms dive more on mecanum wheels because the track width changes along the rollers' free direction; other members dispute this. <sub>2021 to 2022 · threads [1](https://bbs.robomaster.com/article/7946), [2](https://bbs.robomaster.com/article/7875)</sub>

**One wheel lifts on uneven ground. Does adaptive suspension fix it?**  
Yes. Linking wheels adds the degree of freedom that four independent springs lack. The simplest posted design joins the two wheels on one side through a single slider. On flat ground it behaves like independent suspension. Keep shock absorption. With a shared gas spring, uneven landings can load the damper in tension. Directly linked air cylinders risk burst fittings on a 200 mm drop. <sub>2020 to 2022 · threads [1](https://bbs.robomaster.com/article/7722), [2](https://bbs.robomaster.com/article/8325), [3](https://bbs.robomaster.com/article/7085), [4](https://bbs.robomaster.com/article/7485)</sub>

**Which tension springs suit an 18-20 kg omni infantry with adaptive suspension?**  
HUST (2024) used 2.5 mm wire and 40-60 mm free length, with outer diameter as the fine adjustment. Too soft: the chassis rocks sideways on hard stops. Too stiff: it adapts poorly or the linkage locks. Use M6x100 screws to hold the springs, as M4x100 bent. Add a hard stop to limit travel, or soft springs may let the chassis scrape. The robot was not used in a match. <sub>2021 to 2024 · threads [1](https://bbs.robomaster.com/article/43564), [2](https://bbs.robomaster.com/article/7946)</sub>

## Ramp jumps, slopes and tipping

**The robot lands nose-down after the ramp jump. What helps?**  
Change the angle between the center of mass and the rear axle. In one simulation, raising the center of mass 30 mm cut the tilt by about 7 degrees, while moving it back 34 mm cut only about 2. Another team shortened the wheelbase from 348 to 295 mm and landed 5 to 10 degrees flatter. Spinning the wheels in the air helps only slightly. But a higher center of mass tips more easily under braking. <sub>tested; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/714486), [2](https://bbs.robomaster.com/article/6765), [3](https://bbs.robomaster.com/article/5460)</sub>

**The infantry loses speed on the ramp and cannot clear the jump. What should I check?**  
Check whether the bumper hits the ramp as the climb starts; that slows the robot at any power limit. A lower reduction ratio gives more ramp speed but less acceleration. Old speed figures vary: about 2.5 m/s from a 2019 simulation, and over 3.6 m/s for a good landing attitude in 2020. Build a ramp and test. <sub>staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/449984), [2](https://bbs.robomaster.com/article/6765), [3](https://bbs.robomaster.com/article/6897), [4](https://bbs.robomaster.com/article/5509)</sub>

**The robot tips over when braking, accelerating or driving off a step. How do I stop it?**  
Lower the center of mass and limit maximum motor torque in software while braking. One builder reports that this limit prevents tipping on flat ground; on slopes a tall robot may slide instead. Do not go down steps sideways. The builder of the official 2019 infantry said tipping off a step does not depend on the suspension. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5460), [2](https://bbs.robomaster.com/article/5509), [3](https://bbs.robomaster.com/article/6456)</sub>

**How can a heavy hero climb the 43 degree slope with low chassis power?**  
Make the wheelbase about as long as the slope, roughly 700 mm. One 2025 team reports that its hero of about 28 kg then climbed at 70-80 W. In matches it got up only with a full supercapacitor and succeeded in just one round, so test with a low charge. <sub>2025 · thread [1](https://bbs.robomaster.com/article/716391)</sub>

## Mecanum and omni wheels

**Mecanum rollers wear or peel quickly. What can I do?**  
Use wheels with snap-in roller modules, such as HEXROLL, so single rollers can be swapped. If you cut your own side plates, 3 mm 5052 aluminum or carbon fiber works; cut a test piece first, as laser accuracy varies. Avoid driving on concrete and asphalt, and carry the robot outdoors. For long storage, hang the robot so the wheels carry no load. <sub>tested; 2019 to 2023 · threads [1](https://bbs.robomaster.com/article/8362), [2](https://bbs.robomaster.com/article/6283), [3](https://bbs.robomaster.com/article/6258), [4](https://bbs.robomaster.com/article/7990)</sub>

**After fitting new rollers they turn stiffly and the robot cannot strafe. What is wrong?**  
Check for missing washers at both ends of each roller. Without them the side plates clamp the roller. Refit them and make sure every roller spins freely before mounting the wheel. One-piece spare rollers differ from the original two-layer ones, so compare the fit. <sub>2019 · threads [1](https://bbs.robomaster.com/article/6258), [2](https://bbs.robomaster.com/article/6283)</sub>

**How can we make cheap, durable omni wheel rollers?**  
Cut hollow polyurethane rod (6 mm ID, 18 mm OD) to 18 mm lengths, press a 3x6x4 mm copper bushing into each end and use a 3x25 mm dowel pin as axle. Cost was about 2 yuan per roller, 56 yuan per wheel. Steel bushings worked loose. Polyurethane keeps its grip when dusty, unlike rubber, but these rollers vibrate more until the edges wear in. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/1935523)</sub>

**Is there a compact mecanum wheel with the M3508 built into the hub?**  
HEXROLL 2.0 was shared as a STEP assembly: https://pan.baidu.com/s/1gsuAb3CQdie8MzGL2-1_Qw?pwd=u6nz (code u6nz). The author gives about 1070 g after optimization, or 950 g with carbon fiber plates. Ramp jump durability is not documented, so test it. The official Hexroll store has supplied machined parts for a built-in wheel set. <sub>tested; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8662), [2](https://bbs.robomaster.com/article/9128)</sub>

## Swerve modules

**What can steer a swerve module instead of a heavy GM6020?**  
An M3508 rotor driving a large ring gear. HKUST's 2025 open-source module uses a wire-cut 0.6 module 136-tooth gear, a 6814 bearing, a slip ring and vertical suspension on four 60 mm MGN7H rails. Watch bearing play, which can wear the gears. CNC parts cost HKUST about 200 RMB per module; another team was quoted nearly 400. <sub>tested; 2022 to 2025 · threads [1](https://bbs.robomaster.com/article/760969), [2](https://bbs.robomaster.com/article/9034)</sub>

**How does a swerve module find its zero angle when steering is geared or belt-driven?**  
Add a sensor on the steering axis; unless the ratio is 1:1, the motor encoder cannot give the absolute angle. HKUST uses a photogate because microswitches break easily. Capital Normal University had many photoelectric sensor problems and found an MA600 magnetic encoder more reliable, but kept the photoelectric sensor too. Enclose the encoder; an exposed one was a weak point in another design. <sub>tested; 2022 to 2025 · threads [1](https://bbs.robomaster.com/article/9532), [2](https://bbs.robomaster.com/article/760969), [3](https://bbs.robomaster.com/article/9034)</sub>

**The swerve suspension wobbles or its screws loosen. What should I watch for?**  
Use threadlocker on Watt linkage screws; spring washers alone did not hold them. Linear bearings on smooth shafts outside the steering unit made one team's modules wobble and toe in and out at speed, though another found this layout smooth. Lower the module support bearing, because a cantilevered shaft fails easily and shortens bearing life. <sub>2022 to 2024 · threads [1](https://bbs.robomaster.com/article/9380), [2](https://bbs.robomaster.com/article/8854)</sub>

**Why can't a dead swerve robot be towed?**  
Offset the wheel contact point from the steering axis. Towing then turns each wheel to follow, like a shopping cart caster. With no offset, the wheels stay at whatever angles they had when power was lost, and the robot cannot be dragged. A centered design needs a way to align all four wheels at power-off. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8601)</sub>

**Where do we get swerve wheels, and how hard should the coating be?**  
Order them custom: one shop should machine a one-piece hub and apply the polyurethane or rubber coating, including flange holes. Ask for a hardness of about 50; 50-60 is normal, and below 40 you can press it in by hand. On 2019 rail sentry wheels, 70A was too hard and 45A wore noticeably faster. Ask the shop about coating thickness. <sub>tested; 2019 to 2023 · threads [1](https://bbs.robomaster.com/article/9534), [2](https://bbs.robomaster.com/article/8588), [3](https://bbs.robomaster.com/article/8574), [4](https://bbs.robomaster.com/article/6178)</sub>

## Wheel-legged and balancing robots

**The leg joint loosens, binds when tight or has play when loose. How do I fix it?**  
Add disc springs (Belleville washers) to the shaft stack, so the nut can be fully tightened while bearing preload stays constant. Keep the same stacking order at every reassembly. Make sure each washer touches only one bearing ring; a PTFE washer touching both caused binding. A bicycle headset as the pivot is stiffer and carries axial and radial loads. <sub>2025 · threads [1](https://bbs.robomaster.com/article/760936), [2](https://bbs.robomaster.com/article/54960)</sub>

**What can replace expensive crossed roller bearings in the hip joint?**  
Bicycle headset parts. ACE used 55-to-52 mm bearing cups (2), 39.8 mm lower crown races (2), 52 mm x 7 mm 45° headset bearings (2), a 44 mm internal headset (1) and a 30 mm straight-tube fork crown race. The full set cost about 84 RMB in 2025, less than one cheap crossed roller bearing. <sub>2025 · threads [1](https://bbs.robomaster.com/article/728195), [2](https://bbs.robomaster.com/article/54960)</sub>

**Which motors do teams use, and what weight should we plan for?**  
Legs: Unitree A1 or Haitai HT04. Wheels: LK 9025, or an M3508 with a custom gearbox. ShanghaiTech found the stock M3508 output a little slow and used 1:14. Unitree GO1 hub motors needed 200 mm wheels to reach the target speed. Complete robots weighed about 18.4 kg (2024) and 19-20 kg (SJTU 2023). Allow enough time for leg tuning. <sub>2023 to 2024 · threads [1](https://bbs.robomaster.com/article/9180), [2](https://bbs.robomaster.com/article/9246), [3](https://bbs.robomaster.com/article/9618), [4](https://bbs.robomaster.com/article/9657)</sub>

**How do we build a cheap 15.76:1 hub gearbox for the M3508?**  
Qingdao University published a light version (under 100 yuan) and a heavy one (about 200 yuan) with angular contact bearings. Use a wire-cut, hardened 45 steel ring gear. Put light threadlocker on all screws except the motor mounting screws. Backlash is fairly large, more so with newer M3508s. Test one set before ordering a batch. Another team's 560 g design, 105 mm in diameter, also fits the DM3519. <sub>tested; 2026 · threads [1](https://bbs.robomaster.com/article/713291), [2](https://bbs.robomaster.com/article/1882601)</sub>

**How can a wheel-legged infantry climb a step without jumping?**  
Extend the legs before contact and drive into the step. The hit tilts the body over the upper level; the code detects the tilt and retracts the legs quickly, pulling the wheels up. Wuhan Institute of Technology reported a very high success rate in 2024 matches. Timing is less critical than for a jump, and it works even sideways. <sub>2024 · thread [1](https://bbs.robomaster.com/article/9657)</sub>

**What wheel suits a balancing infantry, and can we make one cheaply?**  
Use a narrow wheel, which lowers the moment of inertia. For bumpy ground, fit an 8 x 1 1/4 inch (200x45) children's bicycle tire and tube over a printed support, wrapped in electrical tape for grip, between two fiberglass plates with 6 screws. It weighs about 300 g and an MF9025 fits inside. <sub>2022 to 2023 · threads [1](https://bbs.robomaster.com/article/9346), [2](https://bbs.robomaster.com/article/9165)</sub>

## Frame, wiring and simulation

**What frame and bumper materials survive collisions?**  
Start with plate stock; welding is lighter only with good design and skill. A HUST 2024 build clamped eight 15x30x2 mm aluminum tubes between 4 mm fiberglass plates, with a 10 mm POM bumper that slides and resists impact. Its 8 mm carbon plates were stronger than needed. It was not used in a match. A closed bumper frame takes impacts better than an open one. <sub>2020 to 2024 · threads [1](https://bbs.robomaster.com/article/43564), [2](https://bbs.robomaster.com/article/7522), [3](https://bbs.robomaster.com/article/8383), [4](https://bbs.robomaster.com/article/8382)</sub>

**How do I avoid broken cables and make the chassis easy to repair?**  
Plan cable routes before fixing the layout, and keep wires away from links and wheels. Avoid screws a hand cannot reach and layouts where one module swap means major disassembly. GMaster's 2024 omni infantry carries power and signals in custom circuit boards inside the chassis plates, so a damaged section is repaired by swapping its board. <sub>2020 to 2024 · threads [1](https://bbs.robomaster.com/article/54239), [2](https://bbs.robomaster.com/article/6569)</sub>

**In Adams the suspension shakes, floats or the wheels drift off. What is wrong?**  
Check mass units and center of mass first; wrong values caused one confirmed case. In another, an oversimplified linkage had to be redrawn. Also check that shock mounting points are modeled, not just clicked, that the spring acts on the correct bodies, and that materials and densities are set. Run a simple case before the full robot. <sub>tested; 2020 · threads [1](https://bbs.robomaster.com/article/7251), [2](https://bbs.robomaster.com/article/7197)</sub>

**Which free tools help us test linkages and suspension before building?**  
LinkGo, a single HTML file from the Nottingham team, simulates 2D linkages with motion paths, interference and drive torque. For suspension, try github.com/QiayuanLiao/rm_suspension (ROS), which covers drops, steps, braking and ramp jumps. Both are early versions, so check important results another way. <sub>2020 to 2026 · threads [1](https://bbs.robomaster.com/article/1970481), [2](https://bbs.robomaster.com/article/7175)</sub>

**How do I size and tension a timing belt?**  
Choose belt type from load and speed with the selection curves in a mechanical design handbook; use a wider belt for high torque. Add an adjustable idler unless you can hold the center distance accurately. For an open-ended belt, loosen the clamp plate, pull the belt tight and clamp it again. Do not use a 3D-printed pulley for yaw loads; one team found it too weak. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7634), [2](https://bbs.robomaster.com/article/6738), [3](https://bbs.robomaster.com/article/5848), [4](https://bbs.robomaster.com/article/8391)</sub>
