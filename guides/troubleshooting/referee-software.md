# Referee system software: common problems

Covers the local referee server, custom UI, serial parsing, radar data, practice matches and firmware updates. First check that server, client, module firmware and protocol document all belong to the same release.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Local server and network](#local-server-and-network) · [Custom UI](#custom-ui) · [Serial data](#serial-data) · [Radar and robot messages](#radar-and-robot-messages) · [Practice matches](#practice-matches) · [Firmware updates](#firmware-updates) · [PC software](#pc-software)

## Local server and network

**The main controller shows an exclamation mark and will not connect to our local referee server.**  
Set the router to 192.168.1.1 with DHCP on and WPA2, and the server PC to static IP 192.168.1.2; robots look for the server there. Then turn off the server PC's firewall for a test, restart the server program and try a network cable instead of Wi-Fi. Threads from 2018 and 2019 also add 192.168.0.8 as a second IP on the server PC, so check the current manual. <sub>tested, staff; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/8866), [2](https://bbs.robomaster.com/article/8848), [3](https://bbs.robomaster.com/article/8847), [4](https://bbs.robomaster.com/article/7288)</sub>

**Robots or clients keep dropping and reconnecting on our local server.**  
Check the router's DHCP first and fix the server PC at 192.168.1.2. Run only one server PC per network, because a second one causes an address conflict. If the server reports a client ID conflict, set the robot ID by hand on the main controller and match it to the client. A 2019 reply says robots can log in only while the match state is "not started". <sub>tested, staff; 2019 to 2022 · threads [1](https://bbs.robomaster.com/article/8866), [2](https://bbs.robomaster.com/article/8848), [3](https://bbs.robomaster.com/article/8847), [4](https://bbs.robomaster.com/article/8893)</sub>

**The client is connected to the server, but the robot indicator stays red.**  
Look for an offline icon above the robot's number. If it is there, the robot itself has not reached the server, even though the client has. Fix the robot's connection to the server first; the client login does not prove that the robot is online. <sub>2024 · thread [1](https://bbs.robomaster.com/article/9604)</sub>

**Can we run the local server from a laptop hotspot, without a router that has DHCP settings?**  
Use a cheap router with DHCP settings if you can. The main controller needs a 192.168.1.x address, and the Windows 11 hotspot does not let you change its DHCP range, so the link is hit or miss. One user got a stable link on a single PC with wired network as WAN and a hotspot made with MyPublicWiFi, which lets you set DHCP. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/1662777)</sub>

**Which Wi-Fi settings does the referee main controller need?**  
Values from the 2018 system: 2.4 GHz, WPA/WPA2-PSK, password 12345678; other passwords and enterprise login did not work. Drones joined only the SSID studentAP. The robot gets its address by DHCP and must be in 192.168.1.x. Keep this network separate from the campus network to avoid DHCP conflicts. Compare with the current manual. <sub>tested, staff; 2018; older gear · threads [1](https://bbs.robomaster.com/article/4724), [2](https://bbs.robomaster.com/article/4529), [3](https://bbs.robomaster.com/article/4519), [4](https://bbs.robomaster.com/article/4516)</sub>

**Do we need MySQL for the local referee server?**  
No, basic functions work without it. MySQL stores match data, so install it only if you want to study your practice matches; the full install is over 1 GB. The "failed to fetch event schedule JSON" message does not affect training. Opinions differ on the helper tool RM Referee Aid: its author offers it to set up MySQL and the IP, but a 2026 reply says it is outdated and has broken network setups. <sub>tested; 2021 to 2026 · threads [1](https://bbs.robomaster.com/article/1662777), [2](https://bbs.robomaster.com/article/8955), [3](https://bbs.robomaster.com/article/8893), [4](https://bbs.robomaster.com/article/8571)</sub>

## Custom UI

**Custom UI: the server log shows no data from our robot. What is wrong?**  
The packet is malformed, sent too fast or lost in the link. Send from a timed task and stay within the current limit: in 2027 all 0x0301 messages together may use 30 Hz, so [leave at least 34 ms between packets](../referee-client-ui.md) (these threads used 10 Hz). Check SOF 0xA5, CRC8, cmd_id 0x0301 and CRC16. The data length must count the 6-byte content/sender/receiver ID part plus the graphics. Use packed structs and send each frame without gaps, by interrupt or DMA. Dump the bytes on a serial monitor and check the wiring. <sub>tested; 2020 to 2022 · threads [1](https://bbs.robomaster.com/article/8195), [2](https://bbs.robomaster.com/article/8222), [3](https://bbs.robomaster.com/article/8178), [4](https://bbs.robomaster.com/article/8174)</sub>

**Custom UI: the server logs our data, but nothing is drawn on the operator client.**  
The link works, so check the content. The sender must be the robot's own ID and the receiver that robot's client ID, with the client logged in as the same robot. Press P to toggle the UI, start a match, then send the add packets again. Test with a shape near x=600, y=600 on 1920x1080, away from built-in UI areas. If it still fails, match the client, server and firmware versions. <sub>tested; 2019 to 2022 · threads [1](https://bbs.robomaster.com/article/8195), [2](https://bbs.robomaster.com/article/8222), [3](https://bbs.robomaster.com/article/7777), [4](https://bbs.robomaster.com/article/8103)</sub>

**How do we update a moving custom UI element without flicker or leftover copies?**  
Send the graphic once with the add operation, then send only modify operations with the same 3-byte graphic name. Repeated add does not update it, and repeated delete and add flickers. A modify for a name the client never received does nothing. About 10 Hz worked for one team; stay within the rate limit in the current protocol. The origin is the lower-left corner. <sub>tested, staff; 2021 · threads [1](https://bbs.robomaster.com/article/8222), [2](https://bbs.robomaster.com/article/8213), [3](https://bbs.robomaster.com/article/8004), [4](https://bbs.robomaster.com/article/8361)</sub>

**Static custom UI elements disappear or never show once dynamic updates run.**  
Send the static graphics several times before you start the dynamic updates; one team sent them ten times in a row and that fixed it. The likely cause is that the only add packet was lost. Also bind a key to redraw the UI, and check that graphics do not cover each other on the same layer. <sub>tested; 2021 · threads [1](https://bbs.robomaster.com/article/8215), [2](https://bbs.robomaster.com/article/8103), [3](https://bbs.robomaster.com/article/8175), [4](https://bbs.robomaster.com/article/8182)</sub>

**Custom UI text is garbled, or integer and float graphics do not show.**  
Give the string the full 30-byte field that the protocol defines; a wrong length caused the garbling for one team. For numbers, format the value with sprintf and send it as a character graphic. Several teams did this when the 2021 client drew shapes and text but no integers or floats. <sub>tested; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8195), [2](https://bbs.robomaster.com/article/8170), [3](https://bbs.robomaster.com/article/8182), [4](https://bbs.robomaster.com/article/8163)</sub>

**What is the minimum hardware to test custom UI on the bench?**  
You need the referee main controller, the power management module, a referee server and a client. Wire your board's UART to the User serial port on the power management module. The video link and other modules are not needed. UI data always passes through the server, so both the robot and the client must be connected to it. <sub>tested; 2018 to 2024 · threads [1](https://bbs.robomaster.com/wiki/4574/9614), [2](https://bbs.robomaster.com/article/8182), [3](https://bbs.robomaster.com/article/8163), [4](https://bbs.robomaster.com/article/5405)</sub>

**Which ID goes in ui_self_id in RM UI Designer code?**  
Use the robot ID, for example 1 for the red hero, not the operator client ID. The generated code works out the client ID itself. <sub>2024 · thread [1](https://bbs.robomaster.com/wiki/4574/9614)</sub>

**RM UI Designer code gives many errors in Keil 5 although the include paths are set.**  
Generate the code again with a current version. The generator targets GCC-like compilers, so with another compiler you must adapt the MESSAGE_PACK macro. Keil also rejects the zero-length arrays ui_g_now_strings[0] and ui_g_dirty_string[0] in ui_g.h; the author fixed this in a nightly build. Since V1.4.0, a CMake build can generate the code locally with RM_UI_Generator. <sub>2025 · thread [1](https://bbs.robomaster.com/wiki/4574/9614)</sub>

**How do we draw an armor indicator that rotates with the chassis?**  
Take the gimbal as the fixed reference and use the angle between the chassis front and the barrel. Place four marks on a circle around the screen center and compute each position with sine and cosine of that angle plus the plate's offset. Add each graphic once, then modify it at about 10 Hz. Label the plates so the operator can see which one is hit. <sub>tested; 2021 · thread [1](https://bbs.robomaster.com/article/8222)</sub>

**How can the operator still see robot status if the custom UI fails in a match?**  
Mount a small LED status board where the video link camera can see it. One team used such a board for a season at about 3 RMB per set: WS2812 LEDs driven by SPI with DMA, data from the type C board over I2C, 5 V supply. <sub>2023 · thread [1](https://bbs.robomaster.com/article/9413)</sub>

## Serial data

**Referee frames arrive joined together or split, and the parser loses data.**  
Do not assume one frame per UART idle interrupt. Put all received bytes in a buffer, then split frames by the 0xA5 start byte, data length and CRC. Event frames can be joined to periodic ones, and one frame can have gaps inside it. Staff said in 2025 that this is normal and teams must handle it in their own code. <sub>staff; 2017 to 2025 · threads [1](https://bbs.robomaster.com/article/719437), [2](https://bbs.robomaster.com/article/4121), [3](https://bbs.robomaster.com/article/3171), [4](https://bbs.robomaster.com/article/3250)</sub>

**Every frame fails CRC16, or the data length field is far too large.**  
Compare the raw received bytes with the parsed header in the debugger. One team fixed it by copying the 5 header bytes one by one instead of as a block. Set structs to 1-byte alignment (packed), or padding shifts the fields. If the code looks right, try a second board: one team had a faulty one. <sub>tested; 2019 to 2022 · threads [1](https://bbs.robomaster.com/article/8786), [2](https://bbs.robomaster.com/article/7968), [3](https://bbs.robomaster.com/article/6326)</sub>

**The command IDs are wrong or not in the protocol, or the data does not parse at all.**  
Update the referee firmware and use the protocol document that matches it; modules on old firmware send last season's IDs. Read cmd_id low byte first: bytes 04 00 mean 0x0004. Also check that the cable is in the user data port, not the firmware upgrade port, and test with a short cable. <sub>tested, staff; 2019 · threads [1](https://bbs.robomaster.com/article/6057), [2](https://bbs.robomaster.com/article/5836), [3](https://bbs.robomaster.com/article/5576), [4](https://bbs.robomaster.com/article/5635)</sub>

**What does a referee serial frame look like, and is the CRC required?**  
Header of 5 bytes (SOF 0xA5, data length 2 bytes, sequence 1 byte, CRC8), then cmd_id 2 bytes, data, and CRC16 2 bytes over the frame. Data length counts only the data. Raise the sequence number by one per packet you send. The CRC is mandatory for sending; use the code in the official document. If you skip it when receiving, you cannot tell bad frames from good ones. <sub>tested, staff; 2017 to 2018 · threads [1](https://bbs.robomaster.com/article/4157), [2](https://bbs.robomaster.com/article/3214), [3](https://bbs.robomaster.com/article/4679), [4](https://bbs.robomaster.com/article/3357)</sub>

**How do we wire the referee serial port, and must we send a request or connect the server?**  
Connect RX, TX and GND from the user port to a UART on your board; the + pin is not needed. No request is needed, because the system sends data on its own. A power management module plus main controller is enough on the bench, without a server. In 2019 one user with missing 0x102 frames or zero barrel heat had to connect to the server first. <sub>tested; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/5836), [2](https://bbs.robomaster.com/article/5655), [3](https://bbs.robomaster.com/article/4326), [4](https://bbs.robomaster.com/article/4121)</sub>

**How do we turn four received bytes into a float such as power or voltage?**  
Reinterpret the bytes, do not convert them as integers. Use memcpy into a float, or a union of uint8_t[4] and float, in the order received (low byte first). Check: 0x00 0x00 0x70 0x42 gives 60, and 0x38 0x61 0xBE 0x41 gives about 23.8. <sub>2016 to 2019 · threads [1](https://bbs.robomaster.com/article/6326), [2](https://bbs.robomaster.com/article/6040), [3](https://bbs.robomaster.com/article/6029), [4](https://bbs.robomaster.com/article/3171)</sub>

**Some referee data updates late or goes missing.**  
Each data type has its own rate, and hit and shooting data come only when the event happens. Check the sequence byte for gaps: one team with DMA double buffering was losing almost half of its packets. For HP, use the total HP value and do not add up hit packets, because these can be lost. Barrel heat can lag the true value, so leave a margin in your fire control. <sub>2016 to 2021 · threads [1](https://bbs.robomaster.com/article/8232), [2](https://bbs.robomaster.com/article/3978), [3](https://bbs.robomaster.com/article/3171), [4](https://bbs.robomaster.com/article/3192)</sub>

**How can a radar station PC talk to the referee system in Python?**  
It can connect directly, with no type C board in between. If your CRC16 library gives a wrong result, invert its output and compare with a known good frame; this fixed it for one team. The GitHub repository nowzycc/RefereeCommunicate is a Python 3 example from 2021. Its receive decoding is incomplete, so check it against the current protocol. <sub>tested; 2021 · threads [1](https://bbs.robomaster.com/article/8699), [2](https://bbs.robomaster.com/article/8445)</sub>

**The armor ID in the hurt data jumps to 14 or 15 with no hits. Is something broken?**  
Probably not. Two teams saw it in 2022, one on both infantry and sentry, and one considered it normal with no effect on use. Resetting armor IDs and changing servers did not remove it. No root cause was given. <sub>2022 · thread [1](https://bbs.robomaster.com/article/8971)</sub>

## Radar and robot messages

**Radar positions (0x0305) do not show on the operator's minimap.**  
Look at the minimap itself; the server log may show nothing even when it works. Keep sending, for example at 10 Hz, because a marker vanishes after a few seconds. Checks from 2021: only the radar robot may send this data, only enemy robots are shown, and the target must be online on the server. Update the firmware and check the packet layout: in 2021 and 2022 teams had to add a reserved float. <sub>tested, staff; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8782), [2](https://bbs.robomaster.com/article/8380), [3](https://bbs.robomaster.com/article/8300), [4](https://bbs.robomaster.com/article/8280)</sub>

**Robot-to-robot data (0x0301) is sent, but the other robot does not get it.**  
Have the receiver print every raw referee frame in hex and look for 0x0301. If it arrives, check that your parser handles the sub-ID and that the receiver ID is that robot's own ID (red hero is 1). If not, check the sent frame byte by byte, including CRC16 and sequence number. A 2019 server update also broke this link, so test another server version. <sub>tested, staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/715203), [2](https://bbs.robomaster.com/article/5945), [3](https://bbs.robomaster.com/article/5943), [4](https://bbs.robomaster.com/article/5713)</sub>

**How do we check that our radar station locates robots correctly?**  
Use the event engine. Staff said in 2025 that it can compare radar output with true positions. For this function the sentries of both sides are set to be in their own fortress zones, which gives known positions. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/719437)</sub>

## Practice matches

**A practice robot loses HP because a referee module is not installed.**  
Edit the RobotModuleConfig file on your practice server and set the count of the missing module to 0. In server v7.0.2.6 (2021) it is in RMServer\Config\Standard; use the folder of your match mode. Offline mode has no effect once the robot is connected to the server. On a 2019 server, count 0 did not clear a missing 17 mm speed monitor; the advice was to mount one. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8571), [2](https://bbs.robomaster.com/article/4570)</sub>

**The robot cannot shoot in practice because we cannot buy projectiles.**  
Your server build may expect field equipment. In 2021 the University Championship build tied purchases to the supply station, so teams used an earlier release, the University League server and client, or offline mode. Match the module firmware each time you switch. For a drone without energy, the 2019 client had a "shooter power on" button in the robot panel. <sub>staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8278), [2](https://bbs.robomaster.com/article/8277), [3](https://bbs.robomaster.com/article/8571), [4](https://bbs.robomaster.com/article/6055)</sub>

**The sentry dies as soon as it fires in offline mode.**  
Set the robot parameters yourself before you test: HP, fire rate limit and muzzle speed limit. Offline mode does not load them for you; the user manual explains how. Staff prefer tests connected to the server, so that the settings match the current rules. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/760616)</sub>

**The main controller stays on "Connecting to AP" and we have no server.**  
Switch the main controller to offline mode by hand; it does not leave the connection screen by itself. In the 2018 firmware this was in the debug options. It also made a 2017 unit usable for practice again after a firmware update. <sub>tested; 2018; older gear · threads [1](https://bbs.robomaster.com/article/4388), [2](https://bbs.robomaster.com/article/3622)</sub>

**The main controller still shows the old HP or heat limit after a firmware update.**  
Connect the robot to an updated referee server; heat limits are pushed from there, so flashing again does not help. If the maximum HP is still old, set the robot type and ID again on the main controller. Confirmed by teams in 2018 and by staff in 2017. <sub>tested, staff; 2017 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/4724), [2](https://bbs.robomaster.com/article/4531), [3](https://bbs.robomaster.com/article/3222)</sub>

**How do we simulate a dart hit on the base?**  
Staff steps from 2025 for the event engine: log in one side's base (robot type set to base simulation in the main controller) and the other side's dart system. In the referee client, open the field props panel and click the base panel. Choose fixed, random fixed or random moving, then click the button that simulates a dart hit. Menu names may have changed. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/719437)</sub>

## Firmware updates

**The upgrade tool opens but finds no referee system device.**  
Check that TX goes to RX and RX to TX; wrong wiring was the usual fault. Connect GND, not 3.3 V, and use the main controller's upgrade port with the upgrade cable, not the user serial cable. Use the latest tool and a USB-serial adapter that holds 921600 baud; some corrupt data at that speed, so try another one. Also check the driver, use a short cable and give the module a moment to start. <sub>tested, staff; 2017 to 2018 · threads [1](https://bbs.robomaster.com/article/4888), [2](https://bbs.robomaster.com/article/4177), [3](https://bbs.robomaster.com/article/4392), [4](https://bbs.robomaster.com/article/4522)</sub>

**The server shows no robot data or absurd values, such as a power limit in the tens of thousands.**  
The module firmware does not match the server and client. Use the server and client released for your firmware, and check again each time you switch between University League and University Championship versions. Upgrade with the official tool. The same mismatch can hide custom UI or block commands from the server. <sub>tested; 2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8571), [2](https://bbs.robomaster.com/article/7408), [3](https://bbs.robomaster.com/article/6025), [4](https://bbs.robomaster.com/article/6024)</sub>

**A module is dead after a failed firmware upgrade. Can we recover it?**  
Usually yes. Open the upgrade tool, tick automatic upgrade first, and only then power the module on; its loader normally survives and restarts the upgrade. Try another USB-serial adapter if it fails again. On 2016 main controllers a red light meant a failed upgrade and no light meant the unit was probably broken. Do not use the RM2018 rescue tool on newer modules. <sub>staff; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/4609), [2](https://bbs.robomaster.com/article/3222), [3](https://bbs.robomaster.com/article/3216), [4](https://bbs.robomaster.com/article/2671)</sub>

**Armor plates fail or conflict after a firmware upgrade.**  
Connect one armor plate at a time and upgrade it; power cycle and retry if it fails. When all plates are done, connect them together and give each one its own ID. Duplicate IDs cause the conflict, so set the IDs before you upgrade. Advice from the 2016 and 2017 systems. <sub>tested; 2016 to 2017; older gear · threads [1](https://bbs.robomaster.com/article/3203), [2](https://bbs.robomaster.com/article/2671)</sub>

**RoboMaster Tool 2 does not detect an old video link transmitter.**  
Select the firmware version ending in .02, not the offline one ending in .01. Unplug the video link module, click upgrade, and plug the module back in at that moment. Also check that the driver is installed on the PC. These are two replies from 2026; nobody confirmed the result. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1936376)</sub>

## PC software

**Windows blocks the DJI driver installer, or the PC does not see the remote controller.**  
Open Command Prompt as administrator, go to the installer's folder with cd, and run: start DJI_WIN_Driver_Installer.exe. This got past the User Account Control block. Then reconnect the device. For one user the installer opened but the installation still failed. <sub>2016 to 2020 · threads [1](https://bbs.robomaster.com/article/7806), [2](https://bbs.robomaster.com/article/5812), [3](https://bbs.robomaster.com/article/2805)</sub>
