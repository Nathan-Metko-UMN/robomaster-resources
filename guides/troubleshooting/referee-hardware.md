# Referee system hardware: common problems

Faults, mounting and wiring of the RoboMaster referee modules. Read the main controller screen first: it names the offline module, so check that module's cable next. Limits change by season, so confirm distances in the current manual.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [No power or module offline](#no-power-or-module-offline) · [Armor plates](#armor-plates) · [Speed monitor](#speed-monitor) · [Video link](#video-link) · [RFID and positioning](#rfid-and-positioning) · [Cables, serial data and Wi-Fi](#cables-serial-data-and-wi-fi) · [Practice armor and drawings](#practice-armor-and-drawings)

## No power or module offline

**The light bar is yellow and the chassis or gimbal gets no power. Why?**  
The self-check failed, usually because a module is offline. Read which one on the main controller screen and check its cable to the power management module; in one case the power management cable itself was bad. For bench tests with an incomplete set, disable the self-check for each missing module (Debug Option > ignore offline on 2019 firmware). <sub>tested; 2016 to 2021 · threads [1](https://bbs.robomaster.com/article/8073), [2](https://bbs.robomaster.com/article/7334), [3](https://bbs.robomaster.com/article/6729), [4](https://bbs.robomaster.com/article/6007)</sub>

**Without a server, the main controller hangs on CONNECTING TO AP, gives no 24 V, or shows 0 HP or 0 barrel heat**  
Turn on Offline Mode (Debug Option > Offline Mode in the 2018 menu). Otherwise the controller waits for a match server and does not calculate HP or barrel heat. In 2018, ignoring all offline modules did not cure the hang, but Offline Mode did. If you own only part of the system, also turn off offline-module detection. <sub>tested; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8165), [2](https://bbs.robomaster.com/article/7781), [3](https://bbs.robomaster.com/article/5714), [4](https://bbs.robomaster.com/article/4382)</sub>

**After a firmware update the outputs stay off, or robot type and ID are stuck on Red 1 infantry**  
Flash every referee module to the same release and keep the main controller connected. On 5.0.1.x (2019) the outputs stayed off until versions matched. If type and ID are stuck, roll the main controller back one version, flash the newest again, then set type and ID. Several teams confirmed this on 5.0.1.4 (2019). <sub>tested, staff; 2019; older gear · threads [1](https://bbs.robomaster.com/article/6007), [2](https://bbs.robomaster.com/article/6006), [3](https://bbs.robomaster.com/article/6071)</sub>

**A referee module seems broken. How do we find the faulty part?**  
1) Check the wiring for errors and shorts. 2) Confirm the last update worked by reading the module's version number. If an update will not start, click update first, then power the module on. 3) Swap the cable, then the module, with a working robot. One speed monitor only needed another extension cable. If a module also fails on a good robot, replace it. <sub>tested, staff; 2016 to 2018 · threads [1](https://bbs.robomaster.com/article/4888), [2](https://bbs.robomaster.com/article/3140), [3](https://bbs.robomaster.com/article/2674)</sub>

