# Power distribution and batteries

[Home](../README.md) › [Guides](README.md)

**In short:** Teams split 24 V through the referee power management module, the official box that lets referees cut power, into chassis, gimbal (aiming mount), shooter and mini PC branches<sup>[1](https://bbs.robomaster.com/wiki/34959/18498) [2](https://bbs.robomaster.com/wiki/24617704/868041)</sup>. Start with one battery, DJI's Center Board 2 for the motors and a separate regulated supply for the mini PC<sup>[3](https://bbs.robomaster.com/wiki/20204847/811048) [4](https://bbs.robomaster.com/article/1969149)</sup>. If a load is too big for its port, such as an engineer robot's arm, feed it from the battery through a relay that the port switches<sup>[5](https://bbs.robomaster.com/wiki/36312070/1638381) [6](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf) [7](../translations/mechanical/engineer/ustc-robowalker-engineer-report-2024/ustc-robowalker-engineer-report-2024.pdf)</sup>.

## Build it in this order

1. **Add up current.** Divide each device's power limit by 24 V. Size wires, connectors and copper traces to match, then compare with the limits below<sup>[8](https://bbs.robomaster.com/article/997969)</sup>.
2. **Set one connector rule.** Use XT60 plugs for batteries and high-current lines, and XT30 for ordinary branches. The female side always supplies power<sup>[9](https://bbs.robomaster.com/article/931709)</sup>.
3. **Regulate the mini PC.** Hard acceleration rebooted the sentry PC of HERO (HIT Weihai) on a step-down supply. The team moved to buck-boost, which can also raise voltage<sup>[10](https://bbs.robomaster.com/article/43211)</sup>.
4. **Add a soft-start board for DJI Matrice 4D batteries.** It limits the power-up surge, which can otherwise arc or trip protection<sup>[11](https://bbs.robomaster.com/article/2290127)</sup>. Keep that surge within 35 A per battery<sup>[12](https://bbs.robomaster.com/article/713040)</sup>.
5. **Use relays only for big loads.** The 2025 and 2027 rules allow battery-fed gimbals and 42 mm shooters if the matching port switches the relay<sup>[13](https://bbs.robomaster.com/article/714992) [4](https://bbs.robomaster.com/article/1969149)</sup>.
6. **Fuse the branches.** Lightning (Shanghai University of Electric Power) uses separate fuse holders<sup>[14](https://bbs.robomaster.com/wiki/25840632/899395)</sup>.
7. **Screw the module to heat-resistant material with airflow.** Avoid tape and 3D prints: a 2023 module's case reached about 70 C after 30 minutes at 20 A<sup>[13](https://bbs.robomaster.com/article/714992) [15](https://github.com/IIXIIII/RM_AutoAim)</sup>.

## Stay under these limits

Port values are for the PM02 module. Rules and hardware change by season, so check the current manual.

| Part | Continuous | Short peak | Watch out for |
|---|---|---|---|
| Chassis port | 10 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | 30 A under 0.5 s<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | Chassis, gimbal and shooter share 20 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> |
| Gimbal port | 10 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | 30 A under 0.5 s<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | Big arm swings overloaded it<sup>[7](../translations/mechanical/engineer/ustc-robowalker-engineer-report-2024/ustc-robowalker-engineer-report-2024.pdf)</sup> |
| Shooter port | 8 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | 30 A under 0.5 s<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | Shares the same 20 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> |
| Mini PC port | 6 A<sup>[16](https://bbs.robomaster.com/wiki/20204847/809902)</sup> | Not given | Regulate it separately<sup>[4](https://bbs.robomaster.com/article/1969149)</sup> |
| Center Board 2 | 30 A in, 15 A per output<sup>[3](https://bbs.robomaster.com/wiki/20204847/811048)</sup> | Not given | May not limit current<sup>[17](https://bbs.robomaster.com/article/8737)</sup> |
| TB47S/TB48S battery | 22.5 A<sup>[18](https://bbs.robomaster.com/wiki/697214/9606)</sup> | TB48: 40 A for 3 s<sup>[18](https://bbs.robomaster.com/wiki/697214/9606)</sup> | TB48 cutoff is 18 V<sup>[18](https://bbs.robomaster.com/wiki/697214/9606)</sup> |
| Matrice 4D battery | 27 A advised<sup>[12](https://bbs.robomaster.com/article/713040)</sup> | 60 A advised<sup>[12](https://bbs.robomaster.com/article/713040)</sup> | Tripped near 40 A after 10 s<sup>[19](https://bbs.robomaster.com/article/445445)</sup> |

## Handle batteries safely

- Turn on the battery, then the holder switch. Reverse this to shut down, and never remove a live battery<sup>[20](../translations/electrical/wiring/tup-control-supplies-usage/tup-control-supplies-usage.pdf)</sup>.
- If a Matrice 4D trips at power-on, stop. Repeated tries can ruin it<sup>[21](https://bbs.robomaster.com/article/713040)</sup>.
- Add a retaining plate, because worn latches let batteries fly out<sup>[22](https://bbs.robomaster.com/article/9677)</sup>.
- Store unused packs at 3.7 to 3.8 V per cell<sup>[23](https://bbs.robomaster.com/article/1062)</sup>.
- Retire a TB47 or TB48 with any cell below 3 V<sup>[24](https://bbs.robomaster.com/article/9289)</sup>.
- For 2027 hero, standard and sentry robots, do not use other makers' lithium batteries<sup>[4](https://bbs.robomaster.com/article/1969149)</sup>.

## Avoid these wiring mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Power switch on the ground side | Current returns through signal wires and can destroy controllers<sup>[5](https://bbs.robomaster.com/wiki/36312070/1638381)</sup> | Switch the positive side<sup>[5](https://bbs.robomaster.com/wiki/36312070/1638381)</sup> |
| Relay controlled from the chassis distribution board | Leftover supercapacitor charge kept it closed after a referee cut-off<sup>[25](https://github.com/WilliamGwok/RP_HERO)</sup> | Control it straight from the module, using the matching port<sup>[25](https://github.com/WilliamGwok/RP_HERO) [4](https://bbs.robomaster.com/article/1969149)</sup> |
| Long, thin joint motor wires | Motors lost voltage while the capacitor board still read 21 V<sup>[26](https://bbs.robomaster.com/article/1936347)</sup> | Use short 16AWG wires<sup>[26](https://bbs.robomaster.com/article/1936347)</sup> |
| Braking friction wheels (ball launchers) hard | Returned energy can burn devices<sup>[27](https://bbs.robomaster.com/article/43411)</sup> | Slow them gradually<sup>[28](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf) [27](https://bbs.robomaster.com/article/43411)</sup> |

## Test before a match

- **Voltage sag:** Spin friction wheels at full speed while accelerating hard. The mini PC must not reboot<sup>[29](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
- **Cut-off:** Shut down, then check every port with a multimeter. A faulty module kept a 2026 engineer powered while its lights looked normal<sup>[30](https://bbs.robomaster.com/article/1970800)</sup>.
- **Leftover power:** Switch the battery off and confirm the robot goes dead. A buffer capacitor can keep it moving for over 5 seconds<sup>[31](https://bbs.robomaster.com/article/1884440)</sup>.
- **Heat:** Run the mini PC supply for 30 minutes. HERO's reached 78 C without a fan and about 50 C with one<sup>[32](https://bbs.robomaster.com/article/716396)</sup>.

## Read next

- **[Referee power management module PM02: official specs, manual and CAD](https://bbs.robomaster.com/wiki/20204847/809902)**: Official PM02 current limits, manual and CAD. Read this first to plan loads and mounting.
- **[DJI Matrice 4D battery (RoboMaster's 2025 pack): manuals and safe current limits](https://bbs.robomaster.com/article/713040)**: Matrice 4D current limits and rules for series, parallel and power-up.
- **[19 V mini PC power module built on the MP2980 buck-boost](https://bbs.robomaster.com/article/43211)**: Why mini PCs reboot or burn out, and a match-tested buck-boost supply.
- **[RM2026 engineer wiring and power distribution (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638381)**: 2026 engineer wiring plan that compares relay circuits and shows load tests.
- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: English engineer report with an arm fed from a second battery through a relay.
- **[Wireless Switch Power Meter User Manual V2.0.0 (CUIT, Hyacinth)](../translations/electrical/debug-tools/cuit-hyacinth-wireless-power-meter/cuit-hyacinth-wireless-power-meter.pdf)** `EN`: English user manual for a wireless power switch with a built-in power meter.

<details><summary>Sources (32)</summary>

1. [PIE 2024 sentry electronics: HPM6750 controller and supercapacitor module](https://bbs.robomaster.com/wiki/34959/18498), PIE (Capital Normal University), 2024
2. [SuperPower RM2026 season plan: hero robot shooter and chassis trade-offs](https://bbs.robomaster.com/wiki/24617704/868041), SuperPower (Tongji University), 2026
3. [ESC Center Board 2: official specs, trilingual manual and CAD](https://bbs.robomaster.com/wiki/20204847/811048), 2025
4. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
5. [RM2026 engineer wiring and power distribution (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638381), SuperPower (Tongji University), 2026
6. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
7. [Engineer Robot Technical Document, USTC RoboWalker (2024)](../translations/mechanical/engineer/ustc-robowalker-engineer-report-2024/ustc-robowalker-engineer-report-2024.pdf), 2024
8. [Robot Wiring and Cable Routing Standard (Civil Aviation University of China, 2025)](https://bbs.robomaster.com/article/997969), Triple i, 2025
9. [Hardware Wiring Standard: Wire Gauges, XT Connectors, Soldering (Tiangong University, 2025)](https://bbs.robomaster.com/article/931709), Triple i, 2025
10. [19 V mini PC power module built on the MP2980 buck-boost](https://bbs.robomaster.com/article/43211), HERO (Harbin Institute of Technology, Weihai), 2024
11. [30 A soft-start and reverse-polarity board for DJI Matrice 4D batteries](https://bbs.robomaster.com/article/2290127), Qixuan (Qilu Institute of Technology), 2027
12. [DJI Matrice 4D battery (RoboMaster's 2025 pack): manuals and safe current limits](https://bbs.robomaster.com/article/713040), 2025
13. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.2.0](https://bbs.robomaster.com/article/714992), 2025
14. [Infantry design trade-offs: omni-wheel vs swerve chassis (Lightning 2026)](https://bbs.robomaster.com/wiki/25840632/899395), Lightning (Shanghai University of Electric Power), 2026
15. [RoboMaster 2023 University Series Robot Building Specifications Manual V1.0](https://github.com/IIXIIII/RM_AutoAim), 2025
16. [Referee power management module PM02: official specs, manual and CAD](https://bbs.robomaster.com/wiki/20204847/809902), 2025
17. [Wuhan Univ. of Sci. & Tech. Chongshi: RMUT 2022 Engineer Mining Season Plan](https://bbs.robomaster.com/article/8737), 2021
18. [Using DJI TB47/TB48 batteries safely on drones (RMU 2024 round table)](https://bbs.robomaster.com/wiki/697214/9606), 2024
19. [DJI Matrice 4D battery in RoboMaster: protection limits and start-up faults](https://bbs.robomaster.com/article/445445), Critical HIT (Harbin Institute of Technology, Shenzhen), 2025
20. [TUP Embedded Control Supplies Usage Rules, Shenyang Aerospace University](../translations/electrical/wiring/tup-control-supplies-usage/tup-control-supplies-usage.pdf), TUP, 2025
21. [DJI Matrice 4D Battery: Short-Circuit Protection with Large Capacitive Loads (RM Note)](https://bbs.robomaster.com/article/713040), 2025
22. [Foshan University Awakening Lion: RM2024 engineer robot technical report](https://bbs.robomaster.com/article/9677), 2024
23. [LiPo battery care for beginners: swelling, charging and storage](https://bbs.robomaster.com/article/1062), 2015
24. [Community Guide to DJI TB47/TB48 Smart Batteries V2.4 (2024)](https://bbs.robomaster.com/article/9289), 2024
25. [RP team 2023 hero robot season summary: wiring, chassis, gimbal and shooter control](https://github.com/WilliamGwok/RP_HERO), 2024
26. [Zhejiang University Hello World Team RM2026 Buffer Capacitor Control Design](https://bbs.robomaster.com/article/1936347), Hello World, 2026
27. [Harbin Engineering University Aerial Robot Report V1.4 (RM2024)](https://bbs.robomaster.com/article/43411), 2025
28. [RMUC 2026 Qiongsun Drone Technical Design V1.1 (Zhongkai University, QiDian)](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf), QiDian, 2026
29. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
30. [RMUC 2026 regionals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970800), 2026
31. [Xi'an Jiaotong University Duxing: RM2026 joint motor buffer capacitor and controller](https://bbs.robomaster.com/article/1884440), 2026
32. [MP2980 buck-boost supply for onboard computers (19 V, 6.8 A)](https://bbs.robomaster.com/article/716396), HERO (Harbin Institute of Technology, Weihai), 2025

</details>

<sub>Written from 373 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
