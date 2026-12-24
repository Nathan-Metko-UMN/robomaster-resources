# Rules and inspection: common problems

How to read the rules, stay inside the build limits and pass inspection. First check that you have the newest RMUC 2027 manuals: many staff answers here date from 2015-2019, so confirm every number marked with a year.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Inspection day](#inspection-day) · [Rules and versions](#rules-and-versions) · [Size and weight](#size-and-weight) · [Armor plates](#armor-plates) · [Shooter and gas](#shooter-and-gas) · [Power and wireless](#power-and-wireless) · [Appearance](#appearance) · [During the match](#during-the-match)

## Inspection day

**What should we check on each robot before pre-match inspection?**  
Referee modules rigid and at the right height; armor IDs set; latest referee firmware; cables clear of wheels and friction wheels; firmware, armor and RFID ports and the screen easy to reach; speed monitor sensors not blocked; main light bar visible; shooter fires by remote or laptop; chassis fed only from the referee system's measured output; robot labels on. From 2017 staff lists, so compare with the current checklist. <sub>staff; 2017 · threads [1](https://bbs.robomaster.com/article/3256), [2](https://bbs.robomaster.com/article/3394)</sub>

**Will inspectors let a small violation pass, or a robot that already passed a warm-up event?**  
Do not count on it. A robot that fails must be changed until it meets the rules before it may play (staff, 2015). Staff also said the 2019 warm-up inspection was loose on purpose, while the official competition is strict. Measure against the limits while you can still machine parts. <sub>staff; 2015 to 2019 · threads [1](https://bbs.robomaster.com/article/5841), [2](https://bbs.robomaster.com/article/481), [3](https://bbs.robomaster.com/article/457)</sub>

**Can we change or power on a robot after it has passed inspection?**  
No. In 2017 a robot that passed got a sticker, went to the waiting area and had to stay powered off. If a dispute later showed that a stickered robot did not meet the standard, it was treated as cheating. Finish all changes before inspection. <sub>staff; 2017; older gear · thread [1](https://bbs.robomaster.com/article/3256)</sub>

**The three-minute setup period is too short for us. How should we plan it?**  
Do the checks that need the operator first and end mechanical fixes before 2:30. In 2019 the rule sent people back to the operator room at 1 min 30 s, and referees urged the remaining field members off at 2 min 30 s. Rehearse against the clock and design covers that fit quickly. Check the times in the current manual. <sub>staff; 2015 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/5964), [2](https://bbs.robomaster.com/article/788)</sub>

## Rules and versions

**Where are the RMUC 2027 rule documents, and which version is current?**  
The official thread lists the rule, robot specification and participant manuals as PDFs in Chinese and English. Versions listed there: rule and specification manuals V1.0.0 (English October 28, 2026), participant manual V1.1.0 (English December 21, 2026). English files come out days after the Chinese ones, so compare version number and date before you rely on a file. <sub>staff; 2026 · thread [1](https://bbs.robomaster.com/article/1969149)</sub>

**How do we read the manual without missing a rule that forces a rebuild?**  
Use the specification tables as design requirements from day one. Split the manual among members, log unsure points and search for exact terms. Initial size and maximum size are separate limits, a round is not a match, and warning levels differ by a few words. Do not reuse last season's values. In 2017 one team had to rework its engineer and hero at the event with an angle grinder and duct tape. <sub>tested; 2017 · threads [1](https://bbs.robomaster.com/article/3724), [2](https://bbs.robomaster.com/article/3717), [3](https://bbs.robomaster.com/article/3716), [4](https://bbs.robomaster.com/article/3708)</sub>

**The rules do not mention our idea. Can we assume it is allowed?**  
No. Ask staff about the exact method you plan to use, not about the general wording, and follow the newest official Q&A. For the 2016 season the Q&A first agreed that only wired and radio links between robots were banned, but staff said no when asked directly about infrared. <sub>staff; 2015 · thread [1](https://bbs.robomaster.com/article/1251)</sub>

## Size and weight

**Do armor plates and other referee modules count toward the maximum size?**  
Yes. Leave room for them in CAD and measure with every module mounted. In 2018 inspection was described as placing a box of the maximum size over the complete robot. The 2019 answers disagree on exceptions: staff exempted the positioning module, its bracket and the light bar module only on the sentry, while another reply exempted them in general. <sub>staff; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/6035), [2](https://bbs.robomaster.com/article/6045), [3](https://bbs.robomaster.com/article/5074), [4](https://bbs.robomaster.com/article/4455)</sub>

**Two mechanisms break the size limit only if both extend. Is that allowed?**  
Design so that the robot stays inside the limit with everything extended. Staff said in 2019 that it may not exceed the maximum size in any state. Other teams said a hard stop or software interlock, declared at inspection, could pass, but staff did not support that. Going over size on the field after passing was described as cheating with a severe penalty. <sub>staff; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5946), [2](https://bbs.robomaster.com/article/5944), [3](https://bbs.robomaster.com/article/5567), [4](https://bbs.robomaster.com/article/5074)</sub>

**Is size measured only in the start pose, or also at full pitch and without power?**  
It covers the whole match, including the start pose and all gimbal movement. Check height at the extreme pitch angles, not only with the barrel level, and with power off. In 2019 staff said that a rail-mounted sentry that sags past its limit after losing power fails inspection. Add a mechanical hard stop; a simple bar under the moving part is enough. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5870), [2](https://bbs.robomaster.com/article/5681)</sub>

**Does the referee system count toward the robot weight limit?**  
Check the weight limit section and the inspection checklist in the appendix of the current manual; the 2017 manual had it in those two places. Old answers disagree: staff said in 2016 that it was not counted, but an earlier 2016 FAQ said the opposite. Plan for the mass either way. One team weighed its 2016 infantry modules at about 3.5 kg without the speed monitor. <sub>staff; 2016 to 2017 · threads [1](https://bbs.robomaster.com/article/3073), [2](https://bbs.robomaster.com/article/2544)</sub>

**What can make a drone fail inspection?**  
Missing batteries: normal inspection requires all of them installed, so design the weight with every battery fitted. If the drone fails, you lose it for the whole stage. Also, a gimbal that touches the ground when the frame is set down counts as oversize (staff, 2019), and a drone without a shooter still had to carry the referee system (staff, 2019). <sub>staff; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/803653), [2](https://bbs.robomaster.com/article/5526), [3](https://bbs.robomaster.com/article/5518), [4](https://bbs.robomaster.com/article/4958)</sub>

## Armor plates

**Does it count as blocking if a part covers the top armor plate only briefly?**  
Yes, if it goes beyond the permitted area, even during gimbal rotation or spinning (staff, 2019). The check was done with power off, in the position with the largest projected shadow, so limits in code do not help. Use mechanical stops or change the shape. Reloading gave the hero no exception. For an engineer that transforms, the referee judged by how long the armor was covered. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5773), [2](https://bbs.robomaster.com/article/5931), [3](https://bbs.robomaster.com/article/5560), [4](https://bbs.robomaster.com/article/5530)</sub>

**How rigid and how exact must the armor mounting be?**  
The plate must not visibly move against the chassis when shaken by hand. The position tolerance only covers installation error, not sliding in a match (staff, 2019). For the 15 degree top plate staff gave no number: no deviation may be visible to the naked eye. Keep wheels and pickup mechanisms out of the zone in front of the plate (145 degrees in 2017). <sub>staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/6054), [2](https://bbs.robomaster.com/article/5891), [3](https://bbs.robomaster.com/article/3394)</sub>

**Can the armor plates of one robot sit at different heights?**  
Yes under the 2019 rules, if each plate stays in its range. Lower edge above ground that season: infantry side armor 60-150 mm; engineer 60-400 mm, with more than 400 mm allowed only while climbing the resource island. The two sentry plates could differ within a set limit. Take today's ranges from the current manual. <sub>staff; 2019; older gear · threads [1](https://bbs.robomaster.com/article/6203), [2](https://bbs.robomaster.com/article/6181), [3](https://bbs.robomaster.com/article/5632)</sub>

**Can armor sit on an outer ring that turns independently of the wheels?**  
Do not build it without an official ruling. In the 2025 season several teams replied that armor moving relative to the chassis breaks the build rules (one cited S114). The chassis is defined by the parts that carry and move the robot, such as wheel sets and motors, not by the visible shell. <sub>2024 · thread [1](https://bbs.robomaster.com/article/341426)</sub>

**May we cut, paint or modify a referee system module so that it fits?**  
No. Change your own mount instead. Modules at the event are on loan and may be swapped, so a replacement would not fit a robot built around a modified part. The 2016 organizers named these as cheating: supports behind the armor that stop hits from registering, changed current or voltage sampling resistors, and moved speed monitor sensors. Passing the self-check does not clear you. <sub>staff; 2016 to 2018 · threads [1](https://bbs.robomaster.com/article/3936), [2](https://bbs.robomaster.com/article/2199), [3](https://bbs.robomaster.com/article/2621), [4](https://bbs.robomaster.com/article/2639)</sub>

## Shooter and gas

**Where must the speed monitor sit, and may the barrel stick out past it?**  
Mount it after the point where the projectile is fully accelerated: downstream of the friction wheels, or at the very end of the stroke on a pneumatic shooter. Insert the barrel fully; half way is not allowed. Only the section that mates with the module must meet the diameter limit. 2019 staff answers disagree on a barrel that extends past it, so ask the organizers first or add the length behind the module. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/6163), [2](https://bbs.robomaster.com/article/5690), [3](https://bbs.robomaster.com/article/5281), [4](https://bbs.robomaster.com/article/5271)</sub>

**Which gas bottle, regulator and buffer tank pass inspection?**  
2019 values: gas at 20 MPa or less, bottle rated for at least 30 MPa (also for CO2), working pressure 0.8 MPa or less, and a real dual-gauge regulator (an added external gauge was refused). Bring proof of the rating: nameplate, steel stamp, manual or certificate. Buffer tanks must meet the rules too; staff approved a plastic one marked for 0.8 MPa. Never use PVC pipe, it can shatter. <sub>staff; 2019; older gear · threads [1](https://bbs.robomaster.com/article/6138), [2](https://bbs.robomaster.com/article/5820), [3](https://bbs.robomaster.com/article/5583), [4](https://bbs.robomaster.com/article/5689)</sub>

**What are the limits for aiming lasers and laser distance sensors?**  
2019 rules: any spot shape, but the circle around the spot had to be under 9 mm on a wall 1 m away; a limit of 35 mW for red lasers was also cited. Engineers could not carry a laser sight. A laser distance sensor with a small lens of about 2 x 1 cm was allowed. Check the current values, and make sure the laser can be switched on at inspection. <sub>staff; 2017 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/6228), [2](https://bbs.robomaster.com/article/5563), [3](https://bbs.robomaster.com/article/5177), [4](https://bbs.robomaster.com/article/3256)</sub>

**Why does our hero do less damage than expected at the 12 m/s limit?**  
Armor may read 42 mm hits as 17 mm hits. In one team's 2026 season tests on a spinning, moving target, hits read as small were often several times as many as those read as large. Another team calculated that direct fire at 12 m/s cannot reach the nominal 10 m/s trigger threshold on the base plate tilted at 67.5 degrees. Test on a spinning target before you choose a close-combat hero. <sub>2025 to 2026 · threads [1](https://bbs.robomaster.com/article/1883258), [2](https://bbs.robomaster.com/article/814762)</sub>

## Power and wireless

**Can the gimbal or the onboard computer run from its own separate battery?**  
No. Teams answered that all power on the robot has to pass through the referee system, including the gimbal and the computer. This is from the 2015 season, so check the current manual for exceptions. A self-made holder for the official battery is a different matter: one team read the 2026 season rules as setting no limit on it, but staff did not confirm this. <sub>2015 to 2025 · threads [1](https://bbs.robomaster.com/article/1316386), [2](https://bbs.robomaster.com/article/680), [3](https://bbs.robomaster.com/article/735)</sub>

**What counts as chassis power? Do ducted fans or extra wheels count?**  
Everything that moves the robot horizontally counts, wherever it is mounted. Staff confirmed in 2019 that this includes ducted fans, and extra tracks or wheels used only to cross a gap. Put them in the chassis power budget. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5807), [2](https://bbs.robomaster.com/article/5582), [3](https://bbs.robomaster.com/article/5519)</sub>

**How does the chassis power buffer drain, and does it refill?**  
It drops by the excess power times the time, and it refills after partial or full use. 2018 values: 60 J buffer and a 100 ms check period, so 100 W over the limit costs 10 J per period. This is why a robot that breaks free can accelerate hard for a moment without a penalty. Take today's values from the current manual. <sub>2018 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/6486), [2](https://bbs.robomaster.com/article/4556)</sub>

**Can we use Bluetooth, Wi-Fi, infrared or an extra video link on the robot?**  
Plan on no. Staff refused Bluetooth and any own robot-to-robot link in 2019, and the 2020 rules banned all wireless devices except the remote control and the referee modules. One 2018 reply did allow a team's own Wi-Fi. Use wires on the robot and the referee system's robot-to-robot messages between robots; in 2019 staff also allowed these for commands to the sentry. <sub>staff; 2016 to 2020 · threads [1](https://bbs.robomaster.com/article/7374), [2](https://bbs.robomaster.com/article/6124), [3](https://bbs.robomaster.com/article/5835), [4](https://bbs.robomaster.com/article/5215)</sub>

## Appearance

**Which colors may we use on the robot?**  
Avoid red and blue on the shell, because they are the team colors. 2019 rules (engineer and drone were exempt from the painting rules): mostly dark base, one scheme for the whole team, and at most two colors besides black and bare metal. The hero's gimbal is part of the check. Staff accepted yellow fiberglass plate and red friction wheels. Do not recolor parts supplied by RoboMaster, such as wheels and armor. <sub>staff; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/5918), [2](https://bbs.robomaster.com/article/6023), [3](https://bbs.robomaster.com/article/5447), [4](https://bbs.robomaster.com/article/4711)</sub>

**Why do shells fail the appearance check, and are status LEDs allowed?**  
Glossy surfaces reflect the referee system lights and disturb vision; the 2019 limit was 15 Gs on a gloss meter. Fix it with matte spray or matte stickers. Corrugated cardboard failed even when fully covered, as did white foam board, bubble wrap and plastic bottles. Cover and tidy the wiring. Keep status LEDs dim or hidden, because clearly visible light sources were not allowed. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/6028), [2](https://bbs.robomaster.com/article/5753), [3](https://bbs.robomaster.com/article/5447)</sub>

**How may we show school and sponsor logos?**  
School logo: original colors on a white background, or a reversed white version, as a sticker that meets the gloss limit (2019). An engraved logo must be clearly visible. Sponsors: at most two ad spaces per robot, each up to 100 x 100 mm, with any number of sponsors inside a space (2020). In 2019 sponsor logos had to be white on black. Check the current limits. <sub>staff; 2019 to 2020; older gear · threads [1](https://bbs.robomaster.com/article/6782), [2](https://bbs.robomaster.com/article/6034), [3](https://bbs.robomaster.com/article/5745), [4](https://bbs.robomaster.com/article/5447)</sub>

## During the match

**Why does our shooter have no power after we loaded projectiles?**  
Exchange coins for projectile allowance as well; loading alone is not enough. In a 2023 RMUC regional an infantry robot had loaded projectiles but had no allowance, so its shooter stayed unpowered. Officials ruled this normal and kept the result. Make the exchange a fixed step in the operator's resupply routine. <sub>staff; 2023 · thread [1](https://bbs.robomaster.com/article/9356)</sub>

**How do we avoid a serious penalty for locking onto an enemy robot?**  
Release the drive key before contact and back away at once if the robots lock. In a 2023 national-stage ruling the operator kept holding W without slowing, and the hit lifted the enemy sentry's chassis and locked the two robots together. The organizers used first-person video and recorded key presses as evidence. <sub>staff; 2023 · thread [1](https://bbs.robomaster.com/article/9391)</sub>
