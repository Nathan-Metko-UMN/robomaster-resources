# Remote control: common problems

Covers the DT7 remote, DR16 receiver, video-link control, and keyboard and mouse data. If received data looks wrong, first check for a hardware inverter between the DR16 DBUS pin and the UART.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Choosing a remote](#choosing-a-remote) · [No data from the receiver](#no-data-from-the-receiver) · [Wrong or jumping values](#wrong-or-jumping-values) · [DBUS frame format](#dbus-frame-format) · [Keyboard and mouse](#keyboard-and-mouse) · [PC connection and firmware](#pc-connection-and-firmware) · [Repair and protection](#repair-and-protection) · [Drones](#drones)

## Choosing a remote

**Can we still rely on a DT7 remote and DR16 receiver?**  
Plan to replace them. The DT7/DR16 was discontinued in January 2016, DJI ended support and repairs on 1 March 2022, and the organizers stopped accepting DR16 flashing requests on 12 September 2026. The author of a maintenance manual says even a well-kept, well-mounted set is not stable enough for current matches. <sub>2026; older gear · thread [1](https://bbs.robomaster.com/article/9629)</sub>

**What can replace the DT7/DR16, and is there example code?**  
Use the receiver side of the newer referee system video link, which can also work as a remote control. One team shared parsing code with CRC checking on the forum (VT13_rc_ctrl.zip). They call it reference code and a backup option, so test it on your own robot first. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714483)</sub>

**What is a cheap substitute remote for practice driving?**  
One team used an ESP32-C3 mini that reads an Xbox-type gamepad over BLE and outputs DBUS data, for under 100 yuan. Connect only the ESP32 TX pin to the DBUS input of the type A board, through one transistor inverter, because that input already inverts the signal. It has no video link. Use it for practice only and check which remote inspection requires. <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/814346)</sub>

**How can we test DBUS decoding without a DT7 remote?**  
Send 18-byte DT7/DR16 frames from a PC through a USB-to-TTL adapter and a transistor inverter into the board's DBUS input. Copy the inverter from the type A board schematic. Forum thread 9542 has a PyQt5 and pyserial program that sends single frames; one user could not open the serial port with it, and no fix was posted. <sub>2017 to 2023; older gear · threads [1](https://bbs.robomaster.com/article/9542), [2](https://bbs.robomaster.com/article/2310)</sub>

**How can we develop video-link keyboard and mouse control without a spare video link module?**  
Simulate its serial output. One team wrote a Python/pygame program in 2021 that reads keyboard and mouse and sends the same frames to a COM port. Link the PC to the robot with a USB-to-TTL adapter or a pair of wireless serial modules. The scroll wheel field stays empty, mouse scaling may differ, and it was not tested on a robot. Check the frame format against the current protocol. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8437)</sub>

## No data from the receiver

