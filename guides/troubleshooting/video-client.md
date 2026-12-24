# Video link and operator client: common problems

Fixes for the operator client, the video link, the operator PC and the local match network. If the link shows connected but there is no picture, first check the video link driver and the static IP of the receiver's network adapter.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [No picture](#no-picture) · [Stutter and interference](#stutter-and-interference) · [Pairing and channels](#pairing-and-channels) · [Client and controls](#client-and-controls) · [Network and server](#network-and-server) · [PC and custom client](#pc-and-custom-client) · [Cameras](#cameras)

## No picture

**The video link shows connected, but the operator client has no picture. What do I check first?**  
1) Install the video link driver. 2) Set the static IPv4 address 192.168.42.105 on the virtual adapter that appears when you plug in the receiver, not on the PC's own card. The address is from the 2020-2021 manuals, so check the current one. 3) Turn off the firewall and antivirus, and turn them back on afterwards. The firewall step alone did not help two teams. 4) Replug the receiver and run the client as administrator. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7995), [2](https://bbs.robomaster.com/article/8173), [3](https://bbs.robomaster.com/article/7774), [4](https://bbs.robomaster.com/article/7478)</sub>

**Driver, IP and firewall are correct, but there is still no picture. What next?**  
Connect by network cable, not Wi-Fi, and disconnect other networks. Check the cable between receiver and PC. In Device Manager, make sure the receiver is enabled: a disabled one gave CameraError[162] in the 2019 client. Restart the PC, power-cycle the receiver, then open the client; one team found that the order mattered. Last, try another receiver, which fixed it for two teams. <sub>tested; 2019 to 2020 · threads [1](https://bbs.robomaster.com/article/7423), [2](https://bbs.robomaster.com/article/6884), [3](https://bbs.robomaster.com/article/7774), [4](https://bbs.robomaster.com/article/6174)</sub>

**The video link light in the client is yellow and there is no picture, but everything else is green.**  
Install the newest video link driver. Compare release dates, because an updated driver in 2022 kept the same version number (1.2). If there is a data rate but no picture, power off the video link module, wait about two minutes and reconnect. A yellow light alone is not a fault: one team had a picture with it yellow. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/8847)</sub>

## Stutter and interference

**The picture stutters, is blurry or breaks into blocks. How do I fix it?**  
Change the USB cable first; a good high-speed USB-C to USB-C cable fixed it for some teams. Then keep other 5 GHz devices off, give each robot its own ID, and set the client to 60 or 30 fps instead of "overall". Swap transmitter and receiver to find a bad antenna, and check for a loose power connector or low battery. Lower resolution alone did not help one team. If it continues, send the module for repair. <sub>2019 to 2022 · threads [1](https://bbs.robomaster.com/article/9003), [2](https://bbs.robomaster.com/article/6174), [3](https://bbs.robomaster.com/article/6164), [4](https://bbs.robomaster.com/article/6065)</sub>

**Many VT03/VT13 video links in one room cause broken images and garbled control. How do I turn on sync mode?**  
Install the latest RoboMaster Tool 2; older versions lack the setting. Set one video transmitter to the practice sync beacon mode in the tool, then set the sync beacon in the referee main controller. The beacon transmitter gives no picture, so use a spare unit. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714982)</sub>

## Pairing and channels

