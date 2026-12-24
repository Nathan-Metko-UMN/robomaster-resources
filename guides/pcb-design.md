# Designing your own boards

[Home](../README.md) › [Guides](README.md)

**In short:** Start with a small board, such as a power meter that sits in a battery cable. Horizon (North China University of Science and Technology) and PIP (Beijing University of Technology) both published 2026 versions using the INA226 current sensor chip<sup>[1](https://bbs.robomaster.com/article/1451143) [2](https://bbs.robomaster.com/article/1969272)</sup>. Review the power circuit hardest: RoboPioneers (China University of Petroleum, East China) traced most of its 2024 controller failures to the buck (step-down) converter<sup>[3](https://bbs.robomaster.com/wiki/20223328/804664)</sup>. Solder and test the power section before fitting the main chip<sup>[4](https://bbs.robomaster.com/article/760947)</sup>.

## Check these before you order

1. Prove any new function on a development board first<sup>[5](https://bbs.robomaster.com/wiki/697214/7838)</sup>.
2. Agree on size, mounting holes and functions with the mechanical and control groups<sup>[5](https://bbs.robomaster.com/wiki/697214/7838) [6](https://bbs.robomaster.com/article/9423)</sup>.
3. Check each chip's voltage rating and package, then copy the datasheet's typical circuit<sup>[7](https://bbs.robomaster.com/article/43609)</sup>.
4. Check every footprint (a part's pad pattern) by hand, including converted library parts<sup>[8](https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide) [9](https://github.com/uPesy/easyeda2kicad.py)</sup>.
5. Before routing, have the schematic designer check footprints and connector signals<sup>[10](https://bbs.robomaster.com/article/5303)</sup>.
6. Fix all DRC (layout rule) errors. Then run DFM, a check against factory limits that DRC misses<sup>[11](https://bbs.robomaster.com/article/9638)</sup>.
7. Print author, date and version on the board<sup>[5](https://bbs.robomaster.com/wiki/697214/7838)</sup>.
8. Export Gerber and drill files, plus a parts list and a [pick-and-place file](https://www.pcbway.com/assembly-file-requirements.html) if the factory assembles the board. Compare factories, prices and US duty in [Buying parts](buying-parts.md#where-to-buy).

For a first version, two layers of 1 oz copper are easy to cut and rewire. ARTINX (SUSTech) prototypes its power board this way and moves to four layers after robot tests<sup>[12](https://bbs.robomaster.com/article/55220)</sup>.

## Circuits to start from

| Job | Start with | Reported numbers | Watch out for |
|---|---|---|---|
| Protect 24 V input | Reverse-polarity protection, overvoltage cutoff, soft start | FYT (Central South University): 28 V example cutoff, about 30 ms start<sup>[13](https://bbs.robomaster.com/article/1969302)</sup> | Measure battery voltage after protection<sup>[13](https://bbs.robomaster.com/article/1969302)</sup> |
| 24 V to 5 V | MP9943 buck | 3 A<sup>[14](https://bbs.robomaster.com/wiki/36756457/1645627)</sup> | For servos, use MP9943A or LMR51430XF<sup>[15](https://bbs.robomaster.com/article/1659023)</sup> |
| 5 V to 3.3 V | LP5907 linear regulator, low noise<sup>[16](https://bbs.robomaster.com/wiki/21501260/849914) [17](https://bbs.robomaster.com/wiki/36418838/1640195)</sup> | None reported | Overheated with an STM32F334; a buck took over the digital supply<sup>[18](https://bbs.robomaster.com/article/17423)</sup> |
| Measure current | INA226 and 2 mΩ shunt (sense resistor) | About 1.8 W calculated loss at 30 A<sup>[2](https://bbs.robomaster.com/article/1969272)</sup> | Run separate sense traces from the shunt<sup>[19](https://bbs.robomaster.com/wiki/36259839/1680069) [20](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf)</sup> |

Check the current manual, because rules change by season. For 2027 42 mm modules, teams are working on isolated power and isolated CAN, the robot's data bus<sup>[21](https://bbs.robomaster.com/wiki/93338328/2184779) [22](https://bbs.robomaster.com/wiki/79476243/2198830)</sup>.

## Layout numbers to aim for

- **Trace width:** 1 oz copper carries 2.3 A at 1 mm and 4 A at 2 mm for a 10 °C rise. For large currents, plan on half that<sup>[10](https://bbs.robomaster.com/article/5303)</sup>.
- **High current:** use copper bars, terminals or cable, not through-hole solder joints<sup>[23](https://bbs.robomaster.com/article/1884263)</sup>. One 2 oz board simulated at about 141 °C at 30 A<sup>[24](https://bbs.robomaster.com/article/2290127)</sup>.
- **Ground:** on two layers, make one side a full ground plane<sup>[10](https://bbs.robomaster.com/article/5303)</sup>. FYT's four-layer order is signal, ground, power, signal<sup>[13](https://bbs.robomaster.com/article/1969302)</sup>.
- **Buck and other switching circuits:** put 100 nF capacitors closest to the MOSFETs (power transistors), then 10 uF. Keep the current loop small<sup>[25](https://bbs.robomaster.com/wiki/4580/54127) [3](https://bbs.robomaster.com/wiki/20223328/804664)</sup>.
- **CAN and USB:** route each as a differential pair, two matched traces side by side<sup>[26](https://github.com/rm-controls/rm_usb2can) [27](https://bbs.robomaster.com/wiki/78984133/1975146)</sup>.
- **IMU (motion sensor):** keep it away from heat and cut slots around it<sup>[13](https://bbs.robomaster.com/article/1969302) [28](../translations/embedded/dart-drone-control/bit-fpga-dart-controller-report-2026/bit-fpga-dart-controller-report-2026.pdf)</sup>.
- **M3 holes:** leave a 6 mm keep-out to prevent shorts to carbon plates<sup>[29](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource)</sup>.

## Assemble and test in this order

For chips with pads underneath, use solder paste and a hot plate. One team had no success with hot air<sup>[30](https://bbs.robomaster.com/article/714423) [31](https://bbs.robomaster.com/article/1884424)</sup>.

1. Fit only the power section. Inspect for cold joints and bridges<sup>[4](https://bbs.robomaster.com/article/760947) [27](https://bbs.robomaster.com/wiki/78984133/1975146)</sup>.
2. With power off, check input and supplies for shorts<sup>[32](../translations/electrical/debug-tools/bjut-pip-power-meter-docs-2026/bjut-pip-power-meter-docs-2026.pdf) [33](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf)</sup>.
3. Power up and measure each supply. Langya (HUST) listed 5 V ±0.05 V in 2023<sup>[33](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf) [34](https://bbs.robomaster.com/article/9458)</sup>.
4. Check ripple on an oscilloscope. One 2026 specification asks for under 50 mV<sup>[33](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf) [35](https://bbs.robomaster.com/wiki/26543070/1132120)</sup>.
5. Fit the remaining parts, then test every port and bus<sup>[4](https://bbs.robomaster.com/article/760947) [34](https://bbs.robomaster.com/article/9458)</sup>.
6. Trip the protection. SRM (Shanghai University) plans 10 trials each of short circuit, overcurrent and reverse connection<sup>[36](https://bbs.robomaster.com/wiki/81046149/2134931)</sup>.
7. Run it for a long time before robot use. OmniX (XJTLU) lists a 24-hour run<sup>[5](https://bbs.robomaster.com/wiki/697214/7838) [37](https://bbs.robomaster.com/article/1914397)</sup>.

## Failures teams hit, and fixes

| Symptom | Reported cause | Fix |
|---|---|---|
| PMOS power switch shorted when turned off at 20.3 A | Resistors discharged its gate too slowly<sup>[38](https://bbs.robomaster.com/wiki/36312070/1638381)</sup> | Planned: transistor for fast turn-off<sup>[38](https://bbs.robomaster.com/wiki/36312070/1638381) [22](https://bbs.robomaster.com/wiki/79476243/2198830)</sup> |
| Buck sometimes does not start | Floating SHDN (shutdown) pin | 10 kΩ pull-up<sup>[2](https://bbs.robomaster.com/article/1969272)</sup> |
| MOSFET driver chips burn | Oversized current loop | New layout, 0.35 A resettable fuse<sup>[39](https://bbs.robomaster.com/article/723414)</sup> |
| Converter oscillates | Suspected fake driver chips<sup>[25](https://bbs.robomaster.com/wiki/4580/54127)</sup> | Buy established brands<sup>[40](../translations/electrical/wireless-charging/sustech-wireless-charging-2026/sustech-wireless-charging-2026.pdf)</sup> |
| Controller burns on USB | USB 5 V fights onboard 5 V | Power selection circuit<sup>[41](https://bbs.robomaster.com/article/761042)</sup> |
| Main chip dies when debugger is plugged or unplugged | Not proven | Planned: surge diodes, capacitors, series resistors<sup>[42](https://bbs.robomaster.com/article/9137)</sup> |

## Read next

- **[XT30/XT60 Color-Screen Power Meter: Hardware and Software Docs, BJUT PIP (RM2026)](../translations/electrical/debug-tools/bjut-pip-power-meter-docs-2026/bjut-pip-power-meter-docs-2026.pdf)** `EN`: Best first read: a complete small board in English, with part choices, layout advice, known faults and post-solder checks.
- **[ECAT2CAN EtherCAT-to-CAN Module Open-Source Report (HKUST Guangzhou, PnX)](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf)** `EN`: English report with a clear bring-up order for a new board, from short check to crystal start-up.
- **[Avalon: bidirectional supercapacitor power manager in KiCad](https://github.com/YassineBakkali/Avalon_HW)** `EN`: English KiCad repository of a supercapacitor power manager, useful as an editable power board example.
- **[Huawei PCB Design Specification Q/DKBA-Y004-1999](https://bbs.robomaster.com/article/5303)**: Trace current table, layer count guidance and placement rules (Chinese, 1999 standard).
- **[How TDT runs its hardware group: PCB rules, training, modular boards](https://bbs.robomaster.com/wiki/697214/7838)**: How TDT handles version marking, work with mechanical members, training and staged board tests (Chinese).
- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: English translation of FYT's full RM2026 engineer robot report, for seeing boards in the context of a whole robot.

<details><summary>Sources (42)</summary>

1. [RM2026 inline power meter with CAN and serial output](https://bbs.robomaster.com/article/1451143), Horizon (North China University of Science and Technology), 2026
2. [XT30/XT60 inline power meter with color screen and CAN output](https://bbs.robomaster.com/article/1969272), PIP (Beijing University of Technology), 2026
3. [RPS 2025 self-made electronics: STM32F405 controller and modules](https://bbs.robomaster.com/wiki/20223328/804664), RoboPioneers (China University of Petroleum, East China), 2025
4. [Compact Ethernet switch that powers two MID-360 LiDARs](https://bbs.robomaster.com/article/760947), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
5. [How TDT runs its hardware group: PCB rules, training, modular boards](https://bbs.robomaster.com/wiki/697214/7838), TDT (Northeastern University, China), 2021
6. [China University of Petroleum (East China) RPS Team Season Summary (2023)](https://bbs.robomaster.com/article/9423), 2023
7. [Learning roadmap for new electrical team members](https://bbs.robomaster.com/article/43609), Stellaris (Guilin University of Technology), 2024
8. [Hardware group learning guide with the RM hardware QQ group](https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide), 2024
9. [easyeda2kicad: convert LCSC and EasyEDA parts to KiCad libraries](https://github.com/uPesy/easyeda2kicad.py), 2026
10. [Huawei PCB Design Specification Q/DKBA-Y004-1999](https://bbs.robomaster.com/article/5303), 2019
11. [PCB design for manufacturing (DFM): what it catches that DRC does not](https://bbs.robomaster.com/article/9638), DynamicX (Guangdong University of Technology), 2025
12. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
13. [STM32H723 controller board with overvoltage and reverse-polarity protection](https://bbs.robomaster.com/article/1969302), FYT (Central South University), 2026
14. [STM32H723 main board and solid-state relay for an engineer robot](https://bbs.robomaster.com/wiki/36756457/1645627), Critical HIT (Harbin Institute of Technology, Shenzhen), 2026
15. [RM2026 STM32H723 main controller board with separate IMU board](https://bbs.robomaster.com/article/1659023), Critical HIT (Harbin Institute of Technology, Shenzhen), 2026
16. [Storm in-house controller board family (STM32F405, F407, H723)](https://bbs.robomaster.com/wiki/21501260/849914), Storm (University of Emergency Management), 2026
17. [Storm RM2026 infantry: serial-leg balancing robot design and validation](https://bbs.robomaster.com/wiki/36418838/1640195), Storm (University of Emergency Management), 2026
18. [RM2024 four-switch supercapacitor controller on STM32F334](https://bbs.robomaster.com/article/17423), Critical HIT (Harbin Institute of Technology, Shenzhen), 2024
19. [Engineer robot wiring and chassis power distribution board](https://bbs.robomaster.com/wiki/36259839/1680069), FYT (Central South University), 2026
20. [Supercapacitor Technical Report, Team Pacific Spirit (RM2024)](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf), 2026
21. [RMUC 2027 heavy robot: requirements, design options and risks](https://bbs.robomaster.com/wiki/93338328/2184779), Zhuxi (Xiangtan University), 2027
22. [RM2027 heavy robot design: merged hero and engineer](https://bbs.robomaster.com/wiki/79476243/2198830), SuperPower (Tongji University), 2027
23. [Accident report: capacitor bank short in an electromagnetic dart launcher](https://bbs.robomaster.com/article/1884263), SPR (China University of Petroleum, Beijing), 2026
24. [30 A soft-start and reverse-polarity board for DJI Matrice 4D batteries](https://bbs.robomaster.com/article/2290127), Cyclone Team (Qilu Institute of Technology), 2027
25. [HKUST ENTERPRIZE RM2024 Supercapacitor Controller: Full Hardware and Software Report V1.1](https://bbs.robomaster.com/wiki/4580/54127), 2024
26. [USB-to-CAN, UART and DBUS adapter boards for Intel NUC and x86 computers](https://github.com/rm-controls/rm_usb2can), DynamicX (Guangdong University of Technology), 2023
27. [New member training stages, tasks and pass criteria](https://bbs.robomaster.com/wiki/78984133/1975146), Qiqi (Shandong University of Technology), 2027
28. [BIT DreamChaser FPGA Guided Dart Controller Technical Report (RM2026)](../translations/embedded/dart-drone-control/bit-fpga-dart-controller-report-2026/bit-fpga-dart-controller-report-2026.pdf), DreamChaser, 2026
29. [RM2025 supercapacitor control board v5.5 with 98.2% peak efficiency](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource), PnX (Hong Kong University of Science and Technology, Guangzhou), 2025
30. [Lightweight 19 V 120 W mini PC buck module (TMI3351)](https://bbs.robomaster.com/article/714423), WINGS OF DREAM (Harbin Engineering University), 2025
31. [RM2026 MP2639C battery charge and discharge board for guided darts](https://bbs.robomaster.com/article/1884424), HERO (Harbin Institute of Technology, Weihai), 2026
32. [XT30/XT60 Color-Screen Power Meter: Hardware and Software Docs, BJUT PIP (RM2026)](../translations/electrical/debug-tools/bjut-pip-power-meter-docs-2026/bjut-pip-power-meter-docs-2026.pdf), PIP, 2026
33. [ECAT2CAN EtherCAT-to-CAN Module Open-Source Report (HKUST Guangzhou, PnX)](../translations/electrical/communication/hkustgz-pnx-ethercat-to-can-module/hkustgz-pnx-ethercat-to-can-module.pdf), PnX, 2026
34. [HUST Langya (Wolf Fang) RM2023 Engineer Robot Technical Report](https://bbs.robomaster.com/article/9458), 2023
35. [RM2026 hero design options for step-climbing chassis](https://bbs.robomaster.com/wiki/26543070/1132120), Zhuxi (Xiangtan University), 2026
36. [SRM 2027 heavy robot design: lift chassis, six-axis arm, swappable 42 mm shooter](https://bbs.robomaster.com/wiki/81046149/2134931), SRM (Shanghai University), 2027
37. [OmniCtrl 2 Pro: STM32H723 robot and drone main board with 4 CAN FD ports](https://bbs.robomaster.com/article/1914397), OmniX (XJTLU Entrepreneur College, Taicang), 2026
38. [RM2026 engineer wiring and power distribution (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638381), SuperPower (Tongji University), 2026
39. [RM2025 supercapacitor controller using the STM32G4 FMAC filter](https://bbs.robomaster.com/article/723414), IMCA (Wuyi University), 2025
40. [SUSTech ARTINX Wireless Charging Module Design and Quick Start (RM2026)](../translations/electrical/wireless-charging/sustech-wireless-charging-2026/sustech-wireless-charging-2026.pdf), ARTINX, 2026
41. [Dongguan University of Technology ACE: 2025 Engineer Robot Technical Report](https://bbs.robomaster.com/article/761042), 2025
42. [Xidian University IRobot: Full Technical Report (2022)](https://bbs.robomaster.com/article/9137), 2022

</details>

<sub>Written from 454 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
