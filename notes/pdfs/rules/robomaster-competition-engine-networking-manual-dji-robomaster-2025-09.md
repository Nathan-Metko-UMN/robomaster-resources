# RoboMaster Competition Engine networking manual (DJI RoboMaster, 2025-09, RMUL 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804785 -->
<!-- section: rules/referee-system -->
<!-- about: Official guide to networking the referee PC for the RoboMaster Competition Engine: router or two-adapter setup, IP addresses, metric fix and login. -->

Official 13-page setup guide for the referee-side PC program of the RoboMaster Competition Engine, the software used to run matches with the referee system. Dated 2025-09-02, listed with the RMUL 2026 student version. Covers networking and login only; other setup is in the Referee System User Manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/227344157e864bd8a0998235a840ee661765359746798/RoboMaster%E8%B5%9B%E4%BA%8B%E5%BC%95%E6%93%8E%E8%81%94%E7%BD%91%E6%93%8D%E4%BD%9C%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804785) · 13 pages · DJI RoboMaster Organizing Committee · 2026

## Key points

- The PC running the referee program needs two networks at once: the local referee system network and the open internet. The program tests both, and you cannot continue until both tests pass.
- Router option: use a 2.4 GHz wireless router with WAN and LAN ports, since the referee system network only supports 2.4 GHz. Plug the internet cable into the WAN port.
- Router settings: address 192.168.1.1, any SSID, password 12345678, WPA2 encryption, DHCP on. The referee PC gets the static address 192.168.1.2.
- Connect the referee PC to the router by cable. The manual advises against Wi-Fi for this link because of possible interference.
- Two-adapter option: one network adapter goes to the local network at 192.168.1.2, mask 255.255.255.0; the other gets its address automatically from the internet side. Suggested layout is cable for local and Wi-Fi or cable for internet.
- The internet-side adapter must not sit in the 192.168.1.0/24 range. On campus networks, finish the login page by hand before running the internet test.
- If the internet drops once the local network is connected, turn off the automatic metric in the IPv4 advanced settings. Set the interface metric to 20 for the local adapter and 10 for the internet adapter.
- Start RoboMasterEngine.exe; it launches the server by itself. If the main page shows no server connection, restart the program or check that the PC is on the local network.
- Turn off the PC firewall beforehand, and tick every permission box if a firewall prompt still appears when the server starts.
- Login needs a DJI member account, ideally one already registered in the RoboMaster sign-up system. QR code, email and phone number logins are offered.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Scope, preparation checklist and how the program starts |
| 4 | Router option, and overview of the two-adapter option |
| 5-8 | Windows steps for the local adapter's static address |
| 8-9 | Interface metric fix and internet adapter setup |
| 10-11 | Connection tests, login and first start |
| 12 | Organizer contact QR code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
