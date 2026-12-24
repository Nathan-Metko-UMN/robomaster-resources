# Radar station

[Home](../README.md) › [Guides](README.md)

**In short:** Radar is a fixed station in RMUC, DJI's full championship, that reports enemy positions to the referee system. No ARC 2027 event has a radar ([what changes at ARC](arc-open-designs.md#what-to-change-in-a-chinese-design)). Accurately marked robots then take extra damage. The strongest 2026 teams took positions mainly from the information wave, a radio broadcast of enemy data, and kept cameras or LiDAR (a laser scanner) as backup<sup>[1](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource) [2](https://github.com/JNU-SHARK/shark-radar-system) [3](https://bbs.robomaster.com/article/1970119)</sup>. Start with one camera and open code, then add a software-defined radio (SDR, a receiver you program), and add LiDAR only if the camera is not accurate enough.

## Build in this order

1. **Run open camera code.** Ultra (Chengdu University) built its first radar on PFA's code<sup>[4](https://github.com/NGC2237plus/ultra_radar)</sup>. HKUST's code also handles slopes and needs only 6 marked field points<sup>[5](https://github.com/trident-rm/RM2026_Radar_Algorithm)</sup>.
2. **Test it in a small space.** For flat-ground code, about 5 x 5 m and 4 measured markers are enough<sup>[4](https://github.com/NGC2237plus/ultra_radar)</sup>.
3. **Try radio decoding without hardware.** TCR (Xiamen University Tan Kah Kee College) publishes real 2026 match recordings<sup>[1](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource)</sup>.
4. **Buy an SDR with gigabit Ethernet and separate power.** USB 2.0-only boards can drop data or disconnect<sup>[6](https://github.com/JNU-SHARK/shark-radar-radio)</sup>.
5. **Test with a second SDR as transmitter.** Sending and receiving on one device hides frequency errors<sup>[7](https://bbs.robomaster.com/article/1811559)</sup>.
6. **Switch sources, do not average them.** Use radio while it is fresh, then vision<sup>[8](https://bbs.robomaster.com/article/1938244)</sup>. Averaging hides which source failed<sup>[9](https://bbs.robomaster.com/article/1938353)</sup>.
7. **Keep the camera running.** The 2026 radio carried only enemy positions, so your own robots' positions need vision<sup>[2](https://github.com/JNU-SHARK/shark-radar-system) [9](https://bbs.robomaster.com/article/1938353)</sup>.

## Compare the setups

Vulnerability time is how long marked enemies take extra damage, added up over all robots. Rules change by season, so compare only roughly.

| Option | Choose it when | Reported results | Watch out for |
|---|---|---|---|
| One camera | First radar; about 1,500 yuan<sup>[10](https://bbs.robomaster.com/wiki/28708500/1263607)</sup> | 2025 averages: HKUST 1618.3 s, Ultra 1101.9 s<sup>[11](https://github.com/hkustenterprize/RM2025-Radar-Algorithm) [4](https://github.com/NGC2237plus/ultra_radar)</sup> | Least accurate near enemy high ground<sup>[11](https://github.com/hkustenterprize/RM2025-Radar-Algorithm)</sup> |
| Camera + LiDAR | You have about 9,000 yuan and time for harder code<sup>[10](https://bbs.robomaster.com/wiki/28708500/1263607)</sup> | Fudan, 2026: within 0.6 m of radio positions for slow robots<sup>[12](https://bbs.robomaster.com/article/1942193)</sup> | No LiDAR points at the edge of its view<sup>[13](https://bbs.robomaster.com/wiki/79476243/2198807)</sup> |
| Camera + one SDR | You want simple radio hardware | TCR claims 2050+ s average, 2026<sup>[1](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource)</sup> | Decodes one signal at a time<sup>[1](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource)</sup> |
| Two SDRs | You want no gaps from switching signals<sup>[14](https://github.com/yuyu290/RM-Radio-Decoder)</sup> | Fudan: 2303.7 s, first at 2026 nationals<sup>[15](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze)</sup> | Two Pluto SDRs on one computer need different subnets<sup>[15](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze)</sup> |

## Check your radar against these numbers

- **Position error:** within 0.8 m counts as accurate in 2027<sup>[16](https://bbs.robomaster.com/wiki/79756928/2000060)</sup>. HKUST claimed under 1.6 m with a camera in 2025, so measure yours early<sup>[11](https://github.com/hkustenterprize/RM2025-Radar-Algorithm)</sup>.
- **Camera calibration:** the clicked points and the calculated points should differ by less than 8 pixels on average<sup>[17](https://bbs.robomaster.com/wiki/4577/761138)</sup>.
- **Vision speed:** HKUST's 2025 radar ran at about 10 fps on an RTX 3060 laptop<sup>[18](https://github.com/Myrmecos/RM2026_Radar_Algorithm)</sup>.
- **Radio:** count messages that pass the error check (CRC). Each 2026 command was sent 10 times per second<sup>[14](https://github.com/yuyu290/RM-Radio-Decoder)</sup>.

## Avoid these match-day failures

- **Bad cables:** an unplugged power cable and a faulty referee cable gave TCR near-zero scores. Check both before each match<sup>[8](https://bbs.robomaster.com/article/1938244)</sup>.
- **One color tuned:** WMJ (Northwestern Polytechnical University) decoded worse as red because it never tuned that side. Test both<sup>[19](https://bbs.robomaster.com/article/1938208)</sup>.
- **Untested referee link:** TCN (Liaoning Petrochemical University) decoded recordings but could not trigger the function in matches. Test the full message exchange<sup>[20](https://bbs.robomaster.com/wiki/46351571/1893681)</sup>.
- **Wrong antenna angle:** this can cost over 10 dB of signal. Rotate the antenna while watching decode success, then lock it<sup>[6](https://github.com/JNU-SHARK/shark-radar-radio)</sup>.
- **Too much gain (amplification):** the 2026 source was only 0.5 to 1 m away, and some receivers were damaged<sup>[21](https://bbs.robomaster.com/article/1884176)</sup>. SHARK (Jiangnan University) fixed gain at 32 dB<sup>[6](https://github.com/JNU-SHARK/shark-radar-radio)</sup>.

## Design for the 2027 rules

Check the current manual before you buy or code anything.

- **Marking:** progress of 100 gives 15% extra damage, and 120 gives 20%<sup>[16](https://bbs.robomaster.com/wiki/79756928/2000060)</sup>.
- **Jamming:** in 2026, each side's jamming wave carried a six-character key to decode<sup>[22](https://github.com/hulepeng0928/RoboMaster_radar_message)</sup>. If the enemy's jamming level was above yours, your marks added no damage<sup>[23](https://bbs.robomaster.com/wiki/21739808/834898)</sup>.
- **Radio settings:** 2026 used about 433 MHz. Keep frequency, bandwidth and access codes easy to change<sup>[24](https://bbs.robomaster.com/wiki/81046149/2134913)</sup>.
- **Messages:** some lengths changed, so old code drops valid data<sup>[25](https://github.com/YJsnz/Radar_2027)</sup>.
- **Hardware:** the computer may draw 750 W at most and use no wireless devices<sup>[26](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Leave 5 m of cable and build a sensor cover<sup>[26](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Read next

- **[CarryzhangZKY/pfa_vision_radar: 在 2024 赛季超级对抗赛的新规则中，雷达机器人的战略地位显著提升。目前开源的大部分雷达方案均需使用激光雷达，但我队并未有能实现这些算法的硬件设备，故在仅有的设备条件下，开发此雷达算法，实现极低成本的单目相机准确标定的雷达方案。](https://github.com/CarryzhangZKY/pfa_vision_radar)** `EN`: Start here: English translation of a low-cost camera-only method, with calibration, height layers and two-stage detection.
- **[HKUST ENTERPRIZE RM2025 radar station code, with open-source QQ group](https://github.com/hkustenterprize/RM2025-Radar-Algorithm)**: Strong camera-only code with ray casting for slopes, 6-point calibration and 2025 match results.
- **[QDU VRobot single-camera radar station (2025-2026)](https://github.com/QDU-VRobot/radar_station)** `EN`: English repository for a single-camera radar from the 2025-2026 season.
- **[TCR 2026 radar station: vision plus single-SDR radio](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource)**: Match-proven 2026 code that combines one SDR with vision, plus real radio recordings for testing.
- **[SHARK radar station radio receiver for RM2026 (ROS 2 and GNU Radio)](https://github.com/JNU-SHARK/shark-radar-radio)**: Radio receiver code with practical advice on antennas, SDR choice and gain.
- **[RM2026 radar broadcast and jamming signal decoder (GNU Radio, dual SDR)](https://github.com/yuyu290/RM-Radio-Decoder)**: Two-SDR decoder code with message rates and a clear tuning method.

<details><summary>Sources (26)</summary>

1. [TCR 2026 radar station: vision plus single-SDR radio](https://github.com/coach114514/TCR-RM2026-Radar-OpenSource), TCR (Xiamen University Tan Kah Kee College), 2026
2. [RM2026 radar station fusing camera and SDR radio data](https://github.com/JNU-SHARK/shark-radar-system), SHARK (Jiangnan University, Xiake Bay Campus), 2026
3. [TDT RM2026 radar station: LiDAR-camera fusion, radio decoding and anti-drone laser](https://bbs.robomaster.com/article/1970119), TDT (Northeastern University, China), 2026
4. [Ultra 2025 single-camera radar station, based on PFA's code](https://github.com/NGC2237plus/ultra_radar), Ultra (Chengdu University), 2025
5. [HKUST radar station code adapted for RM2026](https://github.com/trident-rm/RM2026_Radar_Algorithm), 2026
6. [SHARK radar station radio receiver for RM2026 (ROS 2 and GNU Radio)](https://github.com/JNU-SHARK/shark-radar-radio), SHARK (Jiangnan University, Xiake Bay Campus), 2026
7. [BNBU Navigator RM2026 radar RF receiver, stage one (PlutoSDR and GNU Radio)](https://bbs.robomaster.com/article/1811559), Navigator (Beijing Normal-Hong Kong Baptist University), 2026
8. [RM2026 complete radar station: ground vision, radio decoding and counter-drone](https://bbs.robomaster.com/article/1938244), TCR (Xiamen University Tan Kah Kee College), 2026
9. [RM2026 radar station fusing radio decoding and camera vision](https://bbs.robomaster.com/article/1938353), SHARK (Jiangnan University, Xiake Bay Campus), 2026
10. [Fudan EGA radar station design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263607), EGA (Fudan University), 2026
11. [HKUST ENTERPRIZE RM2025 radar station code, with open-source QQ group](https://github.com/hkustenterprize/RM2025-Radar-Algorithm), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
12. [RM2026 radar station camera and LiDAR fusion for robot positioning](https://bbs.robomaster.com/article/1942193), EGA (Fudan University), 2026
13. [RM2027 radar station design with SDR signal decoding](https://bbs.robomaster.com/wiki/79476243/2198807), SuperPower (Tongji University), 2027
14. [RM2026 radar broadcast and jamming signal decoder (GNU Radio, dual SDR)](https://github.com/yuyu290/RM-Radio-Decoder), Xi'an Jiaotong University, 2026
15. [RM2026 radar station radio wave decoder with two Pluto SDRs](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze), EGA (Fudan University), 2026
16. [RMUC 2027 rule analysis for season planning](https://bbs.robomaster.com/wiki/79756928/2000060), Mas robot (Hebei University of Technology), 2027
17. [HKUST ENTERPRIZE: Monocular Radar Station Algorithm Report (2025)](https://bbs.robomaster.com/wiki/4577/761138), 2025
18. [HKUST radar station code adapted for the 2026 field](https://github.com/Myrmecos/RM2026_Radar_Algorithm), 2026
19. [RM2026 radar: counter-drone model and single-SDR radio decoder (WMJRadar)](https://bbs.robomaster.com/article/1938208), WMJ (Northwestern Polytechnical University), 2026
20. [TCN 2026 radar station: anti-drone laser options and lessons](https://bbs.robomaster.com/wiki/46351571/1893681), TCN (Liaoning Petrochemical University), 2026
21. [Radar station SDR notes, part 2: coax loss, input overload and filter setup](https://bbs.robomaster.com/article/1884176), Navigator (Beijing Normal-Hong Kong Baptist University), 2026
22. [Radar Signal Protocol Changes, V1.3.0 vs V1.4.0: 4-RRC-FSK to 2-GFSK (2026)](https://github.com/hulepeng0928/RoboMaster_radar_message), 2026
23. [RMUC 2026 rule change analysis by PIP](https://bbs.robomaster.com/wiki/21739808/834898), PIP (Beijing University of Technology), 2026
24. [SRM 2027 radar station design: camera and LiDAR fusion plus radio decoding](https://bbs.robomaster.com/wiki/81046149/2134913), SRM (Shanghai University), 2027
25. [RoboMaster 2027 radar station: protocol migration, radio link and vision](https://github.com/YJsnz/Radar_2027), 2027
26. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026

</details>

<sub>Written from 1113 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