**The robot reaches 0 HP but still has power, or the wrong output is cut**  
Watch the power management module when the robot is killed. If its lights stay on, it is not cutting the outputs: update all referee modules and the server to matching versions, then ask support for a replacement. Check that chassis and other outputs are not swapped and that no load is wired straight to the battery. Test offline and online; one 2021 robot died correctly only offline. <sub>staff; 2015 to 2021 · threads [1](https://bbs.robomaster.com/article/8221), [2](https://bbs.robomaster.com/article/3191), [3](https://bbs.robomaster.com/article/3203), [4](https://bbs.robomaster.com/article/576)</sub>

**The robot reboots, or stops moving after a revive. Is the referee system at fault?**  
Check your own power path first. Look for play in the referee input plug, since all power runs through it; a loose plug caused full restarts in 2015. In a 2021 appeal, server logs showed normal power commands and output readings, so the result stood. Before the event, test wiring and code through repeated power cuts and revives. <sub>staff; 2015 to 2021 · threads [1](https://bbs.robomaster.com/article/7587), [2](https://bbs.robomaster.com/article/640)</sub>

**The main controller is dead: no LEDs, no display, no 24 V output**  
Measure the voltage on the input wires first; a broken cable is the most likely cause. If input and output voltages are present but LEDs and display stay dark, send the module for repair. Known damage: overlong screws at the base of the light post touched the board and burned it out (2017), and a gimbal struck the light bar (2018). Check screw length and gimbal travel. <sub>staff; 2017 to 2018 · threads [1](https://bbs.robomaster.com/article/4297), [2](https://bbs.robomaster.com/article/3622), [3](https://bbs.robomaster.com/article/3394)</sub>

**Main controller settings, such as disabled modules, are lost after a power cycle**  
Long-press the confirm key until the screen shows 'save to flash' and then 'save success'. Changing the setting alone does not store it. Staff tested this on 2017 firmware 2.0.0.71. One user still lost settings after the success message, so power cycle once and check. <sub>2016 to 2017; older gear · threads [1](https://bbs.robomaster.com/article/3253), [2](https://bbs.robomaster.com/article/2629)</sub>

**Can we feed the referee system 12 V or 36 V instead of 24 V?**  
Feed it 24 V. For 36 V loads, staff (2016) said to put a boost module on the referee output. Never put 36 V on the input: a team found an MP2482DN chip inside, which they said withstands 30 V at most. At 12 V (2015) the system showed a low-voltage warning. Check the limits in the current module manual. <sub>staff; 2015 to 2016; older gear · threads [1](https://bbs.robomaster.com/article/2612), [2](https://bbs.robomaster.com/article/625)</sub>

## Armor plates

**The main controller shows an armor module offline. How do we check and set armor IDs?**  
Hit each plate and watch the auxiliary lights on the light bar. If they flash for every plate, the IDs are wrong; if some plates give no flash, check those cables. A four-plate infantry needs IDs 0 to 3. To set them (2017 menu): SystemSetup > Strike IDSetup, then hit the plates in order, front first, then counterclockwise. The first one hit becomes ID 0. <sub>staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/5981), [2](https://bbs.robomaster.com/article/3394), [3](https://bbs.robomaster.com/article/3622)</sub>

**Armor plates stay dark or no longer connect after a firmware update**  
Unplug all plates, then connect them one at a time: flash the plate, set its ID, move to the next. Upgrading several plates that share an ID corrupts their firmware, and new plates all ship as ID 0 (2018 FAQ). Set unique IDs before every upgrade. One reply says the ID Reset function on the main controller does not clear the conflict. <sub>tested, staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/6256), [2](https://bbs.robomaster.com/article/5981), [3](https://bbs.robomaster.com/article/3622)</sub>

**An armor plate flashes both red and blue after power-on**  
Remove anything pressing on the plate, such as a tight mount, and power-cycle. If it flashes at most power-ups, the pressure sensor is damaged: replace the module. Also check robot type and ID, because small and large plates use different self-test parameters. Fit a bumper: the 2018 FAQ rates the sensor for a golf ball at 16.5 m/s, and collisions can exceed that. <sub>staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/4856), [2](https://bbs.robomaster.com/article/3394), [3](https://bbs.robomaster.com/article/3171), [4](https://bbs.robomaster.com/article/3622)</sub>

**An armor plate shows a purple light**  
In a match, suspect the main controller and its cable. Staff (2025) said internal cable damage can cause purple light, and swapping the main controller cured the reported case. Do not pull on the cables. During a firmware upgrade on the 2018 system, purple meant the plate was using large-plate parameters; if it is a small plate, check robot type and ID. <sub>staff; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/760616), [2](https://bbs.robomaster.com/article/3622)</sub>

**Hits on one plate do not register, or only very hard hits do**  
Inspect the mount by hand. A sensor can fall off the shell and still show online because its cable is connected (2015 case). If the mount is sound, swap in a known good armor module; in a 2019 case the old one was judged broken. Retest between matches: in a 2024 survey, teams reported large plates failing the hit check again after one match. <sub>staff; 2015 to 2024 · threads [1](https://bbs.robomaster.com/article/340270), [2](https://bbs.robomaster.com/article/6123), [3](https://bbs.robomaster.com/article/834)</sub>

**A 17 mm hit registers as 42 mm. Is the plate faulty, and what speed counts as a hit?**  
Not necessarily. Staff (2024) said projectile recognition cannot be 100% accurate, the error rate is very low, and the event checks for false 42 mm hits. RM2019 minimum contact speeds were 12 m/s for 17 mm and 8 m/s for 42 mm, and horizontal speed counts too. Force above the threshold adds no damage. Check the current manual for values. <sub>staff; 2016 to 2024 · threads [1](https://bbs.robomaster.com/article/340270), [2](https://bbs.robomaster.com/article/4981), [3](https://bbs.robomaster.com/article/2280)</sub>

**What may we attach to or place near an armor plate?**  
Use the spare holes on the armor support frame. Staff said the two plate mounting holes may not carry team mechanisms. Keep structure out of the 145 degree zone, which spreads outward from the plate on all sides, not in one plane. Fix support frame A firmly. These are 2019 rules, so check the current manual. <sub>staff; 2019; older gear · threads [1](https://bbs.robomaster.com/article/5785), [2](https://bbs.robomaster.com/article/5569), [3](https://bbs.robomaster.com/article/4856)</sub>

## Speed monitor

**The speed monitor fails self-check, goes offline or shows no muzzle speed**  
Line up the barrel. With no projectile inside, the receiver must see the emitter through the barrel holes, so make them somewhat larger than needed and fix the module rigidly. Take it off the barrel: if the self-check then passes, alignment is the cause. Next check the CAN connector and swap the cable. If readings stay wrong with good alignment, replace the module. <sub>tested, staff; 2016 to 2017 · threads [1](https://bbs.robomaster.com/article/3199), [2](https://bbs.robomaster.com/article/3140), [3](https://bbs.robomaster.com/article/3216), [4](https://bbs.robomaster.com/article/2612)</sub>

**The speed monitor lights look wrong: dark sides, green flashes, or not matching the shots**  
Often no fault. At power-on, one green flash means calibrated; several mean not calibrated. Since firmware 4.0.1.11 (2018) the whole strip shows heat, not the green side lights, so unlit sides are normal. At very high fire rates the running light cannot match every shot; the heat the referee system calculates is what counts (staff, 2025). On 2017 modules, slow flashing in team color meant lost CAN. <sub>tested, staff; 2017 to 2025 · threads [1](https://bbs.robomaster.com/article/760616), [2](https://bbs.robomaster.com/article/4508), [3](https://bbs.robomaster.com/article/4511), [4](https://bbs.robomaster.com/article/4516)</sub>

**How do we mount the speed monitor so that it holds and passes inspection?**  
Use only the mounting methods in the referee manual; staff refused custom ones in 2019. Do not mount it upside down, because that disturbs its angle measurement. The threads strip easily, so let a 1-2 cm barrel piece inside the module locate it instead of trusting screws alone. Do not force the M4 set screw on the 42 mm unit; its nut is only an insert in plastic (2017). <sub>staff; 2017 to 2021 · threads [1](https://bbs.robomaster.com/article/7857), [2](https://bbs.robomaster.com/article/6058), [3](https://bbs.robomaster.com/article/5216), [4](https://bbs.robomaster.com/article/3378)</sub>

**What must stay away from the speed monitor?**  
Large magnetic parts: steel barrels, friction wheel motors and the video link fan. The 2019 manual banned them inside a 70 mm diameter sphere centered on the logo, because the module contains a magnetometer. Aluminum foil does not stop the interference. Usual industrial cameras and aluminum armor plates were accepted. Use brass or nylon, not steel screws. Check the current limit. <sub>staff; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6031), [2](https://bbs.robomaster.com/article/5736), [3](https://bbs.robomaster.com/article/5216), [4](https://bbs.robomaster.com/article/5320)</sub>

**How much of the speed monitor's light strips may be covered?**  
Less than 1/5 of the side light area under 2019 rules. The one exception was the hero, where the 42 mm and 17 mm units could cover each other. Check visibility before you fix the shooter layout: a 2021 dual-gimbal sentry risked failing inspection, and its team said vertical friction wheels would improve it. Check the current limit. <sub>staff; 2019 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/8542), [2](https://bbs.robomaster.com/article/4856), [3](https://bbs.robomaster.com/article/5400)</sub>

**A sentry has two 17 mm speed monitors, but the screen shows ID 2 as 42 mm with no data**  
This was normal on the 2021 system: the screen always listed one 17 mm and one 42 mm entry and showed live data only for ID 0. Turn on the mobile barrel setting for the sentry and read ID 2 from the referee serial output. If its values are missing there, update all module firmware and check your receive array. <sub>tested; 2021; older gear · thread [1](https://bbs.robomaster.com/article/8012)</sub>

## Video link

**The video link drops out or restarts during a match**  
Check the supply wiring to the gimbal first, above all if the speed monitor and positioning module drop at the same moment. In a 2025 national finals case, staff found unstable power to the gimbal-side modules in the match data. All three restarted together and the modules were not at fault. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/814559)</sub>

**The student version of the video link keeps disconnecting or will not connect at school**  
Match each transmitter to exactly one receiver. Do not run one transmitter with several receivers or several transmitters with one receiver. Follow the student version release notes and do not modify the configuration table. This version opens only a limited number of channels, and the local radio environment affects it (staff, 2024). <sub>staff; 2024 · thread [1](https://bbs.robomaster.com/article/340270)</sub>

**The video link transmitter activated for the wrong region, or hangs on activating**  
No user-side fix was found for either. For a wrong region, send the module back to the manufacturer; teams cannot reset it themselves. Two teams hit this after activating with a VPN on (2022). Turn off any VPN before you activate a transmitter. <sub>2022 · thread [1](https://bbs.robomaster.com/article/8829)</sub>

**Where should the video link transmitter sit, and can metal or a camera go above it?**  
Keep metal away from the top, where the antenna is. The loss depends on the cover's position, area, volume and material, so test the link in your real layout. Do not stack it on the speed monitor. A clamp instead of its own screws was allowed in 2019. Keep the air outlet clear: overheating and static were the suspected, unproven causes when units burned out in 2021. <sub>staff; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8057), [2](https://bbs.robomaster.com/article/5466), [3](https://bbs.robomaster.com/article/5413), [4](https://bbs.robomaster.com/article/6065)</sub>

**The video link receiver shows no picture on the monitor, or one frame and then freezes**  
Connect the receiver straight to the monitor. For VGA, use an HDMI-to-VGA adapter with its own USB power; passive ones often give no picture (2017). Then pair again with the buttons on receiver and transmitter. If it freezes after one frame, tick automatic pairing in the main controller settings; manual pairing was not yet developed in March 2019. <sub>tested; 2015 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/5683), [2](https://bbs.robomaster.com/article/3223), [3](https://bbs.robomaster.com/article/693), [4](https://bbs.robomaster.com/article/694)</sub>

## RFID and positioning

**The RFID module reads field tags only sometimes, or its range drops when the motors run**  
Move motor cables, the center board and other high-current wiring away; staff suggested more than 5 cm. Put no metal between the module and the ground card. The 2019 module detected at 100 mm (±5%) from its lower face, so leave margin and test with motors under load. One team got steadier reads with layers of aluminum foil above the module (2024). <sub>staff; 2016 to 2024 · threads [1](https://bbs.robomaster.com/article/340270), [2](https://bbs.robomaster.com/article/5493), [3](https://bbs.robomaster.com/article/5381), [4](https://bbs.robomaster.com/article/3222)</sub>

**The RFID card is detected, but swiping it triggers no function**  
Cards written by teams do not work. The client may show a read, but the match function does not trigger, even after you set the card up in RoboMaster Assistant (2021). Do not rewrite an official card either: saving a new function with Assistant 1.6 (2018) left cards without effect, and no way to restore them was given. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/7874), [2](https://bbs.robomaster.com/article/4489)</sub>

**The positioning (UWB) module fails to calibrate**  
Take it off the robot, hold it a little away and calibrate there with two full turns. If that works, its position is the cause. The 2017 manual, as quoted, recommended at least 20 cm from motors, the video link and magnetic parts, and never under 10 cm. Staff allowed it on the yaw gimbal in 2019 if all other mounting rules were met. Check the current manual. <sub>tested, staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/5764), [2](https://bbs.robomaster.com/article/3222), [3](https://bbs.robomaster.com/article/3208)</sub>

## Cables, serial data and Wi-Fi

**How do we run referee cables through a slip ring?**  
Do not cut the cable on a referee module. Make an extension with matching connectors and cut that one. One reply calls the connector M8 (2021); check pin count and gender on your cable. It carries two power wires plus CANH and CANL; the manual has the pin order. A slow green blink on the speed monitor points to a shorted signal line (2018). <sub>staff; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8033), [2](https://bbs.robomaster.com/article/7576), [3](https://bbs.robomaster.com/article/5643), [4](https://bbs.robomaster.com/article/4085)</sub>

**Our board gets no referee serial data, or the PC finds no serial port**  
Bypass your board: connect the referee serial output to a PC with a USB-to-TTL adapter and view it in hex. Frames start with A5. If they appear, the fault is in your wiring or code. If not, check that you are on the user data port, not the upgrade port, then reflash the firmware and inspect the connector. If micro USB gives no port, try a cable that carries data. <sub>tested; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8037), [2](https://bbs.robomaster.com/article/5940), [3](https://bbs.robomaster.com/article/4389)</sub>

**Should we connect the "+" pin on the main controller's student UART port?**  
No. Connect only G, Tx and Rx, and power your board from another source. On the 2017 main controller "+" floats by default. Two teams tied it to their controller board's VCC: one blew a tantalum capacitor, the other lost its main controller. Leave "+" open on the firmware upgrade port too. <sub>tested; 2017; older gear · thread [1](https://bbs.robomaster.com/article/3144)</sub>

**The main controller joins Wi-Fi but not the server, or reboots after a Wi-Fi scan**  
Set robot type and ID again so that no two robots share one. If IDs are unique and it connects only after retries, suspect weak Wi-Fi; a higher-power router stopped one team's dropouts. If it reboots after a scan, update the firmware. The 2019 version failed with fewer than 5 networks in range, and extra phone hotspots got around it. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5789), [2](https://bbs.robomaster.com/article/5982)</sub>

## Practice armor and drawings

**How do we build a cheap armor plate as an auto-aim target?**  
A 2025 design uses an STM32G030F6P6, MAX3485, IP5306 and XL-3528RGBW-HM LEDs, costs about 15 yuan a set and fits old armor shells. RS485 links plates so colors change together. Unplug the battery before flashing by ST-LINK. Simpler: a 3D-printed shell with 12 V red and blue LED strip, a diffuser and a switch. If the light is dim, suspect counterfeit LEDs. <sub>tested; 2020 to 2026 · threads [1](https://bbs.robomaster.com/article/1903430), [2](https://bbs.robomaster.com/article/9493), [3](https://bbs.robomaster.com/article/7357)</sub>

**Is there an open design for a practice armor plate that detects hits?**  
Two. The GitHub project Armors (PCB on OSHWHub as ArmorM) imitates AM02 and AM12 with a strain gauge between 3 mm fiberglass panels; its code was unfinished in 2022. RobotPilots' 2023 package in forum thread 9493 uses a vibration sensor and a G030F6P6, with outpost and base drawings. To tell 17 mm from 42 mm hits, record the pressure range of each yourself. <sub>2020 to 2023 · threads [1](https://bbs.robomaster.com/article/9493), [2](https://bbs.robomaster.com/article/8940), [3](https://bbs.robomaster.com/article/7357)</sub>

**Where are the manual and 3D models, and how are mounting distances measured?**  
On the RoboMaster website: the manual is under related documents on the referee system page, and the product pages carried STEP files for all modules in 2019. Do not model from the dimensions in the specification manual; one user got large errors. For distances, use the reference the manual names. If it names none, use the gap between nearest edges (team advice, 2024, not staff). <sub>tested; 2019 to 2024 · threads [1](https://bbs.robomaster.com/article/9645), [2](https://bbs.robomaster.com/article/9185), [3](https://bbs.robomaster.com/article/6242), [4](https://bbs.robomaster.com/article/4856)</sub>