**The video link will not pair, or its LED stays red or blinks red. What should I check?**  
Check that the transmitter is activated; if activation fails, restart its software several times. Use the client version made for your video link; an old client was the cause for one team. Match the robot role in the client to the robot. Check that the receiver appears in Device Manager and that its static IP is set. Try another USB-C cable: some Apple C-to-C cables seemed not to work. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/7995), [2](https://bbs.robomaster.com/article/7432), [3](https://bbs.robomaster.com/article/6879), [4](https://bbs.robomaster.com/article/6125)</sub>

**Our client shows another robot's video although the robot ID is correct. Why?**  
The two robots share a channel. On the 2019 VT02/VT12 link in student use, red 1-6 use channels 1-6 and blue 1-6 use channels 6-1 in reverse. Blue 3 is therefore on channel 4, the same as red 4. When several robots are on nearby, choose IDs that do not map to the same channel. <sub>staff; 2019; older gear · threads [1](https://bbs.robomaster.com/article/6291), [2](https://bbs.robomaster.com/article/6065)</sub>

## Client and controls

**The operator client shows errors at startup and closes, or crashes after it connects. What helps?**  
Close the antivirus program as well as the Windows firewall, then start the client again. In one case turning off the firewall alone did not help, but closing the antivirus did. It also fixed a "GetThread Context Failed" crash. If the client still fails, repair the drivers. Turn the protection back on afterwards. <sub>tested; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/5868), [2](https://bbs.robomaster.com/article/3222)</sub>

**The remote control option in the client is red and will not connect. How do I fix it?**  
Check that the remote control driver is installed. Then install dotnet-runtime-7.0.4-win-x64, run the start file in the client's top folder, press Enter once no new text appears, and check again. If it is still red, install the other bundled programs one at a time. Leave VC2015-2019_redist.x64 for last, because it can conflict with Visual Studio 2022. (2024 client.) <sub>tested; 2021 to 2024 · threads [1](https://bbs.robomaster.com/article/87766), [2](https://bbs.robomaster.com/article/8015)</sub>

**The remote shows as connected, but keyboard and mouse do not control the robot.**  
Look at the remote indicator at the lower left of the client. Green: the link is up, so check that your robot code really handles keyboard and mouse data. Red: the remote is not connected, and the PC may lack the remote control driver. Check the driver too if it works on another PC but not on yours. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8015)</sub>

**Mouse movement is delayed or barely registers in the client. What can I try?**  
Lower the image quality in the client; do not use the highest level. Then try another mouse or DPI setting. Setting sensitivity to maximum in the client and in Windows did not help one team. At an event, report it to staff: that solved one team's mouse lag at a 2019 regional. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6309)</sub>

## Network and server

**Video works, but the client shows no HP or shows the robot as offline. What is missing?**  
The PC must also be connected to the referee server; video alone is not enough. Put the robot and the client PC on the same local network, connect the client to the server and log in as the robot that is powered on, not infantry 2 when infantry 1 is running. Check that the server, client and main controller firmware versions match. Turn off the firewall to test, then turn it back on. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8194), [2](https://bbs.robomaster.com/article/3222)</sub>

**The PC cannot reach the router or the referee server on the local network. What are the usual mistakes?**  
1) Wrong gateway IP. 2) Another computer on the router's Wi-Fi took 192.168.1.2, the address the referee client PC needs. 3) The cable is in the WAN port instead of LAN, or the reverse. 4) On a PC with two network cards, the internet card was set to 192.168.1.2, so the local card could not use it. <sub>2025 · thread [1](https://bbs.robomaster.com/article/719437)</sub>

**How do we set up and test a wired local network between several PCs?**  
Connect each PC to a LAN port of a router or switch, not the WAN port. Give each PC a unique IPv4 address from 192.168.1.1 to 192.168.1.254 with mask 255.255.255.0. Run "ping 127.0.0.1 -t" to check the network driver, then ping the other PCs. For more ports, link a second router or switch LAN to LAN. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5904)</sub>

## PC and custom client

**How strong must the PC be for the operator client with VT03/VT13?**  
The CPU matters most. In one test an i7-4790 with 8 GB DDR3 was enough, while an i5-4460 hit full load and stuttered. A Radeon HD 7450 (1 GB) ran without stutter at about 95% GPU load; a GeForce 9600GT (256 MB) filled its video memory. Treat these as lower limits and bring a stronger PC to matches. On a weak PC, lower the client frame rate. <sub>2019 to 2026 · threads [1](https://bbs.robomaster.com/article/1316686), [2](https://bbs.robomaster.com/article/6174), [3](https://bbs.robomaster.com/article/6164)</sub>

**How does a custom operator client for 2027 get video and match data?**  
Your team writes this software. Video frames arrive over UDP; match data comes over MQTT with Protobuf messages. The message definitions are in the official rule documents and the communication protocol. One participant says it must run on an open-source system such as Ubuntu, so do not plan on a Windows EXE before you check the rules. <sub>2026 · thread [1](https://bbs.robomaster.com/article/2257284)</sub>

**How can we test a custom client without an official server, or on Linux?**  
Write your own mock MQTT server: in March 2026 teams reported no official test server and no Linux version. One user runs the Windows event engine on Linux through Proton. Plan for two reported limits: the custom protocol carries little data per packet, and minimap coordinates do not start at the field edge. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1671140)</sub>

**Can we read a VT12 or VT13 receiver directly on Mac or Linux?**  
Yes, for debugging, with the OmniX open SDK over USB. VT12 (2CA3:001F): RNDIS, UDP port 8080, 8-byte header plus H.264, 1280x720. VT13 (2CA3:1020): bulk IN endpoint 0x81 on interface 0, H.265, 1920x1080. Its author says the 2027 rules do not let a custom client talk to the video link directly in matches, so do final tests through the official client. <sub>2026 · thread [1](https://bbs.robomaster.com/article/2009363)</sub>

## Cameras

**Can the official video link show several cameras to the operator?**  
Not directly; staff confirmed this in 2019. The allowed workaround was a small screen in front of the video link camera that shows your other cameras. Mirrors or a rotating camera are other options teams named. Mount the module the right way up, because the picture does not rotate by itself. Check the current rules before you add a separate video link. <sub>staff; 2015 to 2019 · threads [1](https://bbs.robomaster.com/article/5572), [2](https://bbs.robomaster.com/article/4545), [3](https://bbs.robomaster.com/article/889)</sub>
