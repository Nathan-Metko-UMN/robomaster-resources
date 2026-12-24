# DJI Match Engine Networking Manual for the Referee Client, RMUC 2026 (April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804784 -->
<!-- section: rules/referee-system -->
<!-- about: DJI guide to connecting the 2026 match engine referee client to the referee LAN and the internet, with router, IP and adapter settings. -->

DJI's 13-page setup guide for getting the RoboMaster match engine's referee client (RoboMasterEngine.exe, student edition, 2026 season) onto the referee system LAN and the internet at once. Other engine setup is left to the separate Referee System User Manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7e0383f768f947b0a79e5e4d404199401776680893885/RoboMaster%E8%B5%9B%E4%BA%8B%E5%BC%95%E6%93%8E%E8%81%94%E7%BD%91%E6%93%8D%E4%BD%9C%E6%89%8B%E5%86%8C%EF%BC%88202604%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804784) · 13 pages · DJI RoboMaster Organizing Committee · 2026

## Key points

- This version of the referee client needs internet access as well as the local referee network. It checks both the local IP setup and the internet connection, and both must pass before you can continue.
- Before first use: turn off the PC firewall, tick the boxes for the manual and the privacy agreement, pass the two network checks, then log in with a DJI member account by QR code, email or phone. The account registered in the competition sign-up system is recommended.
- Router: use a 2.4 GHz model with WAN and LAN ports, since the referee system LAN only supports 2.4 GHz. A home router is fine. Set LAN IP 192.168.1.1, DHCP on, any SSID, password 12345678, WPA2-PSK encryption.
- Option 1, one network port: plug the internet cable into the router's WAN port and the referee PC into a LAN port, with static IP 192.168.1.2. Do not link the PC to the router by Wi-Fi, because interference can make the connection unstable.
- Option 2, two network adapters: use one for the referee LAN (static 192.168.1.2, mask 255.255.255.0, wired preferred) and one for the internet (automatic IP, Wi-Fi or wired). If the campus network needs a login, complete it by hand on the internet adapter.
- Avoid address clashes: the router's WAN IP must be outside 192.168.1.0/24 and 192.168.12.0/24. If it is given one of those automatically, set a static WAN address in another private range. The PC's internet adapter must also avoid 192.168.1.0/24.
- If the internet drops once the LAN is connected, turn off automatic metric in the Windows IPv4 advanced settings. Set the interface metric to 20 for the LAN adapter and 10 for the internet adapter.
- The program starts the match server by itself. If the main page says the server is not connected, restart the program or check that the PC is really on the LAN. Accept every permission if a firewall prompt appears.
- Support covers the robot-side referee system, match engine, flight controller and receiver firmware. Teams submit a Qingflow form from their team account, and replies are promised within 5 working days.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Requirements, pre-use checklist and how to start the program |
| 4 | Option 1: single wired port through a router, with router settings |
| 4-5 | Option 2: router and PC setup with two network adapters |
| 5-8 | Windows steps for the static LAN IP |
| 8-9 | Interface metric fix when the internet stops working |
| 9 | Connecting the LAN and internet adapters |
| 10 | Referee client login page and network tests |
| 11 | Start page and firewall prompt |
| 12 | How to request technical support |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
