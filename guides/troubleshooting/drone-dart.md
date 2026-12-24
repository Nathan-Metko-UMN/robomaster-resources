# Drone and dart: common problems

Covers competition drones (spin, power, flight controllers, guards) and darts (accuracy, launchers, bodies, guidance). For drones, check thrust reserve and level propeller planes first; for darts, check balance and batch consistency.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Drone spins, drifts or flips](#drone-spins-drifts-or-flips) · [Drone power and batteries](#drone-power-and-batteries) · [Flight controllers and remotes](#flight-controllers-and-remotes) · [Drone guards, frame and gimbal](#drone-guards-frame-and-gimbal) · [Dart accuracy](#dart-accuracy) · [Dart launcher](#dart-launcher) · [Dart body, battery and practice gear](#dart-body-battery-and-practice-gear) · [Dart guidance and electronics](#dart-guidance-and-electronics)

## Drone spins, drifts or flips

**The drone starts spinning in yaw by itself 1-3 minutes after takeoff, or once the propeller guard is fitted.**  
Restore thrust reserve: cut weight or fit stronger motors, and aim to lift off at about 60% throttle. Near full throttle the controller cannot correct yaw. Full guards cost some teams over 30% of thrust, so test with them fitted. Voltage also falls in flight: read the A3 flight log and raise the low-voltage alarm in DJI Assistant 2 so it warns before spin starts. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8549), [2](https://bbs.robomaster.com/article/4578)</sub>

**Thrust looks sufficient, but the drone still spins or gets less stable under load.**  
Level every propeller plane and check the angles under real load. One team flew about 7 minutes when level, but only 2-3 minutes with planes off by 1-2 degrees. Another found its center plates bent under load, and stiffening the frame stopped the spin. With two thin plates, clamp plastic columns slightly longer than the gap between them to preload the frame. <sub>tested; 2018 to 2024 · threads [1](https://bbs.robomaster.com/article/8549), [2](https://bbs.robomaster.com/article/4523), [3](https://bbs.robomaster.com/article/55593)</sub>

**The drone flips at takeoff or spins fast around its vertical axis.**  
Remove the propellers and check wiring: arms M1-M4 and each ESC's PWM wire must match the flight controller outputs, and the controller must be mounted the right way round. Arm, move the stick and listen: roll left should speed up the right side. Then check motor direction and that CW and CCW propellers are on the correct arms. To reverse a motor, swap any two of its three ESC wires. <sub>tested; 2015 to 2018 · threads [1](https://bbs.robomaster.com/article/4578), [2](https://bbs.robomaster.com/article/5164), [3](https://bbs.robomaster.com/article/135)</sub>

**The drone does not hover steadily. What should we check, and in what order?**  
1. Center of gravity at frame center, controller at the center of gravity, motors level. 2. Settings: enter the controller's supply voltage, not the motors'; remote EXP about 0.25; stick directions correct. 3. Gain: slow, drifting corrections mean too low, strong shaking means too high. 4. Only then check Guidance. Tell the pilot about every change in weight or parameters. <sub>staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/6061), [2](https://bbs.robomaster.com/article/20687)</sub>

## Drone power and batteries

**A drone with X6Plus motors will not power up: the soft-start output sticks near 10 V.**  
Add an active precharge: a buck-type circuit in parallel with the main switch raises the output at constant current or a fixed slope, then the main switch closes and latches. X6Plus motors draw short current spikes before they are fully started, which trips the SOA protection of slow MOSFET soft-start circuits (TPS2491, LM5069). The same modules started four X8 motors without trouble. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/1889455)</sub>

**The drone flashes red or lands by itself although the batteries were full.**  
Suspect low-voltage protection. Check the controller's low-voltage settings, takeoff weight, series/parallel layout, and solder joints and plugs in the power distribution. Unbalanced packs are a likely cause: use batteries of similar age and cycle count in marked sets and never mix sets. Normal voltage after landing does not rule this out. Do not fly until the cause is found. <sub>2021 to 2022 · threads [1](https://bbs.robomaster.com/article/7890), [2](https://bbs.robomaster.com/article/8984)</sub>

**How do we run several TB47/TB48 batteries together safely?**  
Use packs of equal health and similar charge: hold the button for about 10 seconds to see the life level. After power-on, check that no pack is charging another. Watch for overcurrent: one quad burned a pack in a set of four but flew a full match in testing with six. One team wired six TB47S as two series groups of three in parallel. Do not fly a heavy drone on one pack: it can cut out in the air. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8549), [2](https://bbs.robomaster.com/article/3621), [3](https://bbs.robomaster.com/article/3734), [4](https://bbs.robomaster.com/article/3827)</sub>

**How do we size the motors and batteries of a drone?**  
Divide takeoff weight by the number of rotors and read the current at that thrust in the motor maker's table. Example: 20 kg on four rotors is 5 kg each, about 13 A per motor, 52 A in total. Add gimbal and other loads, then check the batteries: a TB48S is safe to about 20 A. A thrust-to-weight ratio near 4 is already high; beyond that a closed-source controller may lose control. <sub>2025 · thread [1](https://bbs.robomaster.com/article/803653)</sub>

**Which drone propulsion systems do teams use, and what are the trade-offs?**  
For the 2025 limit of 13.84 kg, many teams moved to the Hobbywing 8110 with H60A ESCs, at least 5,000 to 6,000 yuan per drone with spares. The Hobbywing X6/X6 Plus is cheap but inefficient and heavy, over 800 g with propeller. T-Motor U8 Lite class sets cost over 15,000 yuan. Prices are from 2025. Check the current weight and size rules before buying. <sub>2025 · thread [1](https://bbs.robomaster.com/article/810698)</sub>

**An N3 or M100 flight controller reports an ESC error and the drone will not arm.**  
Make sure the ESCs have power when the controller boots; on an M100, a second switch left off made the self-check fail. On an N3, check the ESC type: with iESC wiring (such as E2000), connect both iESC and PWM wires and choose the DJI intelligent ESC option, otherwise choose normal ESC. Restart. If the error stays, swap in a good power unit to see whether the ESC or the controller is bad. <sub>2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7783), [2](https://bbs.robomaster.com/article/4421)</sub>

**The drone gimbal loses power or misbehaves when the shooter is cut off or the friction wheels run.**  
Do not feed the gimbal and its controller from the switched shooter output of the power management module, because the referee system must be able to cut the shooter. Split the wiring or the control boards. Do not share one regulator between a gimbal board and friction wheels, which cause heavy interference. These answers are from 2018-2019, so check the current wiring rules. <sub>tested, staff; 2018 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/5453), [2](https://bbs.robomaster.com/article/4651), [3](https://bbs.robomaster.com/article/5174)</sub>

## Flight controllers and remotes

**An N3 flight controller does not detect DJI Guidance.**  
Update Guidance to its latest firmware (1.4 in a 2021 thread), downgrade the N3 to 2017 firmware, connect over CAN1 (CAN_H and CAN_L) and run the Guidance calibration. A vision icon at the height display shows it works. Some teams still failed, and newer N3 batches refuse the old firmware. Guidance is discontinued, so avoid it in a new design. <sub>tested, staff; 2018 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/5236), [2](https://bbs.robomaster.com/article/5309), [3](https://bbs.robomaster.com/article/4268), [4](https://bbs.robomaster.com/article/6246)</sub>

**A drone with N3 and Guidance drifts in positioning mode but flies well in attitude mode.**  
No confirmed fix. Tune the N3 gains step by step, check the sensor mounting position and try flying lower. Recalibrating the vision modules did not help one team. On an M100, the drone drifted along with robots passing under the sensor. Keep attitude mode ready on a switch and train the pilot in it: one team had two crashes from this fault. Guidance is a discontinued product. <sub>tested; 2019 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/5930), [2](https://bbs.robomaster.com/article/5598), [3](https://bbs.robomaster.com/article/5236)</sub>

**How can an N3 drone hold position indoors without Guidance?**  
RoboMaster staff published a 2019 project: DJI Onboard SDK on an STM32F407 with an optical flow sensor. Several users could not get it running; test early. Put your app ID and key in Activate.cpp, enable API control in DJI Assistant 2 and match the rates (50 Hz). N3 link: USART2 in the staff version, USART3 in DJI's example. No flow data: the code expects 0x22 as second frame byte, newer sensors sent 0xFF. <sub>staff; 2019 to 2020; older gear · threads [1](https://bbs.robomaster.com/article/6355), [2](https://bbs.robomaster.com/article/6336)</sub>

**The drone ignores commands for 1-2 s and hovers when flown through the DJI Onboard SDK with optical flow.**  
No full fix was found (2020). The mode drops from CTRL_MODE_HORIZ_ANG_VERT_VEL_YAW_RATE to CTRL_MODE_ATTI_STOP, mostly when braking or when the stick returns to center. Raising the command rate from 250 Hz to 1 kHz made it rarer. GPS is probably not the cause, since blocking it did not help. Log the flight mode and test only with a safe way to take over. <sub>2020; older gear · thread [1](https://bbs.robomaster.com/article/7082)</sub>

**The flight controller does not recognize a DT7 remote with a DR16 receiver.**  
Kit receivers normally carry ground vehicle firmware, while the N3 needs the aircraft type. Teams got around this with an STM32 board that decodes DBUS and outputs S.BUS (STM32F103C8T6, input PA3, output PA9, inverters on both) or 6 PWM channels for a Pixhawk. The A3 in an M600 is reported to accept only its LB2 receiver, not SBUS receivers. DT7/DR16 is old gear. <sub>tested; 2017 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/5233), [2](https://bbs.robomaster.com/article/6094), [3](https://bbs.robomaster.com/article/4651), [4](https://bbs.robomaster.com/article/3774)</sub>

**Which remote may the drone pilot use?**  
Check the current manual, because the answer changed by season. 2019: staff allowed any DJI remote, including Lightbridge 2. 2021: replies said only the DT7 or control through the video link. 2022: replies named several models, including some from FlySky and WFLY. That a flight controller supports a remote does not make it legal in a match. <sub>staff; 2019 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/5667), [2](https://bbs.robomaster.com/article/7958), [3](https://bbs.robomaster.com/article/9027)</sub>

**Can one WFLY receiver feed the flight controller and also drive an electronic switch?**  
Yes. With SBUS output active, the WFLY receiver still outputs normal PWM on its other channels. Wire the electronic switch straight to the receiver; no channel has to be set up in the flight controller. The same method works for servos when the flight controller runs out of channels. <sub>2017 to 2025 · threads [1](https://bbs.robomaster.com/article/43411), [2](https://bbs.robomaster.com/article/3270)</sub>

**Can we use a second-hand N3 or A3 from an MG-1S agricultural drone?**  
Yes, the hardware performs like the retail version, but the farming firmware has different functions. Teams have switched such units to retail firmware. The newer method (November 2025) needs no virtual machine but needs a second controller already on the target firmware. Keep controller power and USB stable throughout. DJI does not support this, and it can fail or void the warranty. <sub>2025 · thread [1](https://bbs.robomaster.com/article/114683)</sub>

## Drone guards, frame and gimbal

**How do we build a full propeller guard that stops projectiles?**  
Use a rigid frame with tight net. RoboMaster's 2020 M600 Pro example has an octagonal frame of slotted plates on 3D-printed bases fixed to the motor mounts, with 18-strand nylon net of 2-3 cm mesh on top and bottom. Pulling the net 10 cm out of plane should take over 40 N. Keep the frame far from the blade tips and secure loose line ends, which can wrap around a motor. <sub>staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7107), [2](https://bbs.robomaster.com/article/7991), [3](https://bbs.robomaster.com/article/6582), [4](https://bbs.robomaster.com/article/6643)</sub>

**What does inspection check on propeller guards, and must they cover top and bottom?**  
Plan for top and bottom cover. The 2019-2020 rules asked for no exposed propeller, no obvious damage after hitting a rigid flat surface at 1.2 +/- 0.1 m/s, and no propeller contact when flown into a vertical cylinder. One team was told by the organizers that full means top and bottom; others read it as sides only. Check the current manual for changed values. <sub>staff; 2016 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/6015), [2](https://bbs.robomaster.com/article/6582), [3](https://bbs.robomaster.com/article/5055), [4](https://bbs.robomaster.com/article/2612)</sub>

**How can we make the drone gimbal lighter?**  
Use a gooseneck feed instead of a side feed, which needs far more material. HKUST's 2024 design uses GM6020 motors for yaw and pitch as part of the structure, with one at the rear to balance pitch. Yaw has hard stops, so no slip ring is needed. The PTFE barrel saves bearings but deforms easily and jams unless supported, for example with longer screws. Total was about 2 kg. <sub>2024 · thread [1](https://bbs.robomaster.com/article/55593)</sub>

**Projectiles jam or feed slowly from the drone's top-mounted magazine.**  
Cut feed-path resistance: fewer bends and a larger bend radius. Replies point to the Shanghai Jiao Tong University hero, which feeds through the pitch axis, as a layout to study. A side-mounted feeder wheel removes bends, but its offset mass makes balancing harder, and an offset magazine shifts the center of mass as projectiles are used. For a light hopper, use a support frame with mesh-like side walls. <sub>2019 to 2020 · threads [1](https://bbs.robomaster.com/article/6570), [2](https://bbs.robomaster.com/article/6779)</sub>

**How can we remove the motor mount from a Hobbywing X6 Plus to save weight?**  
File away the finned rear shell of the ESC by hand, including the four metal screw posts. Power tools can break the circuit through vibration. Rinse off the chips. Do not soak the ESC, which had a low success rate: apply potting remover along the edge and work the gap free with tweezers until the ESC comes out whole. The gap to the shell is under 1 mm, so go slowly. <sub>2025 · thread [1](https://bbs.robomaster.com/article/119919)</sub>

## Dart accuracy

**Should we build guided darts, or unguided darts with an aiming launcher?**  
Start with unguided darts and an aiming launcher. In 2024 good ones had a spread smaller than a small armor plate at 25 m. In 2025 a team of new members reported 9 hits on the fixed base target in 5 rounds at the finals, aiming with LiDAR plus camera calibration. Guided darts cost hundreds of yuan each, can break on every shot and must see the guide light early. <sub>tested; 2020 to 2025 · threads [1](https://bbs.robomaster.com/article/54237), [2](https://bbs.robomaster.com/article/761299), [3](https://bbs.robomaster.com/article/7723)</sub>

**Darts group well in testing but miss in the match.**  
Before the match, select at least 4 darts that land in the same place, and correct yaw and pitch in the adaptive training session. In the match, have the hero operator or a spectator report the impact point to the gimbal operator, who adjusts the launch. After the first hit, keep those values. Dart wear, launcher wear, real field dimensions and air currents all shift the impact point. <sub>2024 · threads [1](https://bbs.robomaster.com/article/54237), [2](https://bbs.robomaster.com/article/9660)</sub>

**Darts of the same design fly differently.**  
Control the center of mass: loose assembly and manufacturing error shift it sideways, which strongly affects yaw. Avoid ad hoc hot glue, soldered extension wires and improvised camera mounts. Humidity also deforms darts and changes their weight, so tuned values stop working. Build a batch early, fire many and group those that land together. CFD is not needed for unguided darts. <sub>2024 to 2026 · threads [1](https://bbs.robomaster.com/article/1884423), [2](https://bbs.robomaster.com/article/9660)</sub>

**The dart tumbles in flight.**  
Fix the balance first: tumbling mostly depends on where the center of gravity sits relative to the center of pressure. One beginner's advice for unguided darts: center of mass as far forward as possible, no canards, straight or swept-back wings and a larger wing area. A friction wheel launch takes only about 4 ms and can add pitch, yaw or roll rotation, so tune the launcher too. <sub>2020 to 2021 · threads [1](https://bbs.robomaster.com/article/6907), [2](https://bbs.robomaster.com/article/7421), [3](https://bbs.robomaster.com/article/8317)</sub>

## Dart launcher

**Friction wheels, springs, rubber bands or air: which launcher type should we choose?**  
Friction wheels are a sensible first choice: teams know them, speed is easy to adjust, and all four darts can go in one launch window. Springs are more consistent than rubber and less sensitive to temperature, but changing the force may need a redesign. Rubber is simple but its force changes with use and cold. Testers found pneumatics inconsistent, and the 2020 rules restricted gas; check the current manual. <sub>2020 to 2021 · threads [1](https://bbs.robomaster.com/article/8317), [2](https://bbs.robomaster.com/article/6763), [3](https://bbs.robomaster.com/article/7427), [4](https://bbs.robomaster.com/article/7640)</sub>

**What launch speed does a dart need, and what if the range is too short?**  
Plan for about 16-18 m/s. The 2020 official test flew a 150 g dart 28 m at 16.5 m/s. A 2021 team with two friction wheel stages reached only about 20 m with a 134 g dart on a 169 g slider at 16 m/s. To gain range, cut the launched mass, use larger wheels or add stages. More stages can backfire: in one launcher the tight-fitting dart hit the second stage and slowed down. <sub>staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/6968), [2](https://bbs.robomaster.com/article/8317), [3](https://bbs.robomaster.com/article/8334), [4](https://bbs.robomaster.com/article/6524)</sub>

**What should happen to the dart slider after launch?**  
Plan this early, or the next slider hits it. Options: stop it at the rail end and brake it; let it leave the rail into a catcher, though ball sliders may lose balls; or guide it round a bend, which needs a custom slider without balls. For guided darts, also check the accelerometer range, because launch reaches 16 m/s in about 4 ms. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8317)</sub>

**Does the launcher need a pitch axis, and what should drive yaw and pitch?**  
Pitch can go if the launch force is adjustable; several teams use a fixed angle for better damping and stability. Keep pitch during development to find the angle with the most stable flight. For drives, 42-size stepper motors with lead screws work on both axes, and linear actuators take less space. Gears do not self-lock, so let the axis settle before firing. <sub>2021 to 2025 · threads [1](https://bbs.robomaster.com/article/761045), [2](https://bbs.robomaster.com/article/8043)</sub>

**How can we fire four darts without a complex reloading mechanism?**  
With friction wheels, let the darts wait on the rail and push them in one after another. Other ideas are a rotating or stacked magazine, a gravity feed with push rod, or a fixed rail per dart; none came with test results. Do not plan on pre-tensioned launchers: the 2020 rules banned darts from being ready to fire outside the 7-minute match. Check the current manual. <sub>2020 to 2021 · threads [1](https://bbs.robomaster.com/article/8317), [2](https://bbs.robomaster.com/article/6902), [3](https://bbs.robomaster.com/article/7329), [4](https://bbs.robomaster.com/article/6907)</sub>

**Where is a thorough design guide for a friction wheel dart launcher?**  
Read Harbin Engineering University's guide at bbs.robomaster.com/article/715236 (2025, in Chinese, over 40,000 characters). It covers wheel acceleration, aerodynamics, a flight simulation model, causes of poor accuracy and tuning at the event. The thread also has dart drawings and electronics. Only the straight-fin dart is a full assembly; for the others, swap in the dart body yourself. <sub>staff; 2025 · threads [1](https://bbs.robomaster.com/article/767577), [2](https://bbs.robomaster.com/article/715236)</sub>

## Dart body, battery and practice gear

**Dart bodies or wings crack on impact. Which material should we use?**  
Use TPU for the body: two teams found it clearly better than PLA, and several recommend it for friction wheel launchers. One team also rated PETG above PLA and resin. Foam board gave one team poor results. Resin wings crack and PLA wings split, so treat PLA wings as consumables. One team carries the load with a carbon fiber plate skeleton inside the wing and prints only the outer skin. <sub>tested; 2020 to 2021 · threads [1](https://bbs.robomaster.com/article/7421), [2](https://bbs.robomaster.com/article/8002), [3](https://bbs.robomaster.com/article/7490)</sub>

**Dart batteries or lithium-ion capacitors swell, leak or burst after landings.**  
Retire any swollen, dented or leaking cell at once; it is a fire risk. For darts of about 180 g or more, use a 1S model LiPo, because hard landings can short a rigidly fixed lithium-ion capacitor inside. Surround the cell with printed protection at a slight clearance fit, never a press fit. Keep lithium-ion capacitors above 2.5 V and use a linear charger that stops below 4 V. <sub>2022 to 2026 · threads [1](https://bbs.robomaster.com/article/714435), [2](https://bbs.robomaster.com/article/8830)</sub>

**How can we make a cheap practice dart head to save the official trigger device?**  
Print a shell in TPU 95A at 30% infill, insert a machined 6061 aluminum filler and bond them with 1:1 epoxy that cures in about 24 h. 15-minute epoxy sets brittle. Tune the weight with the amount of glue: one batch came out at 40.0 g, while official heads can vary by 1 to 2 g. Cost was under 10 RMB each in 2026. Wear gloves and a mask. For testing only. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1882879)</sub>

**How do we build a practice dart target with a guide light that survives hits?**  
Print the body in TPU 95A or 98A on a bed of at least 250 x 250 mm; PLA, PETG and TPU for AMS crack or bond poorly. Use a 520-530 nm green 30 W LED (10 series, 3 parallel) at about 22 V with a heat sink and milky cover; another team found 20 W enough. One TPU 95A print took several hundred hits with slight cracks. The bracket fits the old type A armor plate; trim it for newer ones. <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/55658)</sub>

## Dart guidance and electronics

**The dart or launcher camera misses a guide light or locks onto the wrong green light.**  
Plan exposure for two brightness levels: in 2026 one team measured the base light at about twice the outpost light, so one aperture did not suit both at first. Test against green light bars on robots, which were picked up as targets. The trigger device's own light also disturbed the dart camera. Check the current rules before covering any part of the trigger device. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1884015)</sub>

**Which camera and processor suit a dart that tracks the green guide light?**  
Aim for at least 50 fps; a K210 reached only about 20 fps on color blobs. One 2022 design ran an MT9V034 global-shutter camera at 240x240 and 132 fps with an FPGA. Avoid the RV1126: it is discontinued, with a poor SDK and difficult layout; one designer found the RK3566 much better. Get stable flight and a reliable launch before adding a camera. <sub>2021 to 2025 · threads [1](https://bbs.robomaster.com/article/7966), [2](https://bbs.robomaster.com/article/9028), [3](https://bbs.robomaster.com/article/764507)</sub>

**What should we fix before copying an open-source dart control or power board?**  
South China Normal V2.0 (OpenMV + STM32G4): replace the LDO feeding the H7, which may lack current and upset the camera, and fit 5.1k USB-C pull-downs for C-to-C cables. Sichuan University power board: use a bipolar latching Hall sensor (marked U18), not the OH49E in the 3D model, solder the lithium-ion capacitor last, and recharge stored boards, as the sensor draws mA-level current. <sub>2025 · threads [1](https://bbs.robomaster.com/article/714440), [2](https://bbs.robomaster.com/article/714435)</sub>
