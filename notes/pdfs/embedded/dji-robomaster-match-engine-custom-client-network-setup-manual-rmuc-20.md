# DJI RoboMaster match engine: custom client network setup manual (RMUC 2026, April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804784 -->
<!-- section: embedded/referee-ui -->
<!-- about: Official DJI steps for wiring a custom client to the RoboMaster match engine: two network ports, static IPs, firewall, and video stream conditions. -->

Official DJI guide, labeled 202604, for linking a team-built custom client to the player side of the RoboMaster match engine (RoboMasterServer). It covers only Windows network setup. Referee-side networking and the message protocol are in separate manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/89561459842d4ee5b979ac55af1ca7781776680883135/RoboMaster%E8%B5%9B%E4%BA%8B%E5%BC%95%E6%93%8E%E8%87%AA%E5%AE%9A%E4%B9%89%E5%AE%A2%E6%88%B7%E7%AB%AF%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C%EF%BC%88202604%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804784) · 11 pages · DJI RoboMaster Organizing Committee · 2026

## Key points

- The player-side PC needs two wired network ports: one to the match engine router, one to the custom client device. If the PC has only one port, an external network adapter can supply the second.
- Router port: leave IPv4 on automatic addressing (DHCP). Use a cable, because the manual warns that a wireless link to the router can suffer interference and become unstable.
- Custom client port on the player PC: static IP 192.168.12.1, subnet mask 255.255.255.0, gateway left blank.
- Device running the custom client: static IP 192.168.12.2, connected by cable to the player PC's 192.168.12.1 port.
- The manual has you turn off Windows Defender Firewall on the player PC before any other step.
- The player side and the custom client must both log in with the same robot ID.
- No video in your client? Check the official client first: the player side sends the video link stream only while the official client is already showing the picture.
- Commands travel over MQTT and the video stream arrives over UDP. Message formats are not given here; the manual sends you to the separate communication protocol document.
- Teams send questions about the match engine, onboard referee system, and flight controller or receiver firmware through a Qingflow form, using their team account. The organizer says it will reply within 5 working days.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Scope and which other manuals to use |
| 4-5 | Two-port requirement, firewall, wired-only warning |
| 6-8 | Router port setup with automatic IP |
| 8 | Custom client port setup with static IP |
| 9 | Client device IP, robot ID, video condition, MQTT and UDP |
| 10 | Technical support process |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
