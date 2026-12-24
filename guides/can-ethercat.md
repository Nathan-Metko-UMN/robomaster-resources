# CAN, EtherCAT and wireless links

[Home](../README.md) › [Guides](README.md)

**In short:** Run motors on classic CAN, the two-wire bus that carries motor commands and feedback, at 1 Mbps<sup>[1](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester)</sup>. Keep calculated bus load within 80%, and add a bus or lower message rates if you go over<sup>[2](https://bbs.robomaster.com/article/557395) [3](https://bbs.robomaster.com/article/1883510) [4](https://bbs.robomaster.com/article/1882732)</sup>. Connect the vision computer over USB serial, as SuperPower (Tongji) did in 2025 when it replaced a USB-CAN adapter<sup>[5](https://github.com/TongjiSuperPower/sp_vision_25)</sup>. Consider EtherCAT (real-time Ethernet) only if a PC must control many motors directly.

## Plan each CAN bus for 80% load or less

- **DJI motors, 1 kHz feedback:** four per bus is comfortable, six use about 70%, and eight nearly fill it<sup>[6](https://github.com/ffx128/-c-M3508-M2006-GM6020-)</sup>.
- **DAMIAO motors, 1 kHz:** plan three per classic CAN bus<sup>[7](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf) [8](https://bbs.robomaster.com/wiki/36312070/1638380)</sup>.
- **Other mixes:** add command and feedback frames (messages) per second, multiply by 111 to 135 bits, and divide by 1,000,000. Real load will be higher<sup>[9](https://github.com/Thornbots/MCBV3)</sup>.
- **Over budget:** NOTOS (Nanfang College) had a shaking arm with more than six motors on one bus. Going from 1 kHz to 500 Hz and queueing messages fixed it<sup>[4](https://bbs.robomaster.com/article/1882732)</sup>.

Delay jumps before the bus is full. In USB-CAN tests by WEILAI (Qingdao), the worst delay was 0.68 ms at 80% load, 3.4 ms at 90% and 40.5 ms at 94%<sup>[10](https://bbs.robomaster.com/article/1892262)</sup>.

## Pick a link for each job

Test setups differ, so do not rank links by these delays.

| Link | Use it for | Reported numbers | Watch out for |
|---|---|---|---|
| Classic CAN | Motors, short board messages | Plan 7-8 frames per ms<sup>[11](https://bbs.robomaster.com/article/55220)</sup> | 8 bytes per frame<sup>[12](https://bbs.robomaster.com/wiki/36418838/1670911)</sup> |
| CAN FD (newer CAN, longer frames) | Many DAMIAO motors | COD (USTL) ran six on one bus<sup>[7](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf)</sup> | Trident's test tool keeps DJI motors on classic CAN<sup>[13](https://github.com/trident-rm/can-bus-bench)</sup> |
| USB serial | Vision computer to board | 0.273 ms average round trip, custom driver<sup>[14](https://bbs.robomaster.com/wiki/78919082/1980386)</sup> | Port name can change after a reset<sup>[15](https://github.com/RM-ITL/Auto_aim)</sup> |
| UART (basic serial pins) | Simple vision link | 44-byte frames at about 1,000 Hz<sup>[16](https://github.com/shaolongye7-oss/cod_vision)</sup> | Frames can merge or split<sup>[17](https://bbs.robomaster.com/article/54198)</sup> |
| RS485 (noise-resistant serial) | Boards linked through a slip ring (rotating joint) | Up to 4.8M, loss under 0.09%<sup>[18](https://github.com/hkustenterprize/RM2024-MainControlBoard)</sup> | Needs a send queue to stop collisions<sup>[19](https://bbs.robomaster.com/article/9686)</sup> |
| USB-CAN adapter | PC driving a few motors | 0.47 ms average in a bench test<sup>[10](https://bbs.robomaster.com/article/1892262)</sup> | Delay spikes near full load<sup>[10](https://bbs.robomaster.com/article/1892262)</sup> |
| EtherCAT | PC driving many motors | 0.241 ms average round trip, one device<sup>[20](https://github.com/AIMEtherCAT/EcatV2_Master)</sup> | About 4,000 yuan, against 200 for STM32 control<sup>[21](https://bbs.robomaster.com/wiki/24232688/868900)</sup> |
| ESP-NOW radio | Practice equipment | 250 bytes per packet<sup>[22](https://bbs.robomaster.com/article/716388)</sup> | Add acknowledgment and resend<sup>[23](https://bbs.robomaster.com/wiki/91166/21094)</sup> |

EtherCAT has survived a season: one PnX (HKUST Guangzhou) module ran up to 12 DAMIAO and 4 M3508 motors at 1 kHz<sup>[24](https://bbs.robomaster.com/article/1345989)</sup>.

The 2025 rules banned wireless devices on robots except the remote control, referee system and wireless charging<sup>[25](https://bbs.robomaster.com/article/714992)</sup>. Check the current manual before fitting any radio.

## Bring up a new CAN bus in seven steps

1. Give every motor a unique feedback ID. DJI GM6020 IDs 1-4 clash with M3508/M2006 IDs 5-8 on one bus<sup>[26](https://github.com/wbz2006/RM-MotorBench)</sup>.
2. Set the terminators (120 ohm end resistors). With one RoboMaster C board (DJI's controller), switch on exactly one motor controller terminator per bus<sup>[27](https://bbs.robomaster.com/article/713537)</sup>.
3. Power off and measure CAN_H to CAN_L. About 60 ohms is right, 120 means a break or missing terminator, and a few ohms means a short<sup>[27](https://bbs.robomaster.com/article/713537)</sup>.
4. On STM32H7 chips, open the FDCAN settings in STM32CubeMX. Set Std Filters Nbr to at least 1, and Rx FIFO0 and Tx FIFO queue elements to 8; zeros block messages<sup>[28](https://bbs.robomaster.com/article/1459388)</sup>.
5. Count feedback from each motor. Well below the configured rate, such as 1,000 frames per second, means a missing motor or a full bus<sup>[9](https://github.com/Thornbots/MCBV3)</sup>.
6. Restart the bus after bus-off, when errors make the controller disconnect. ZLLC (NEU Qinhuangdao) retries every 100 ms<sup>[29](https://github.com/ZLLC-NEUQ/ZLLC_2027)</sup>.
7. Unplug the command link and check that motors stop. One two-board project zeroes targets after 100 ms<sup>[30](https://github.com/lee888-88/Summer-Task-1)</sup>.

## Fix these common faults

- **Bus errors after adding modules:** several power meters, each with a terminator, caused severe errors. Keep two terminators per bus<sup>[31](https://bbs.robomaster.com/article/1451143) [27](https://bbs.robomaster.com/article/713537)</sup>.
- **Merged serial packets:** do not treat a pause as the end of a packet. Store bytes in a ring buffer and search for the frame header<sup>[32](https://bbs.robomaster.com/wiki/13136008/637003)</sup>.
- **Shifted serial data:** add a CRC (error check) to each packet, as ARTINX (SUSTech) did<sup>[33](https://bbs.robomaster.com/wiki/20260548/809856)</sup>.
- **Lost USB port:** write a Linux udev rule, which gives the device a fixed name<sup>[15](https://github.com/RM-ITL/Auto_aim) [34](https://github.com/wlc2452282501/QYG_vision)</sup>.
- **Python drops CAN messages:** use C++ at high rates. At 5,000 frames per second Python lost 37% and C++ none; below about 1,000 both worked<sup>[35](https://github.com/DCLab-ITC/dclab_can_driver)</sup>.

## Read next

- **[CAN and CAN FD bus load calculator with wiring notes](https://bbs.robomaster.com/article/557395)**: Start here: a bus load calculator with worked examples and wiring notes, for planning before you wire.
- **[CAN bus bench: live bus load and packet loss tester for RoboMaster motors](https://github.com/trident-rm/can-bus-bench)** `EN`: English test tool that shows live bus load and packet loss for DJI and DAMIAO motors.
- **[CAN and FDCAN bit-timing calculator for STM32CubeMX](https://bbs.robomaster.com/article/1459388)**: Bit timing plus the CubeMX FDCAN settings that silently block messages when left at 0.
- **[ThornBots MCBV3: Taproot firmware for infantry, hero, sentry and engineer](https://github.com/Thornbots/MCBV3)** `EN`: English robot firmware with a CAN load estimate and per-motor feedback rate checks.
- **[ECAT2CAN EtherCAT-to-CAN Module Open-Source Report (HKUST Guangzhou, PnX)](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf)** `EN`: English report on a full EtherCAT-to-CAN module and why the team left USB; read it if a PC must drive many motors.
- **[candleLight_fw: USB-to-CAN adapter firmware for STM32](https://github.com/candle-usb/candleLight_fw)** `EN`: English USB-CAN adapter firmware, with notes on which STM32 chips cannot run it.

<details><summary>Sources (35)</summary>

1. [C Board tester for a single M2006/C610, M3508/C620 or GM6020](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester), 2026
2. [CAN and CAN FD bus load calculator with wiring notes](https://bbs.robomaster.com/article/557395), ironSpirit (Southwest Petroleum University), 2025
3. [RM2026 offset parallel wheel-legged robot firmware (hero and sentry)](https://bbs.robomaster.com/article/1883510), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
4. [Engineer arm firmware and bug notes from the 2026 Engineer Challenge](https://bbs.robomaster.com/article/1882732), NOTOS (Nanfang College Guangzhou), 2026
5. [Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25), SuperPower (Tongji University), 2025
6. [C board speed control for M3508, M2006 and GM6020 on one CAN bus, with PC tool](https://github.com/ffx128/-c-M3508-M2006-GM6020-), 2026
7. [COD Team General Control System for DM-MC02 (STM32H723), Liaoning Univ. of Sci. and Tech., 2025](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf), 2026
8. [RM2026 engineer firmware architecture on STM32 and FreeRTOS (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638380), SuperPower (Tongji University), 2026
9. [ThornBots MCBV3: Taproot firmware for infantry, hero, sentry and engineer](https://github.com/Thornbots/MCBV3), ThornBots (Rose-Hulman Institute of Technology), 2026
10. [Linux control framework for a 7-axis engineer arm, with no main MCU](https://bbs.robomaster.com/article/1892262), WEILAI (Qingdao University), 2026
11. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
12. [Storm RM2026 sentry: design trade-offs for a tunnel-capable folding robot](https://bbs.robomaster.com/wiki/36418838/1670911), Storm (University of Emergency Management), 2026
13. [CAN bus bench: live bus load and packet loss tester for RoboMaster motors](https://github.com/trident-rm/can-bus-bench), Trident RoboMaster, 2026
14. [RM2027 heavy robot design: modular 42 mm launcher options](https://bbs.robomaster.com/wiki/78919082/1980386), TARS Go (Jilin University), 2027
15. [ITL_Vision: ROS 2 auto-aim framework for all robot types](https://github.com/RM-ITL/Auto_aim), 2026
16. [cod_vision: Tongji sp_vision_25 auto-aim adapted to a UART link](https://github.com/shaolongye7-oss/cod_vision), 2026
17. [HKUST RM2024 high-speed serial link between STM32 and ROS 2](https://bbs.robomaster.com/article/54198), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
18. [RM2024 STM32G473 main control board with extension and debug boards](https://github.com/hkustenterprize/RM2024-MainControlBoard), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
19. [Using a FIFO transmit queue for slow serial links](https://bbs.robomaster.com/article/9686), 2024
20. [EcatV2 Master: ROS 2 EtherCAT master library](https://github.com/AIMEtherCAT/EcatV2_Master), AIM (University of Nottingham Ningbo China), 2026
21. [Hero chassis comparison: four swerve modules vs two swerve plus two passive wheels](https://bbs.robomaster.com/wiki/24232688/868900), AIM (University of Nottingham Ningbo China), 2026
22. [ESP32-S3 wireless UART link over ESP-NOW](https://bbs.robomaster.com/article/716388), TARS_Go (Jilin University), 2025
23. [Wireless practice power rune that scores hits with keyboard switches (PowerRune24)](https://bbs.robomaster.com/wiki/91166/21094), 3SE (Southeast University), 2024
24. [PnX EtherCAT to four-channel CAN module, hardware and firmware](https://bbs.robomaster.com/article/1345989), PnX (Hong Kong University of Science and Technology, Guangzhou), 2026
25. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.2.0](https://bbs.robomaster.com/article/714992), 2025
26. [RM-MotorBench: motor test bench for DJI A/C boards and Damiao MC02](https://github.com/wbz2006/RM-MotorBench), 2026
27. [Multimeter basics for robot wiring, CAN termination and slip ring checks](https://bbs.robomaster.com/article/713537), Stellaris (Guilin University of Technology), 2025
28. [CAN and FDCAN bit-timing calculator for STM32CubeMX](https://bbs.robomaster.com/article/1459388), 2026
29. [ZLLC RM2027 firmware framework on STM32H723 with FreeRTOS](https://github.com/ZLLC-NEUQ/ZLLC_2027), ZLLC (Northeastern University at Qinhuangdao), 2027
30. [Two-board gimbal and chassis training project on STM32F103](https://github.com/lee888-88/Summer-Task-1), 2026
31. [RM2026 inline power meter with CAN and serial output](https://bbs.robomaster.com/article/1451143), Horizon (North China University of Science and Technology), 2026
32. [RM2025 engineer firmware design: hierarchical state machine and arm control](https://bbs.robomaster.com/wiki/13136008/637003), South China Tiger (South China University of Technology), 2025
33. [Engineer robot test log and problem-fix record](https://bbs.robomaster.com/wiki/20260548/809856), ARTINX (Southern University of Science and Technology), 2025
34. [QYG auto-aim based on Tongji's 2025 code](https://github.com/wlc2452282501/QYG_vision), QYG (Guangzhou University), 2026
35. [ROS 2 CAN driver for RoboMaster C610/C620, VESC and DCLab boards](https://github.com/DCLab-ITC/dclab_can_driver), 2026

</details>

<sub>Written from 539 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