**DR16 data looks like garbage or does not match the protocol document. What is wrong?**  
Put a hardware inverter between the DR16 DBUS pin and the UART RX pin or USB-to-TTL adapter. DBUS is inverted compared with a normal UART. Official boards have the inverter on their DBUS port; for a bare STM32, copy that single-transistor circuit. Flipping bytes in software did not work for one user. The DR16 has VCC, GND and DBUS pins and runs on 4-8.4 V. <sub>tested; 2015 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/9002), [2](https://bbs.robomaster.com/article/7959), [3](https://bbs.robomaster.com/article/5452), [4](https://bbs.robomaster.com/article/2310)</sub>

**How do I pair a DR16 with a DT7, and what if pairing fails?**  
Power both, then press the button in the small hole beside the DR16 LED with a thin tool. One source says a brief press, another says hold it for a few seconds. If pairing fails, or the link is lost even after a firmware update, swap in a known good receiver, then a known good remote. In several cases the receiver was at fault, including newly unpacked ones. <sub>tested; 2017 to 2020; older gear · threads [1](https://bbs.robomaster.com/article/7281), [2](https://bbs.robomaster.com/article/5452), [3](https://bbs.robomaster.com/article/2928), [4](https://bbs.robomaster.com/article/3523)</sub>

**The STM32 gets no DR16 data, or the buffer never changes when I move a switch. What do I check?**  
Check in this order: 1) the receiver is paired; 2) the signal is inverted before the UART pin; 3) the UART is set to 100 kbit/s, 8 data bits, even parity; 4) the receive interrupt is entered and the raw buffer changes when you flip a switch. If another DR16 works on the same board and code, the first receiver is faulty. <sub>2015 to 2020; older gear · threads [1](https://bbs.robomaster.com/article/7729), [2](https://bbs.robomaster.com/article/2852), [3](https://bbs.robomaster.com/article/345), [4](https://bbs.robomaster.com/article/466)</sub>

## Wrong or jumping values

**Channel values jump, or all data is scrambled after an STM32 reset. How do I fix it?**  
The frame is misaligned. DR16 frames have no header, so a reset mid-frame shifts every later DMA block. Enable only the UART receive interrupt first. On the first byte, reset the UART and wait 3 ms, which lands in the gap between frames. Then set up the UART again and start DMA with length 18. Do not search for start or end bytes: the same values occur inside the data. <sub>tested; 2015 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/2038), [2](https://bbs.robomaster.com/article/4008), [3](https://bbs.robomaster.com/article/224)</sub>

**What is the most reliable way to receive DR16 frames on an STM32?**  
Use UART with DMA plus the IDLE-line interrupt. In the handler: check and clear the IDLE flag (read SR, then DR), clear the DMA transfer-complete flag, stop DMA, work out the length, then decode. Discard any frame that is not exactly 18 bytes; teams have seen 17 and 20. The DR16 sends one frame about every 14 ms. IDLE reception was also the advice for a program that hung unless the remote was on first. <sub>2017 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/7970), [2](https://bbs.robomaster.com/article/6408), [3](https://bbs.robomaster.com/article/5452), [4](https://bbs.robomaster.com/article/3056)</sub>

**Decoded values jump on a third-party STM32 board although the sticks are still. Why?**  
Set the crystal frequency in the firmware library to match your board. The official DT7/DR16 sample code assumes 25 MHz, but many third-party boards have an 8 MHz crystal, so the UART baud rate is wrong. With the clock corrected, users report stable values on F1 and F4 chips. <sub>tested; 2015; older gear · thread [1](https://bbs.robomaster.com/article/151)</sub>

**DT7 sticks do not read 1024 at centre, or do not reach 364 and 1684. What should I do?**  
Calibrate the DT7 in the PC software; new remotes need this too. A yellow light was corrupted calibration data in one case, also fixed by recalibrating. If values are still off, check that the UART uses even parity, that the signal is inverted, and that the remote runs RoboMaster firmware, not the standard version. <sub>tested; 2015 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/9002), [2](https://bbs.robomaster.com/article/7969), [3](https://bbs.robomaster.com/article/5371), [4](https://bbs.robomaster.com/article/4639)</sub>

**The robot keeps the last command after the remote is switched off. How do I detect a lost remote?**  
Add an offline check. Increment a counter in a periodic timer and reset it to 0 each time a frame arrives. When it passes your threshold, treat the remote as offline and clear all remote data. Your variables just keep the last frame. The DT7 switches only ever read 1, 2 or 3, so there is no 'off' value to test for. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7729)</sub>

## DBUS frame format

**What is in the 18-byte DT7/DR16 frame?**  
Bytes 0-5: four 11-bit channels, then two 2-bit switches, low byte first. Then mouse x, y, z (int16 each), left and right mouse buttons (1 byte each, 1 = pressed), a 16-bit key field, and the thumbwheel in bytes 16-17. Channels: 364 to 1684, centre 1024. Switches: 1 = up, 3 = middle, 2 = down. At rest, bytes 6-15 are 0x00; bytes 16-17 are 0x00 on firmware without the wheel and read 1024 with it. <sub>tested; 2015 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/5698), [2](https://bbs.robomaster.com/article/2038), [3](https://bbs.robomaster.com/article/2309), [4](https://bbs.robomaster.com/article/596)</sub>

**Which known DR16 frames can I use to test my decoder?**  
Sticks centred: 00 04 20 00 01 D8, then twelve 00 bytes; all channels = 1024. Right stick fully up: 00 A4 34 00 01 D8, then twelve 00 bytes; ch0 = 1024, ch1 = 1684, ch2 = 1024, ch3 = 1024. In both, one switch reads 3 and the other 1, with mouse and keys at 0. With sticks centred, the sixth byte (buf[5]) is F8 for both switches in the middle and 58 for both up. These 2015-2016 DT7 frames hold no wheel data. <sub>tested; 2015 to 2016; older gear · threads [1](https://bbs.robomaster.com/article/2310), [2](https://bbs.robomaster.com/article/1962), [3](https://bbs.robomaster.com/article/596)</sub>

**The DT7 switches S1 and S2 seem to be swapped. Which mapping is right?**  
Flip each switch and watch the values, because sources disagree on the names. A 2015 correction to the DT7/DR16 sample code gives left switch = (buf[5] >> 4) & 0x03 and right switch = (buf[5] >> 6) & 0x03. That post calls the left one s1; another team found S1 on the right. <sub>2015; older gear · threads [1](https://bbs.robomaster.com/article/769), [2](https://bbs.robomaster.com/article/413)</sub>

**How do I read the thumbwheel at the top left of the DT7?**  
Use wheel = (pData[16] | (pData[17] << 8)) & 0x07FF, then subtract 1024 to get -660 to 660. The DT7 needs ground firmware 3.0.3.7; older versions send no wheel data. Keep the DMA length at 18, because 19 bytes made the data jump. If the wheel reads wrong at power-on, calibrate the remote. Users found this by experiment, not in the official protocol. <sub>tested; 2015 to 2020; older gear · threads [1](https://bbs.robomaster.com/article/5371), [2](https://bbs.robomaster.com/article/5698), [3](https://bbs.robomaster.com/article/5334), [4](https://bbs.robomaster.com/article/5342)</sub>

## Keyboard and mouse

**Keyboard and mouse do not move the robot through the DT7. What do I check?**  
1) Drive with the sticks to prove the DT7/DR16 link. 2) Try another USB data cable and check Device Manager for the DJI virtual port. 3) Plug in the remote before you open the RoboMaster client, and check its control indicator. 4) Check that the remote has RoboMaster firmware. 5) Check that your code decodes the mouse and key fields and is in keyboard mode, often set by the right switch. <sub>tested; 2015 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/4052), [2](https://bbs.robomaster.com/article/3304), [3](https://bbs.robomaster.com/article/3221), [4](https://bbs.robomaster.com/article/3222)</sub>

**How do keyboard and mouse commands get from the operator PC to the robot?**  
There are two routes. Video link: the module on the robot outputs the data over serial in the referee system frame format, with its own command ID; see the referee serial protocol manual. DT7/DR16 (discontinued): connect the remote to the PC by USB, and the data arrives in the receiver's 18-byte frame. The DT7 route needs no referee system, server or network. <sub>2017 to 2025 · threads [1](https://bbs.robomaster.com/article/389098), [2](https://bbs.robomaster.com/article/9633), [3](https://bbs.robomaster.com/article/3651)</sub>

**Which keys can the robot read, and how do I handle a held key?**  
Only the 16 keys in the remote control protocol, one bit each in a 16-bit field. Bits 0-7 are W, S, A, D, Shift, Ctrl, Q, E. Read that field, not the key text in the client window, which repeats because of Windows auto-repeat. For a toggle, count once per press, not once per received frame, and use the count modulo 2. <sub>2015 to 2020 · threads [1](https://bbs.robomaster.com/article/7706), [2](https://bbs.robomaster.com/article/4482), [3](https://bbs.robomaster.com/article/2309), [4](https://bbs.robomaster.com/article/644)</sub>

**Mouse values do not behave like a cursor position, or jump between extremes. Why?**  
Treat them as speed, not position or gimbal angle. Values are signed 16-bit with 0 at rest, so a wrong data type in the decoder is the main suspect when you only see minimum and maximum. On the DT7/DR16, one team saw only about +/-300 at normal mouse speed and advises clamping there. If fast movement reads too small, lower the mouse DPI and update the client. <sub>2015 to 2018 · threads [1](https://bbs.robomaster.com/article/4479), [2](https://bbs.robomaster.com/article/2309), [3](https://bbs.robomaster.com/article/667), [4](https://bbs.robomaster.com/article/589)</sub>

**The mouse Z axis or scroll wheel always reads 0. Is our code wrong?**  
No. RoboMaster staff confirmed in 2015 and 2019 that Z is always 0 on the DT7/DR16, so map the function to another input. In 2021 one hero team did read scrolling from the sign of a wheel value (below 0 = scroll up), but most mice triggered it poorly. Do not put an important function on it. <sub>staff; 2015 to 2021; older gear · threads [1](https://bbs.robomaster.com/article/8415), [2](https://bbs.robomaster.com/article/5616), [3](https://bbs.robomaster.com/article/267), [4](https://bbs.robomaster.com/article/413)</sub>

## PC connection and firmware

**The DT7 USB driver will not install on Windows. How do I fix it?**  
The driver's signature has expired; it is valid from 2012/12/28 to 2016/1/1. Set the PC clock to a date in that range, such as 2015, run the installer as administrator, then set the clock back. First check Device Manager: Windows 10 often needs no manual install, and a DJI virtual serial port means the driver is ready. If it still fails, use a Windows 7 PC. <sub>tested, staff; 2015 to 2023; older gear · threads [1](https://bbs.robomaster.com/article/8000), [2](https://bbs.robomaster.com/article/8794), [3](https://bbs.robomaster.com/article/8783), [4](https://bbs.robomaster.com/article/7945)</sub>

**The PC or RC System software does not detect the DT7. What should I check?**  
Try another USB cable first, because some only charge. Switch the DT7 on. In Device Manager, look for a DJI virtual port; a plain serial device means the driver is wrong, so reinstall it. Log in to your DJI account in RC System. If the firmware row is missing, check the display scaling. RC System is unreliable on Windows 10 and 11; a Windows 7 PC worked best for several teams. <sub>tested; 2017 to 2023; older gear · threads [1](https://bbs.robomaster.com/article/8000), [2](https://bbs.robomaster.com/article/7281), [3](https://bbs.robomaster.com/article/5370), [4](https://bbs.robomaster.com/article/5334)</sub>

**Which firmware should a DT7 have, and how do I change it?**  
For ground robots use 3.0.3.7 (with thumbwheel) or 3.0.3.6 (without). 1.0.2.26 is drone firmware; the normal upgrade installs it, and it gave garbled channels on robots. In RC System, go online, log in, open the info page, click the latest version and type: door. Enter rm / rm for 3.0.3.7 or robomasters / robomasters for 3.0.3.6. Then calibrate, power cycle and calibrate again. <sub>tested, staff; 2015 to 2019; older gear · threads [1](https://bbs.robomaster.com/article/5334), [2](https://bbs.robomaster.com/article/5342), [3](https://bbs.robomaster.com/article/3304), [4](https://bbs.robomaster.com/article/544)</sub>

**The DT7 feels laggy, stick changes come in jumps, or short mouse clicks are missed. What fixes it?**  
Update the DT7 to RoboMaster ground firmware (3.0.3.7 or 3.0.3.6) and compare its version with a remote that responds normally. Do not use the normal upgrade: it installs drone version 1.0.2.26. In 2015 staff said an upgrade fixed this on new remotes. If data is still garbled, pair the bad remote with a good receiver, then a good remote with the suspect receiver, to find the faulty half. <sub>staff; 2015; older gear · threads [1](https://bbs.robomaster.com/article/551), [2](https://bbs.robomaster.com/article/544), [3](https://bbs.robomaster.com/article/529), [4](https://bbs.robomaster.com/article/534)</sub>

## Repair and protection

**A DT7 switch or stick is broken. Can we repair it?**  
Yes. Remove the four case screws and open the DT7; the antenna area is the hardest part to free. For a switch, undo its nut, desolder it and fit a three-position toggle switch from a hobby RC shop. Test first: check switch continuity in each position. The sticks are normally potentiometers, so check that the resistance changes correctly as they move. <sub>tested; 2019 to 2024; older gear · threads [1](https://bbs.robomaster.com/article/43609), [2](https://bbs.robomaster.com/article/5824)</sub>

**How do we protect DT7 sticks and antennas from drops?**  
Print guards. MakerWorld model 1273162 (dt7-joystick-guard) covers the sticks. For the antenna, the forum has a clip-on sleeve (STEP, version 2.1) to print in TPU; a poor print may not clip on. Sources disagree on a broken DT7 antenna: one says it cannot be repaired, another says to fit a new one, probably a 2.4 GHz type. <sub>2024 to 2025; older gear · threads [1](https://bbs.robomaster.com/article/713173), [2](https://bbs.robomaster.com/article/9630), [3](https://bbs.robomaster.com/article/43609)</sub>

## Drones

**Can a DR16 receiver work with a drone flight controller such as N3, A3 or Pixhawk?**  
Not on ground-robot firmware: use a third-party remote that the rules allow. The DR16 outputs DBUS (18 bytes, no header), and an SBUS input expects 25 bytes with header and footer, so it cannot decode it. Do not plan on reflashing: sources disagree on whether teams can do it themselves and whether it can be undone, and the organizers stopped taking DR16 requests on 12 September 2026. <sub>staff; 2016 to 2026; older gear · threads [1](https://bbs.robomaster.com/article/9629), [2](https://bbs.robomaster.com/article/20687), [3](https://bbs.robomaster.com/article/5342), [4](https://bbs.robomaster.com/article/5337)</sub>
