# Motors and ESCs: common problems

Covers M3508/C620, M2006/C610, GM6020 and Snail motors: control, feedback, setup software, faults and mounting. First check for 24 V at the ESC input, sound cables and motor feedback arriving over CAN.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [No motion over CAN](#no-motion-over-can) · [Runaway and PID](#runaway-and-pid) · [Reading feedback](#reading-feedback) · [RoboMaster Assistant](#robomaster-assistant) · [PWM and friction wheels](#pwm-and-friction-wheels) · [Faults and heat](#faults-and-heat) · [Mounting and gearbox](#mounting-and-gearbox) · [Other motors](#other-motors)

## No motion over CAN

**The motor does not turn over CAN. What do I check first?**  
Check the wiring and 24 V at the input, then the bit rate: the C620 runs at 1 Mbps. Look in the debugger for motor feedback. Then compare the ID and frame format with the ESC manual; DJI staff said most returned "faulty" units were really a wrong message format. A custom board also needs a CAN transceiver, not just a microcontroller. <sub>staff; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/4888), [2](https://bbs.robomaster.com/article/4893), [3](https://bbs.robomaster.com/article/4927), [4](https://bbs.robomaster.com/article/9025)</sub>

**Feedback arrives, but the motor ignores my commands or only hums. Why?**  
Send the command periodically: forum replies say that the ESC stops the motor when no packet arrives for a certain time. Do not rely on this as a [safe stop](#pwm-and-friction-wheels). Check the return value of your send function, since the transmit mailboxes may be full. Look for a duplicate ID on the bus. Then try a larger value: one M3508 only turned above about 1000. The C620 range is -16384 to +16384 (-20 A to +20 A). <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/9175), [2](https://bbs.robomaster.com/article/8946), [3](https://bbs.robomaster.com/article/3959), [4](https://bbs.robomaster.com/article/4000)</sub>

**Which CAN frame controls which GM6020 ID?**  
Frame 0x1FF controls IDs 1 to 4 and frame 0x2FF controls IDs 5 to 7. Set the ID with the DIP switch on the motor. ID 0 is not a normal address: it starts the calibration routine. These two frames carry voltage commands (-25000 to 25000). Current commands use 0x1FE and 0x2FE; they need firmware 1.0.11.2 or later and the current loop switched on in RoboMaster Assistant 2.7 or later ([manual notes](../../notes/pdfs/parts/dji-robomaster-gm6020-brushless-motor-user-manual-v1-4-october-2023.md)). <sub>2019 to 2022 · threads [1](https://bbs.robomaster.com/article/5971), [2](https://bbs.robomaster.com/article/7693), [3](https://bbs.robomaster.com/article/6095), [4](https://bbs.robomaster.com/article/9025)</sub>

**A CAN motor suddenly loses all force and works again after a power cycle. Why?**  
Look for two devices with the same CAN ID and for wrong bus termination. Then check for a loose cable, ESC over-current or over-temperature protection, and a crashed program that stopped sending. If an M3508 fails only at the first power-on, power the controller board before the motors and check the common ground; that order cured it for one team. <sub>2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7379), [2](https://bbs.robomaster.com/article/4017)</sub>

**One chassis motor spins wildly while another does not turn. Is it the code?**  
Check the code that sorts CAN feedback by motor ID. In one case wrong ID filtering overflowed the motor array, so one motor ran away and another stood still. Keep the index calculated from the CAN ID inside the array. If one motor runs away as soon as its wheel is touched, try another encoder cable: bad feedback can cause this, though that fix was not confirmed. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/7367), [2](https://bbs.robomaster.com/article/4399)</sub>

## Runaway and PID

**Why does an M3508 accelerate to full speed when I send a small constant value?**  
The C620 command sets current, which means torque, not speed. With little load, any constant value accelerates the motor to its top speed. Run a PID on the speed feedback in your own code and send its output as the current command. If it still runs away with a low Kp, look for a program error such as a changed data type. <sub>tested, staff; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/5286), [2](https://bbs.robomaster.com/article/5285), [3](https://bbs.robomaster.com/article/4355), [4](https://bbs.robomaster.com/article/8186)</sub>

**Why does the same command value act differently on a GM6020 and an M3508?**  
M3508 and M2006 ESCs take a current value. The GM6020 takes a voltage on 0x1FF and 0x2FF, or a current on 0x1FE and 0x2FE (-16384 to 16384 = -3 to 3 A), so tune each mode separately. A steady orange light means that the motor is in current mode but receives voltage commands ([manual notes](../../notes/pdfs/parts/dji-robomaster-gm6020-brushless-motor-user-manual-v1-4-october-2023.md)). <sub>2022 · thread [1](https://bbs.robomaster.com/article/9025)</sub>

**The gimbal motor spins a full turn or runs off when I use its encoder angle for position PID. Why?**  
Handle the zero crossing. The encoder reads 0 to 8191 and then wraps, so the PID sees a huge false error. If two readings differ by more than 4096, add or subtract one turn. Run the PID on turns x 8192 + raw angle. You can also mount the motor so that its travel, limited by hard stops, never crosses the wrap point. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/5559), [2](https://bbs.robomaster.com/article/5593), [3](https://bbs.robomaster.com/article/5568), [4](https://bbs.robomaster.com/article/8183)</sub>

**A gimbal axis oscillates at high Kp but is weak at low Kp. What should I change?**  
Use a cascaded loop, position outside and speed inside; a position loop alone is either soft or shaky. Balance the axis and check for loose parts before tuning. Start with P only on the speed loop. If the axis runs off in one direction as P rises, the feedback sign is probably reversed: flip the sign of the gyro value and test again. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6080), [2](https://bbs.robomaster.com/article/4056)</sub>

**Why does a GM6020 shake or make a loud noise under CAN control?**  
Check whether two functions send frames with the same CAN ID on one bus: they overwrite each other and the command jumps. Send each ID from one place only. If the noise appears only at high Kp, test the motor without load and add a low-pass filter to the controller output. One user still had noise with separate IDs, so other causes exist. <sub>2019 to 2020 · threads [1](https://bbs.robomaster.com/article/7820), [2](https://bbs.robomaster.com/article/5735)</sub>

**GM6020 speed feedback is noisy and the loop stutters at low speed. What helps?**  
Use a gyro or IMU for the speed loop, or differentiate the CAN angle yourself and filter it. The reported speed comes in whole rpm, which is too coarse at low speed; one user saw swings of about 5 rpm at any gain. Converting rpm to rev/s does not help, because it only scales the gains. If the loop does not respond at all, try a very different Kp. <sub>2019 to 2023 · threads [1](https://bbs.robomaster.com/article/6314), [2](https://bbs.robomaster.com/article/7688)</sub>

## Reading feedback

**C620 current feedback jumps between small values and about 65000. What is wrong?**  
Cast the value to int16_t. It is a signed 16-bit number, high byte in byte 4 and low byte in byte 5, and small negative currents read as unsigned show up near 65535. Commands are signed too: keep them in an int16 variable, make it negative for reverse, then split it into high and low bytes. <sub>tested; 2018 to 2020 · threads [1](https://bbs.robomaster.com/article/4701), [2](https://bbs.robomaster.com/article/4367), [3](https://bbs.robomaster.com/article/4710)</sub>

**How do I convert C620 current feedback to amps, and why does it jump at light load?**  
Use 16384 = 20 A; the sign gives the direction. The division by -5 in old example code is only scaling and has no special meaning. At light load the real current is so small that noise dominates. Check your parsing first, then read the value again with a real load on the motor. <sub>staff; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/5000), [2](https://bbs.robomaster.com/article/8643), [3](https://bbs.robomaster.com/article/5285), [4](https://bbs.robomaster.com/article/5286)</sub>

**Why do speed and angle feedback not match the output shaft?**  
The feedback comes from the rotor, before the gearbox. Divide by about 19 for the M3508 and by 36 for the M2006. For the output angle, count encoder turns first, add the current angle, then divide by the ratio. The motor sends only the angle within one turn; total_angle in the example code is calculated in your firmware. <sub>2018 · threads [1](https://bbs.robomaster.com/article/4355), [2](https://bbs.robomaster.com/article/5170), [3](https://bbs.robomaster.com/article/4130), [4](https://bbs.robomaster.com/article/5242)</sub>

**An M3508 goes to a different angle after every power-up. How do I get a repeatable position?**  
This is normal: the encoder does not give an absolute output position. Drive to a hard stop at each start and set zero there, or add an absolute encoder on the output. Example code stores the first encoder reading as an offset, which gives only the movement since power-on. <sub>2017 to 2022 · threads [1](https://bbs.robomaster.com/article/8951), [2](https://bbs.robomaster.com/article/4721), [3](https://bbs.robomaster.com/article/3120)</sub>

## RoboMaster Assistant

**Do I need the DJI updater to set up a C620 or GM6020 from a PC?**  
No, a USB-to-TTL serial adapter is enough. FT232 is the safest chip. Reports on CP2102 and CH340 conflict: each worked for some users and failed for others. If connecting fails, try another adapter chip first. Avoid the serial ports built into some debug probes. <sub>tested, staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/380085), [2](https://bbs.robomaster.com/article/7261), [3](https://bbs.robomaster.com/article/8942), [4](https://bbs.robomaster.com/article/3790)</sub>

**RoboMaster Assistant finds no ESC, or all options are grey. What order works?**  
Run it as administrator and unplug other serial devices. Connect ESC and adapter to the PC with the ESC unpowered, open the software, wait for the mode screen, power the ESC, replug the adapter and wait about 10 s. USB alone does not power the ESC. C620 cable: black to GND, gray to adapter RX, white to adapter TX. If that fails, swap RX and TX. <sub>tested, staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/8850), [2](https://bbs.robomaster.com/article/3790), [3](https://bbs.robomaster.com/article/811236), [4](https://bbs.robomaster.com/article/6423)</sub>

**How can I test a motor without writing code?**  
The setup software can turn a C620 or GM6020 and plot GM6020 curves, but not a C610. For M3508, M2006 and GM6020, Jilin University offers a tool for the type C board: gitee.com/tarsgo-embedded/motor-controller. It drives four motors on each CAN bus with torque, speed or angle control. For a C610 without a board, use a USB-to-CAN adapter. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/8781), [2](https://bbs.robomaster.com/article/32356), [3](https://bbs.robomaster.com/article/5702)</sub>

**How do I connect E1200, E2000 or other E-series propulsion ESCs to DJI ESC Assistant?**  
Use a USB-to-RS485 adapter, or USB-to-TTL plus a TTL-to-RS485 module, on the ESC update cable. The USB chip must be FTDI, for example FT232. On E1200 and E2000, do not tie the empty pin of the update port to GND: signal and power ground are isolated and the ESC may report errors. The original DJI updater is discontinued. <sub>staff; 2024 to 2025 · threads [1](https://bbs.robomaster.com/article/43567), [2](https://bbs.robomaster.com/article/380085)</sub>

## PWM and friction wheels

**A C620 on PWM blinks orange three times per second and does not spin. Why?**  
The ESC must see its start value first. In one-way mode send 1000 us at 50 Hz, then raise the pulse; the range is about 5% to 10% duty. In two-way mode start at 1500 us. To calibrate the range, send the maximum pulse first, then the minimum within 3 s. Check the real signal with an oscilloscope. CAN control avoids all this. <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/3791), [2](https://bbs.robomaster.com/article/3785), [3](https://bbs.robomaster.com/article/8725), [4](https://bbs.robomaster.com/article/9030)</sub>

**How do I make a C620 run in both directions on PWM?**  
Set two-way mode in RoboMaster Assistant through a USB-to-TTL adapter; throttle calibration does not change the mode. Then start at 1500 us. If it still reports "PWM not at minimum", calibrate the ESC, or lower the pulse in small steps: one unit armed at about 1466 us. Keep the motor unloaded and secured, as it may start suddenly. <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/3791), [2](https://bbs.robomaster.com/article/4446), [3](https://bbs.robomaster.com/article/4047), [4](https://bbs.robomaster.com/article/8942)</sub>

**Can I stop an M3508 by cutting the PWM signal, or use PWM and CAN together?**  
No to both. One user saw the motor run at top speed for more than 6 s after the PWM signal was cut, so plan a separate safe stop. The C620 accepts either PWM or CAN, not both at once. On CAN, forum replies say that the ESC stops when commands stop arriving, but [one 2027 project](https://github.com/CoffeeCat0667/RoboMaster2027_Michael) warns that a C620 may keep its last current, and our [manual notes](../../notes/pdfs/parts/dji-robomaster-c620-brushless-esc-user-guide-v1-0-november-2025.md) list no timeout. Test it with the wheels lifted and fit a physical power cut (see [Firmware structure](../firmware-architecture.md#make-every-failure-stop-the-robot)). <sub>staff; 2017 to 2021 · threads [1](https://bbs.robomaster.com/article/3791), [2](https://bbs.robomaster.com/article/3466), [3](https://bbs.robomaster.com/article/3959)</sub>

**A friction wheel ESC only beeps and does not spin. What should I check?**  
Put an oscilloscope on the signal pin and read frequency and duty cycle. Wrong timer polarity turns 10% into 90%. Make sure the timer and GPIO init functions are really called. Hold minimum throttle (about 1 ms) at power-up before you raise it. Also check the supply voltage: too high a voltage caused the beeping in one case. <sub>tested; 2016 to 2020 · threads [1](https://bbs.robomaster.com/article/3006), [2](https://bbs.robomaster.com/article/2313), [3](https://bbs.robomaster.com/article/2037), [4](https://bbs.robomaster.com/article/7397)</sub>

**A Snail motor with a C615 ESC initializes but does not spin. What signal does it need?**  
Supply 12 V through a converter module. Keep the PWM rate at or below 500 Hz; the C615 manual gives a range of 400 to 2200 us. Send minimum throttle first. To calibrate, move the pulse quickly from 1 ms to 2 ms at power-on. One team got motion at 500 Hz only after it set 50% duty at timer start and then went higher. Users found no speed feedback from this ESC. <sub>tested, staff; 2019 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/6773), [2](https://bbs.robomaster.com/article/5648)</sub>

**Snail C615 or 430R friction wheels fault or spin backward after the robot revives. Why?**  
Return the PWM to its initial value whenever the robot dies or revives. If the throttle is still high when the ESC gets power again, it reports an error and may start calibration or quick reversing. Also disable quick reversing in the setup software. The PWM reset applies to any hobby ESC on friction wheels. <sub>2020; older gear · thread [1](https://bbs.robomaster.com/article/7588)</sub>

**RoboMaster Assistant does not detect a Snail C615 ESC. What works?**  
Use an FT232 or CP2102 adapter; CH340 mostly fails here. Unplug every serial device, restart the PC and open the software. Wire the ESC to the adapter and power the ESC, which makes the motor beep. Then plug the adapter into the PC: the beeping stops and the settings page opens. If not, restart and repeat. <sub>2020 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/7588), [2](https://bbs.robomaster.com/article/7646), [3](https://bbs.robomaster.com/article/6886), [4](https://bbs.robomaster.com/article/6873)</sub>

## Faults and heat

**A C620 flashes red for "phase wires not connected", but the wires look fine. Why?**  
Swap the 7-pin data cable first; a bad one caused this for another team. Then check that the GH connector is tight, open the ESC and look for wires broken off their pads, and try another C620. If the fault stays, suspect the M3508 itself, most likely its magnetic encoder, and send it for repair. <sub>2021 to 2023 · threads [1](https://bbs.robomaster.com/article/9516), [2](https://bbs.robomaster.com/article/8019)</sub>

**A GM6020 is dead or jerks. How do I tell whether the motor or its ESC has failed?**  
If the LED is off with a good 24 V supply, staff treat the motor as dead: under warranty, do not open it, contact after-sales. If it jerks without CAN feedback, drive it with PWM; smooth running points to the CAN circuit. Out of warranty, separate the phase wires: no continuity from winding to housing points to the ESC. <sub>staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/6052), [2](https://bbs.robomaster.com/article/5663), [3](https://bbs.robomaster.com/article/9633)</sub>

**What burns out M3508, C620 and GM6020 units, and how do we avoid it?**  
Main causes are high voltage, overload and worn cables. Keep the C620 supply under 26 V. One GM6020 power terminal is connected to its housing, so a worn wire touching the frame can short it: protect cables from edges and check insulation with a multimeter before power-up. If a motor smells burnt or an ESC input is shorted, do not power it again. <sub>tested, staff; 2018 to 2023 · threads [1](https://bbs.robomaster.com/article/9516), [2](https://bbs.robomaster.com/article/5017), [3](https://bbs.robomaster.com/article/5743), [4](https://bbs.robomaster.com/article/5846)</sub>

**The GM6020 on the pitch axis gets very hot or strains. What can I do?**  
Balance the axis so that it stays level with power off; otherwise the motor holds the load all the time. If the center of mass cannot move, add a GM6020 heat sink. If it starts suddenly with code that used to work, try a fully charged battery: a weak one caused this in one case. Then look for mechanical play and review the PID. <sub>tested; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8318), [2](https://bbs.robomaster.com/article/8027), [3](https://bbs.robomaster.com/article/3282), [4](https://bbs.robomaster.com/article/5823)</sub>

**Can I open a GM6020 and use it again?**  
Open only the rear cover: three star-head screws, one hidden under sealant. Lift it carefully because of the wires. Do not take out the magnet ring: it gives the rotor position, and once it has moved the motor locks at one angle and gets very hot until it is recalibrated. No thread confirms that the ID 0 calibration routine cures this; the advice is to send the motor to DJI. <sub>tested, staff; 2022 to 2024 · threads [1](https://bbs.robomaster.com/article/8932), [2](https://bbs.robomaster.com/article/8954), [3](https://bbs.robomaster.com/article/6052), [4](https://bbs.robomaster.com/article/5743)</sub>

**A C620 cuts out now and then, or restarts over and over with a blue light. Can it be saved?**  
Send it to DJI after-sales; staff gave no home fix. In the reported case the ESC first cut out now and then, and later died. Treat such cut-outs as an early warning and swap the ESC before a match. <sub>staff; 2019 · thread [1](https://bbs.robomaster.com/article/6218)</sub>

## Mounting and gearbox

**Why do the M3 holes on a GM6020 strip, and how should I mount a gimbal on it?**  
Use 4 mm of thread engagement; the holes are 4.2 mm deep. Tighten to 0.3-0.5 N·m with medium threadlocker. Longer screws can push through and ruin a coil. Staff accept 1-2 kg of axial load without large shocks. For a gimbal over about 2 kg with its center of gravity above about 200 mm, let a separate bearing carry the load. <sub>tested, staff; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6157), [2](https://bbs.robomaster.com/article/5846), [3](https://bbs.robomaster.com/article/5001), [4](https://bbs.robomaster.com/article/5758)</sub>

**The M3 holes on my GM6020 are already stripped. How do I save the motor?**  
Re-tap them to M4 with a flat-bottom tap; several teams have done this. The holes reach the rotor, so keep chips out and do not scratch the coils. Taking the motor apart keeps chips away but risks the magnet ring. Or leave the holes alone and clamp the outside of the rotor shell, without crushing it. <sub>tested, staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/6157), [2](https://bbs.robomaster.com/article/6657), [3](https://bbs.robomaster.com/article/8369), [4](https://bbs.robomaster.com/article/5758)</sub>

**An M3508 gearbox is noisy, stiff or jerky. How do I service it?**  
Check the grease after 3 months of use or storage. Wipe out all the old grease, including the ring gear. Factory amounts are about 1.4 g on the high-speed stage and 1.2 g on the low-speed stage; MOLYKOTE YM-103 is the listed alternative. Check that no planet carrier pins stick out, and that the hub screw does not pull hard on the shaft. <sub>staff; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/5261), [2](https://bbs.robomaster.com/article/6172), [3](https://bbs.robomaster.com/article/9160)</sub>

**How do I remove the M3508 gearbox or pinion, or change the gear ratio?**  
To change the ratio, replace the whole gearbox; finished 1:15.7 units are sold, and so is the M3508 without gearbox. Undo the four long M3 screws and take the gearbox off in one piece. Screws that are too long for your new part can damage the motor inside. The pinion is a tight press fit: mask the motor against chips, cut slots in the gear and use a small puller. <sub>tested; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/7940), [2](https://bbs.robomaster.com/article/382676), [3](https://bbs.robomaster.com/article/7493), [4](https://bbs.robomaster.com/article/6320)</sub>

**A screw broke off inside the M3508 output shaft. How do I get it out?**  
Try a broken-screw extractor first. Or weld a small steel rod to the stub and turn it out. Drilling with a slightly smaller carbide tool also works, but it is slow and can damage the thread. To avoid a repeat, make the coupling a close fit so that it carries the load instead of the screws. <sub>tested; 2019 · thread [1](https://bbs.robomaster.com/article/6102)</sub>

## Other motors

**An LK MF9025 burns out at power-on or trips when reversing. What should I check?**  
On some V1 motors the 24 V to 9 V supply chip (MP2459) burns at power-on; it can be replaced. Add a soft-start and overvoltage protection board before the motor. If a V2 trips on reversal with such a board, it may be back-EMF protection: check the brake settings in the motor's PC software and compare your board with the open-source design. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/9008)</sub>

**A Unitree A1 motor jerks each time it receives a packet. How do I fix it?**  
Set the ModifyBit field in the command packet to 0xFF; the author reports that this solves it. The Unitree GO-M8010 can show a similar problem, but its protocol is different and no fix was posted. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/9006)</sub>

**How do I close a speed loop on an old RM6623 gimbal motor?**  
The RM6623 reports angle and torque current, but no speed. Use the angular rate from a gyro on the moving part, or divide the change in encoder angle by the sample time after handling the 0/8191 wrap. The gyro is better, because differenced angles are coarse and noisy. The ESC already closes the current loop. <sub>2017 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/3991), [2](https://bbs.robomaster.com/article/4429), [3](https://bbs.robomaster.com/article/2949), [4](https://bbs.robomaster.com/article/5559)</sub>
