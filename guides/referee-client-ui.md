# Referee data and client UI

[Home](../README.md) › [Guides](README.md)

**In short:** Get the serial (wired data) link between your robot's control board and the referee system working first. Then draw a small overlay on the operator's screen: send fixed parts once, send numbers only when they change, and repeat what matters because packets get lost<sup>[1](https://bbs.robomaster.com/article/2290091) [2](https://bbs.robomaster.com/article/43610)</sup>. Leave a custom client (your own operator program) for later: a 2026 roundtable called it a supplement to the official client, and a full-featured one takes several seasons<sup>[3](https://bbs.robomaster.com/wiki/8348066/1316488)</sup>. Limits here come from the 2026 and 2027 protocols, so check them in the [official English 2027 protocol](https://bbs.robomaster.com/wiki/20204847/1969151).

## Step 1: Get referee data reliably

1. Set your board's UART to 115200 baud for the power module's User port, or to 921600 baud for the video transmitter. Both use 8 data bits, no parity and 1 stop bit<sup>[4](https://github.com/CUBOT-robomaster/Referee)</sup>.
2. Wire only RX, TX and GND to the transmitter's 3.3 V port. Never connect a supply positive to it<sup>[5](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
3. Receive with DMA (hardware copying) plus the UART idle interrupt, because messages arrive joined or split<sup>[6](https://bbs.robomaster.com/article/4157)</sup>. Queue the raw bytes so one-time events are not lost<sup>[6](https://bbs.robomaster.com/article/4157)</sup>.
4. Check each message in order: start byte 0xA5, header checksum (CRC8), full checksum (CRC16)<sup>[7](https://bbs.robomaster.com/article/6326)</sup>.
5. On STM32, restart reception in `HAL_UART_ErrorCallback`, or one error can stop referee data for good<sup>[4](https://github.com/CUBOT-robomaster/Referee)</sup>.
6. If you reuse 2026 code, recheck message layouts. In 2027, 0x0201 is 17 bytes, and 0x0202 no longer gives chassis voltage, current or power<sup>[8](https://github.com/ZLLC-NEUQ/ZLLC_2027)</sup>.

## Step 2: Draw an overlay that stays fast

Overlay drawings and robot-to-robot messages both use message 0x0301 and share one 30 Hz limit<sup>[9](https://github.com/Zsdhak1/robomaster-custom-client)</sup>.

- **First shape:** the data of 0x0301 is content ID, sender ID and receiver ID (2 bytes each), then 15 bytes per shape; content IDs 0x0101 to 0x0104 draw 1, 2, 5 or 7 shapes, and 0x0110 draws text<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup>. Test with one shape near x=600, y=600 (origin bottom left, screen 1920x1080); [Referee software problems](troubleshooting/referee-software.md) has the full frame layout and the checks.
- **Sending:** put all 0x0301 messages in one queue, at least 34 ms apart, as Mosasaurus (Northeastern University at Qinhuangdao) does<sup>[8](https://github.com/ZLLC-NEUQ/ZLLC_2027)</sup>.
- **Address:** send to robot ID + 0x100. Blue robots first add 100 to their ID<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup>.
- **Redraw key:** give the operator one, because updates show nothing until the add command has run<sup>[11](https://bbs.robomaster.com/article/580951)</sup>.
- **Text:** draw labels and numbers as separate objects<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup>. Pad changing text to a fixed width, or old characters stay on screen<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup>.
- **Color:** delete and redraw, because the client ignores color in a change command<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup>.
- **Lost packets:** resend old elements in idle slots, as Alliance (NJUST) did in 2024<sup>[2](https://bbs.robomaster.com/article/43610)</sup>. Fudan measured about 80% loss on the student version and some at matches<sup>[12](https://bbs.robomaster.com/article/1941833)</sup>.

## Pick the right path for other data

| Path | Use it for | Limits | Watch out for |
|---|---|---|---|
| Overlay (0x0301) | Modes, key numbers | 2027: 7 shapes, 127 B per packet<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup> | Custom clients must draw their own<sup>[10](https://github.com/youyucat/RoboMaster-UI-Studio)</sup> |
| Robot to robot (0x0301) | Team data | 2026: 112 B, shared 30 Hz<sup>[9](https://github.com/Zsdhak1/robomaster-custom-client)</sup> | 2027 sentry receives only from radar<sup>[13](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Robot to custom client (0x0310) | Rough second view | 300 B at 50 Hz<sup>[14](https://bbs.robomaster.com/article/1936344)</sup> | Lost data is not resent<sup>[9](https://github.com/Zsdhak1/robomaster-custom-client)</sup> |
| Custom client to robot | Own controls | 2027: 60 B at 75 Hz<sup>[15](https://github.com/Alliance-Algorithm/Alliance-Terminal)</sup> | 2026 allowed 30 B<sup>[9](https://github.com/Zsdhak1/robomaster-custom-client)</sup> |
| Lights in the camera view | Backup if the UI fails<sup>[16](https://bbs.robomaster.com/article/9447)</sup> | Lower delay than UI<sup>[17](https://bbs.robomaster.com/article/9676)</sup> | Blocks part of the view<sup>[17](https://bbs.robomaster.com/article/9676)</sup> |

## If you build a custom client

- **Owner:** name one at season start. RCS (Xiamen University) started late and had little time for operator trials<sup>[18](https://bbs.robomaster.com/wiki/79252748/1977037)</sup>.
- **Network (2027 matches):** use IP 192.168.12.2. Connect to the MQTT (message service) server at 192.168.12.1:3333 with your robot ID as client ID<sup>[19](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend)</sup>.
- **Video:** receive 1080p60 HEVC on UDP port 3334<sup>[15](https://github.com/Alliance-Algorithm/Alliance-Terminal)</sup>. Decoder settings arrive only once, so load a saved copy, as Transistor (Beihang) does<sup>[19](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend)</sup>.
- **Delay:** drop old frames. Aurora Client keeps 2 and discards any older than 120 ms<sup>[20](https://github.com/asterShining/Robomaster_Aurora_Client)</sup>.
- **Fallback:** keep the official client as primary, as Jiangsu University did in 2026<sup>[14](https://bbs.robomaster.com/article/1936344)</sup>.

## Test it and fix common faults

- **Overlay test:** connect the referee main controller to the server and your board to the power module. You do not need the video link<sup>[21](https://bbs.robomaster.com/article/8163)</sup>.
- **Client test:** run rm2027-sim-server, which imitates the match server and can inject packet loss, login refusals and video cuts<sup>[22](https://github.com/Z1396/rm2027-sim-server-main)</sup>.
- **No picture:** test the video transmitter's serial output. One team lost days to a faulty unit<sup>[23](https://bbs.robomaster.com/article/1970801)</sup>.
- **Very late replies:** start sending after the match starts and obey the rate limits, or the queue clogs<sup>[12](https://bbs.robomaster.com/article/1941833)</sup>.
- **Repeated map targets:** 0x0303 arrives 5 times, then repeats at 1 Hz. Act only when its content changes<sup>[4](https://github.com/CUBOT-robomaster/Referee) [8](https://github.com/ZLLC-NEUQ/ZLLC_2027)</sup>.

## Read next

- **[RoboMaster 2027 communication protocol V1.0.0](https://bbs.robomaster.com/wiki/20204847/1969151)** `EN`: Read this first: the official message layouts, rates and IDs ([direct English PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/60544ed6ffbc4334b19458a6c5a6ee421793586540916/RoboMaster%202027%20University%20Series%20Communication%20Protocol%20V1.0.0%EF%BC%8820261102%EF%BC%89.pdf)).
- **[RM2027 referee system serial protocol library in portable C11](https://github.com/CUBOT-robomaster/Referee)**: C11 library for the RM2027 serial protocol, with STM32 reception examples. The README is in Chinese; read our English [code tour](../notes/code-tours/cubot-robomaster-referee.md).
- **[RoboMaster UI Designer (NUAA)](https://ui.bismarck.xyz/)**: Draw the overlay in the browser with English menus and export C code. Check the result against the 2027 limits.
- **[RoboMaster UI-Studio](https://github.com/youyucat/RoboMaster-UI-Studio)**: Browser designer that checks the 2027 limits. The README is in Chinese and the test on the official client is still pending.
- **[RM2027 match server simulator for custom client testing](https://github.com/Z1396/rm2027-sim-server-main)**: RM2027 match server simulator for testing a custom client without hardware, with fault injection.
- **[RM2027 custom client protocol backend with MQTT broker and video link](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend)**: RM2027 custom client backend with MQTT, video receiver and the fix for missing decoder settings.
- **[JLUI: player client UI drawing library for RMUC 2024](https://github.com/RigoLigoRLC/rmuc2024_jlui)** `EN`: English C library for the robot-drawn UI, with advice on packet limits and text objects.

<details><summary>Sources (23)</summary>

1. [RoboMaster UI-Studio: browser UI designer and client simulator](https://bbs.robomaster.com/article/2290091), 2026
2. [NJUST Alliance Engineer Robot Technical Report (RM2024)](https://bbs.robomaster.com/article/43610), 2024
3. [RMU 2026 Tech Roundtable: Software and Custom Client, Meeting Summary](https://bbs.robomaster.com/wiki/8348066/1316488), 2025
4. [RM2027 referee system serial protocol library in portable C11](https://github.com/CUBOT-robomaster/Referee), CUBOT, 2027
5. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
6. [How to read referee system user data over UART (official 2018 guide)](https://bbs.robomaster.com/article/4157), 2018
7. [Beginner guide to parsing referee system serial data in C](https://bbs.robomaster.com/article/6326), 2019
8. [ZLLC RM2027 firmware framework on STM32H723 with FreeRTOS](https://github.com/ZLLC-NEUQ/ZLLC_2027), Mosasaurus (Northeastern University at Qinhuangdao), 2027
9. [WOD Client repository, which holds the official 2026 protocol V1.3.1 as a Chinese PDF](https://github.com/Zsdhak1/robomaster-custom-client), 2026
10. [RoboMaster UI-Studio: browser-based client UI designer and simulator](https://github.com/youyucat/RoboMaster-UI-Studio), 2027
11. [Referee client UI designer (NUAA): guides to generating and deploying the C code](https://bbs.robomaster.com/article/580951), Nanjing University of Aeronautics and Astronautics, 2026
12. [RM2026 radar station decoder for enemy-data radio signals, using two Pluto SDRs](https://bbs.robomaster.com/article/1941833), EGA (Fudan University), 2026
13. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
14. [Aurora RM2026 hero custom client with dual video feeds](https://bbs.robomaster.com/article/1936344), Aurora (Jiangsu University), 2026
15. [Alliance Terminal: custom operator client with MQTT control and HEVC video](https://github.com/Alliance-Algorithm/Alliance-Terminal), Alliance (Nanjing University of Science and Technology), 2027
16. [Jilin University TARS_Go Hero Mechanical Design Report (RM2023)](https://bbs.robomaster.com/article/9447), 2023
17. [North China Univ. of Science and Technology Horizon Engineer Robot Technical Report (RM2024)](https://bbs.robomaster.com/article/9676), 2024
18. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
19. [RM2027 custom client protocol backend with MQTT broker and video link](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend), Transistor (Beihang University), 2027
20. [Aurora Client: RM2026 custom operator client for Linux with low-latency video](https://github.com/asterShining/Robomaster_Aurora_Client), 2026
21. [How to draw custom client UI through the referee system](https://bbs.robomaster.com/article/8163), 2021
22. [RM2027 match server simulator for custom client testing](https://github.com/Z1396/rm2027-sim-server-main), 2027
23. [RMUC 2026 finals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970801), 2026

</details>

<sub>Written from 750 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
