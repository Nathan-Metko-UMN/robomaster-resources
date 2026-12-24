# Engineer robot: common problems

Lifts, air systems, grippers, operator control, rescue and design choices for engineer robots. If a mechanism jams, first check that every rail has two bearing elements. Check size, air and camera limits in the current manual.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Lift and linear motion](#lift-and-linear-motion) · [Air and vacuum](#air-and-vacuum) · [Solenoid valve driver](#solenoid-valve-driver) · [Gripping ore and parts](#gripping-ore-and-parts) · [Control and vision](#control-and-vision) · [Rescue and chassis](#rescue-and-chassis) · [Choosing a design](#choosing-a-design) · [Practice field and charging](#practice-field-and-charging)

## Lift and linear motion

**The lift or linear slide tilts, twists or jams. How do we stop it?**  
Put two bearing elements on every rail: two linear bearings per round shaft or two carriages per linear guide. With only one, assembly error and motor torque twist the stage until it locks. Drive both sides, for example with one M2006 per side. With a single motor, push at the center or run a cross shaft to both sides. Linkage lifts have many pivots, which reduce stability and life. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6382), [2](https://bbs.robomaster.com/article/4790), [3](https://bbs.robomaster.com/article/6338)</sub>

**The lift's timing belt skips teeth. Should we change the belt or go to chain?**  
Switch to chain: it carries more load and tolerates more error, but is heavier and has more backlash. 04C chain bolts straight to the stage: drill two or three M3 holes at 6.35 mm spacing and screw through the chain. Keep timing belts for light loads, where they are lighter and more precise. The case was a 3M belt; nobody confirmed that 5M or XL stops the skipping. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/5916), [2](https://bbs.robomaster.com/article/7907), [3](https://bbs.robomaster.com/article/9621)</sub>

**Which guides and drives suit a lift: linear rails, drawer slides, round shafts or screws?**  
Use linear rails: compact, strong, easy to fit. Round shafts are heavy and hard to keep parallel. Reports on drawer slides differ: three-section ones were said not to sag, two-section ones sag and derail, and one builder's became very loose. For heavy lifts a ball screw is stiff and efficient but heavy and costly. Pick a stock size, since custom ones have long lead times. <sub>2018 to 2024 · threads [1](https://bbs.robomaster.com/article/9602), [2](https://bbs.robomaster.com/article/8343), [3](https://bbs.robomaster.com/article/5881), [4](https://bbs.robomaster.com/article/4122)</sub>

## Air and vacuum

**Air cylinders slow down and the pressure falls towards zero under load. What do we check?**  
Add a rated buffer tank after the regulator; one team said a buffer volume helped a lot. Then check for leaks, a slow solenoid valve, and a second regulator fed above its rated inlet pressure (one case fed it 3 MPa). If a tank refills too slowly, raise the bottle regulator output within the part ratings and use a thicker tube from the bottle. <sub>2019 · threads [1](https://bbs.robomaster.com/article/5732), [2](https://bbs.robomaster.com/article/5748), [3](https://bbs.robomaster.com/article/6083), [4](https://bbs.robomaster.com/article/5693)</sub>

**The bottle regulator still gives about 3 MPa. How do we get below 1 MPa with enough flow?**  
Look for two adjusters, one for pressure and one for flow. Set the pressure low, in tiny steps because it rises fast, and open the flow valve wider; nearly closed, it passes almost no gas. This was enough for small-bore cylinders. Otherwise add a second regulator rated for that inlet pressure, or a buffer chamber with a 0.6 MPa relief valve. <sub>2019 · threads [1](https://bbs.robomaster.com/article/6001), [2](https://bbs.robomaster.com/article/5692), [3](https://bbs.robomaster.com/article/5732)</sub>

**An air cylinder moves too fast. Where does the flow restrictor go?**  
Put flow control (throttle) valves on the exhaust ports of the 5/2 solenoid valve. A restrictor on the valve's air inlet had little effect in one team's test, because it hardly slows the high-pressure supply air. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6413)</sub>

**The regulator leaks at its threaded joint. How do we seal it, and how do we refill safely?**  
Empty the bottle and release all pressure first. Then unscrew the joint, wrap the thread with PTFE tape and refit it; one team also mentioned thread sealant. When you fill from a compressor, drain it so oil and water stay out of the bottle, and disconnect only when the line is back at normal pressure. Never exceed the rating of the bottle, valve or hose. <sub>2019 · threads [1](https://bbs.robomaster.com/article/5693), [2](https://bbs.robomaster.com/article/5685)</sub>

**What does a safe pneumatic system need, and how much air does a match use?**  
Use a certified high-pressure bottle, a dual-gauge regulator mounted on it and a rated low-pressure tank. Match the bottle thread, usually M18. Teams regulate 20 MPa down to 0.6-0.8 MPa. One 0.4 L bottle at 20 MPa lasted a 2018 robot two matches; measure your own use. Do not use drink bottles as tanks: they can burst. Check the pressure limits in the current manual. <sub>2017 to 2020 · threads [1](https://bbs.robomaster.com/article/5693), [2](https://bbs.robomaster.com/article/5685), [3](https://bbs.robomaster.com/article/5570), [4](https://bbs.robomaster.com/article/4790)</sub>

**What vacuum should a suction cup system reach, and what matters in the pump design?**  
Xi'an Jiaotong University's 2022 system reached -0.073 MPa; pumps on sale were rated -0.083 to -0.092 MPa. Keep vacuum lines short, balance the rotating parts of a home-made pump and allow for an extra battery. A centrifugal fan also works: Beijing Forestry University's all-electric 2022 engineer used one for ore suction, with water cooling for long runs. <sub>2022 to 2023 · threads [1](https://bbs.robomaster.com/article/9167), [2](https://bbs.robomaster.com/article/9554), [3](https://bbs.robomaster.com/article/9168)</sub>

## Solenoid valve driver

**Valve driver channels light up at power-on or when we touch the pins. Why?**  
Fit a 1k resistor between base and emitter of the 8050 transistor. At 12 V or 24 V the optocoupler's off-state leakage is large enough for the 8050 to amplify it, so the indicator LED glows. Touching the pins adds more base current. The team tested this fix and it worked. <sub>tested; 2015 · thread [1](https://bbs.robomaster.com/article/94)</sub>

**Which resistors does a TLP521 and 8050 valve driver need, and why do the optocouplers die?**  
Assume 8050 gain 30 and TLP521 transfer ratio 30%. For a 24 V, 30 mA load and 3.3 V input, use a 10k base resistor (limit 24k) and 330 ohm for the LED (limit 660). For 12 V at 150 mA the limits are 2.4k and 120 ohm. Most dead parts had a failed input LED, which withstands only about 5 V in reverse. A 1N4148 across the input is meant to clamp that; test it on your board. <sub>2015 · thread [1](https://bbs.robomaster.com/article/94)</sub>

## Gripping ore and parts

**Ore slips in the gripper. What can we put on the claws?**  
Line the claw faces with sandpaper, EVA foam or material from anti-slip gloves. Sandpaper adds friction and is not adhesive, so teams considered it allowed under the 2021 rules. Check the current manual for its wording on sticky materials. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7982), [2](https://bbs.robomaster.com/article/6360)</sub>

**How can the robot time a catch and confirm that it holds the ore?**  
Trigger the catch with a photoelectric sensor; operators cannot react fast enough to falling ore. One team found the sensor fast enough, though the operator still had to align the robot by hand. To confirm a pickup, use a laser distance sensor or a photoelectric switch. Do not use an aiming laser: staff said in the 2019 season that only one is allowed per shooter. <sub>staff; 2019 to 2022 · threads [1](https://bbs.robomaster.com/article/8792), [2](https://bbs.robomaster.com/article/5673), [3](https://bbs.robomaster.com/article/6330)</sub>

**How can the arm pick up and mount the detachable shooter when distance is hard to judge?**  
Replace the gripper with a self-centering docking head. Yancheng Institute of Technology's 2026 design uses a cone for rough guidance, petals to center the parts and six pins driven by a cam slot to lock them. The mating half sits on the shooter. STEP and STL files are shared; adjust the tolerances to your 3D printer. The authors see it as better suited to RMUL than RMUC. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1970686)</sub>

## Control and vision

**The operator cannot see the gripper. How do we add camera views?**  
Put the video link camera on a small gimbal or its own lift. Or aim small cameras at the gripper and show them on an onboard screen that the video link camera can see. The operator may use only the official video link picture, and you may not modify the referee system. Most of these answers date from 2019 to 2021, so check the current rules on extra cameras and screens. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/6502), [2](https://bbs.robomaster.com/article/6353), [3](https://bbs.robomaster.com/article/8388), [4](https://bbs.robomaster.com/article/22095)</sub>

**How do we build and test a cheap custom controller for the arm?**  
Copy the arm's joint layout and use smart servos as angle sensors. The code reads the angles, maps them and sends them over the referee system link. One team's second-hand UBTECH CAN bus servos, about 30 yuan each, ran the whole 2025 season without faults. HKUST used M3508 rotors as encoders in 2024. To test without a video link, use a two-way ESP32-S3 wireless serial bridge. <sub>tested; 2024 to 2025 · threads [1](https://bbs.robomaster.com/article/764351), [2](https://bbs.robomaster.com/article/48014)</sub>

**The engineer has too many motors for one control board. What can we do?**  
Move control to the onboard computer. HKUSTGZ's 2026 dual-arm engineer runs ROS2 and drives its motors through an EtherCAT-to-CAN adapter, which avoids several control boards. The release also covers the referee system and video link. Code: GitHub organization HKUSTGZ-ROBOMASTER-PNX, repository UpperComputerControlOpenSourceDoc. Hardware: https://bbs.robomaster.com/article/1345989 <sub>2026 · thread [1](https://bbs.robomaster.com/article/1889188)</sub>

**How do we get the 6D pose of an energy unit without a large labeled dataset?**  
Use YOLO on the RGB image for a rough region, then point cloud registration for the exact pose. YOLO can run on the CPU with OpenVINO. RealSense D435i and Orbbec Gemini 336L both worked; check the minimum range, as depth can vanish up close. FoundationPose with a YOLO mask needs only a 3D model and RGB-D, but relies heavily on a GPU; fewer initial pose candidates may speed up its first detection. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1970703)</sub>

## Rescue and chassis

**The rescue claw misses the dead robot or damages it. What works better?**  
Enlarge the capture area: a hook with eight directions needs less exact alignment. Or fit two microswitches and close the claw only when both are pressed. Grip the part meant for towing, not the armor plate mount, because the claw can tear the armor off. Electromagnets are an option but burn out easily, so watch their temperature. Pushing the robot is inefficient. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7941), [2](https://bbs.robomaster.com/article/6747), [3](https://bbs.robomaster.com/article/5909)</sub>

**The engineer tips over or breaks parts on steps. How should the chassis be built?**  
Keep the chassis as low as the current field allows. Use six wheels only if fast climbing matters: a rocker chassis climbs well but is heavier, has a high center of mass and can tip. Without auxiliary front wheels, approach slowly, as hitting the edge at speed breaks tires and sheet metal. Shenzhen University's 2019 robot used pairs of photoelectric switches to square up to the step. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/6985), [2](https://bbs.robomaster.com/article/5189), [3](https://bbs.robomaster.com/article/6358), [4](https://bbs.robomaster.com/article/6361)</sub>

**The robot is over the weight limit, or its frame wobbles. What do we change?**  
Weight: drill lightening holes in the aluminum square tube and run a topology optimization study on designed parts (included in SolidWorks 2018). Wobble: do not join square tubes with plates alone. Central South University's 2021 robot added angle brackets at some joints and a brace tube at the back of the outer frame, and the team called the result fairly stable. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/5925), [2](https://bbs.robomaster.com/article/8442)</sub>

## Choosing a design

**How do we decide which functions the engineer robot gets?**  
List every task in the current rules, rank them, build in that order and drop the rest. Then size the arm from the field drawings: in 2024 USTC put any-pose level 5 exchange first, which led to a six-axis arm. One second-year team dropped a suction cup arm mid-season because control was too hard; a plain claw then worked reliably. Build a rough version early, as most problems only show up in testing. <sub>2021 to 2024 · threads [1](https://bbs.robomaster.com/article/8440), [2](https://bbs.robomaster.com/article/22095), [3](https://bbs.robomaster.com/article/8343)</sub>

**Should we build a multi-joint arm or a linear-axis mechanism?**  
For fixed positions, linear axes are simpler and faster. For any-pose exchange, use more axes: Shenzhen University's 2023 arm (4 rotary, 3 linear joints) did level 5 in matches. Keep a sideways axis: it takes several ores without moving the chassis, and a team that dropped it later judged it well worth having. Check joint torque and tip shake early. M2006 joints had enough torque but were hard to tune. <sub>2020 to 2023 · threads [1](https://bbs.robomaster.com/article/8394), [2](https://bbs.robomaster.com/article/7304), [3](https://bbs.robomaster.com/article/9420), [4](https://bbs.robomaster.com/article/9402)</sub>

**Which open-source engineer robots are worth studying?**  
HKUST 2024 gantry (forum thread 48014): 8 axes, M2006 and M3508 motors plus two bus servos, under 10,000 yuan. Shenzhen University 2023 arm: https://pan.baidu.com/s/1ptYW-ydJuAczwa0VDL4ahQ?pwd=RP23 (code RP23). Capital Normal University 2024 SCARA simulation (thread 9605): MATLAB and Webots 2022b; do not size motors with it. All were built for the 2023 or 2024 rules. <sub>2023 to 2024; older gear · threads [1](https://bbs.robomaster.com/article/48014), [2](https://bbs.robomaster.com/article/9420), [3](https://bbs.robomaster.com/article/9605)</sub>

## Practice field and charging

**How do we build a cheap practice ore station?**  
Nanchang University built a lit exchange frame for about 310 yuan: two fiberglass layers on aluminum profiles, 0.5 mm white PETG diffusers, and LED strip cut into short pieces because it bends badly at corners. For a movable island, use aluminum extrusion, wood panels and four braked casters, plus anti-slip pads and weight. Soft EPE foam reduces bouncing. Take dimensions from the current field drawings. <sub>tested; 2020 to 2024 · threads [1](https://bbs.robomaster.com/article/74050), [2](https://bbs.robomaster.com/article/6935), [3](https://bbs.robomaster.com/article/6996), [4](https://bbs.robomaster.com/article/8331)</sub>

**What should we check when building the BIT DreamChaser wireless charger (LT3790, STM32F334)?**  
Use the files from 10 July 2025 or later. Earlier ones left the LT3790 CTRL pin unconnected and had the bootstrap diode footprint reversed. The update also adds an RC filter after the input voltage follower, because one team saw oscillation. If the DAC voltage is wrong, raise the CTRL divider resistors tenfold: the STM32F334 DAC drives little current. The authors warn it is risky without hardware experience. <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/716312)</sub>
