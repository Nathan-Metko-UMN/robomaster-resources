# Custom controllers

[Home](../README.md) › [Guides](README.md)

**In short:** Build a leader arm: a small copy of the engineer robot's arm that the operator moves by hand, so each joint angle sets the same joint on the robot. Nearly all RM2024 national top-16 teams used one, by NJUST's count<sup>[1](https://bbs.robomaster.com/article/43607)</sup>. Start with printed parts, absolute encoders (angle sensors that keep their zero without power) and friction in the joints. Add motors later, only if the controller's weight tires the operator.

## Pick a leader arm unless you have a specific reason not to

Times are for one ore exchange (placing ore in the scoring station). They come from different seasons and ore levels, so do not rank the types by time alone.

| Type | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Leader arm, friction joints | First build, small budget | Best 6 s, level 4, I Hiter (HIT), 2025<sup>[2](https://bbs.robomaster.com/wiki/8628672/573084)</sup> | Damping hinges are hard to tune<sup>[3](https://bbs.robomaster.com/wiki/13136008/637005)</sup> |
| Leader arm, motorized | Operators need the weight canceled | About 3,600 yuan with DM4310 joint motors, Hebei Normal estimate<sup>[4](https://bbs.robomaster.com/wiki/78890980/2226804)</sup> | Overheating, cable drag<sup>[5](https://bbs.robomaster.com/wiki/20260548/809856) [6](https://bbs.robomaster.com/wiki/91166/814277)</sup> |
| Delta (three parallel links) plus wrist | Moving and rotating must be separate<sup>[7](https://bbs.robomaster.com/wiki/36756457/1645628)</sup> | About 5,000 yuan, against 2,000 for a leader arm, Triple i estimate<sup>[8](https://bbs.robomaster.com/wiki/24969388/874074)</sup> | Poses where weight cancellation fails<sup>[9](../translations/mechanical/engineer/ustc-robowalker-engineer-report-2024/ustc-robowalker-engineer-report-2024.pdf)</sup> |
| Motion sensors worn on the arm | Few vision members<sup>[10](https://bbs.robomaster.com/wiki/460455/43552)</sup> | 30 to 40 s, level 5, RPS, 2024<sup>[11](https://bbs.robomaster.com/wiki/460455/43560)</sup> | Hard to change one angle alone<sup>[10](https://bbs.robomaster.com/wiki/460455/43552)</sup> |
| Tracking camera in a handle | Strong vision members<sup>[12](https://bbs.robomaster.com/wiki/5660226/378371)</sup> | About 3,000 yuan with a T265 camera, BJUT estimate<sup>[13](https://bbs.robomaster.com/article/9556)</sup> | Drift when facing blank walls<sup>[14](https://bbs.robomaster.com/article/9572)</sup> |

- **Worn sensors or leader arm:** RPS (China University of Petroleum, East China) switched to a small twin arm. Level-5 exchange fell to 10 to 15 s, then 6 to 8 s with practice<sup>[11](https://bbs.robomaster.com/wiki/460455/43560)</sup>.
- **Delta or leader arm:** HKUST tried a delta and found no advantage<sup>[15](https://bbs.robomaster.com/article/803685)</sup>. HIT Shenzhen chose one for the 2026 task<sup>[7](https://bbs.robomaster.com/wiki/36756457/1645628)</sup>.

## Build the leader arm in six steps

1. Copy the robot arm's joint order so that angles map directly<sup>[16](../translations/mechanical/custom-controller/sdust-controller-gravity-comp-2026/sdust-controller-gravity-comp-2026.pdf)</sup>.
2. Choose the scale. FYT (Central South University) settled on 1:1.75; 1:1.5 reached too far, and 1:2 left too little room for wires and motors<sup>[17](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
3. Add mechanical stops that match the robot arm's limits<sup>[3](https://bbs.robomaster.com/wiki/13136008/637005)</sup>.
4. Make the joints hold their pose. Huanan Tiger (SCUT) used putty: the last three joints held any angle, the heavier first three only some<sup>[3](https://bbs.robomaster.com/wiki/13136008/637005)</sup>.
5. Smooth the angles with a low-pass filter and check the curves on a PC before moving the robot<sup>[18](https://bbs.robomaster.com/article/9458)</sup>. Also set angle limits on the robot<sup>[2](https://bbs.robomaster.com/wiki/8628672/573084)</sup>.
6. Test through the real referee system link, not only a cable. Foshan's 2024 controller had delay and lost packets there, which made the arm jerk<sup>[19](https://bbs.robomaster.com/article/9675)</sup>.

## If you add motors, limit torque and heat

- Calculate joint torque before drawing. Ambition's 2026 motors proved too weak after assembly<sup>[20](https://bbs.robomaster.com/article/1970331)</sup>.
- To let the operator drag the arm freely, SmartRobot (SDUST) sets position gain to 0. It keeps gravity compensation (motor torque that cancels the arm's weight) and light damping<sup>[16](../translations/mechanical/custom-controller/sdust-controller-gravity-comp-2026/sdust-controller-gravity-comp-2026.pdf)</sup>.
- Cap the torque and ramp it in. SmartRobot uses 8, 4, 2 and 1 N·m on four joints with a 1 s ramp; calculate your own caps<sup>[16](../translations/mechanical/custom-controller/sdust-controller-gravity-comp-2026/sdust-controller-gravity-comp-2026.pdf)</sup>.
- Fit cooling and an off switch. In ARTINX's (SUSTech) stress test, motors overheated and the printed structure failed<sup>[5](https://bbs.robomaster.com/wiki/20260548/809856)</sup>.

## Design for these signal and rule numbers

- **Encoder:** I Hiter's JY-ME02 resolves 0.01° and reports at 500 Hz over CAN (a wired data bus)<sup>[2](https://bbs.robomaster.com/wiki/8628672/573084)</sup>.
- **Analog sensor noise:** CUBOT (China University of Mining and Technology) cut it from 8.5° to 0.78° with oversampling and a slower converter clock<sup>[21](https://bbs.robomaster.com/wiki/40640484/1691929)</sup>.
- **Filter delay:** CUBOT measured 24 ms for low-pass and 12 ms for a Kalman filter, which left slightly more noise<sup>[21](https://bbs.robomaster.com/wiki/40640484/1691929)</sup>.
- **2026 video link:** 30 bytes to the robot at up to 30 Hz, and 30 bytes back at up to 10 Hz<sup>[22](https://github.com/Zsdhak1/robomaster-custom-client)</sup>. OmniX fits seven joint targets in one packet<sup>[23](https://github.com/Chenxi-Li24/OmniX_Engineer)</sup>.
- **2027 limits:** 30 V, 600 x 600 x 600 mm stowed, no wireless, no exposed live wires<sup>[24](https://bbs.robomaster.com/article/1969149)</sup>. Check the current manual before you design.

## Fix these faults before a match

| Problem | Fix |
|---|---|
| Potentiometer dead zone makes the arm spin | Add stops that keep the joint out of it<sup>[25](https://bbs.robomaster.com/article/1882732)</sup> |
| Motion sensor angles jump near ±90° roll | Read joint encoders instead<sup>[5](https://bbs.robomaster.com/wiki/20260548/809856)</sup> |
| Arm could jump after a pause | Restart from both current poses, as Xiamen plans<sup>[26](https://bbs.robomaster.com/wiki/79252748/2062079)</sup> |
| Damaged or late packets | Number and checksum packets, reject bad ones, as Xiamen plans<sup>[26](https://bbs.robomaster.com/wiki/79252748/2062079)</sup> |
| Official serial cable fails | Use your own; this worked for Huanan Tiger<sup>[27](https://bbs.robomaster.com/article/636995)</sup> |
| Unexplained dropout, as in HERO's key 2026 match | Reproduce and trace it before the event<sup>[28](https://bbs.robomaster.com/wiki/50445425/1969731)</sup> |

## Read next

- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: Start here: English report with FYT's reasoning on leader arm scale, motors, joint sensors and cost.
- **[Scaled-down master arm custom controller for the engineer](https://bbs.robomaster.com/wiki/8628672/573084)**: Closest to the recommended first build: a light encoder-based leader arm with sensor list, data path and known weaknesses.
- **[SDUST SmartRobot Custom Controller Gravity Compensation Report (RM2026)](../translations/mechanical/custom-controller/sdust-controller-gravity-comp-2026/sdust-controller-gravity-comp-2026.pdf)** `EN`: Read before adding motors: English gravity compensation method with gains, torque limits, damping and protection steps.
- **[OmniX 2026 engineer robot and custom controller firmware (STM32H723)](https://github.com/Chenxi-Li24/OmniX_Engineer)** `EN`: English firmware for a seven-joint controller, including its two-way video link packets.
- **[Filtering ADC noise from analog joint angle encoders on STM32H750](https://bbs.robomaster.com/wiki/40640484/1691929)**: Measured noise and delay for each step of cleaning up analog joint sensors, with code.
- **[RM2026 custom controllers: 6-axis single-arm and 7-axis dual-arm](https://bbs.robomaster.com/article/1942228)**: Two motorized leader arms with downloadable models, motor choices and wiring lessons.

<details><summary>Sources (28)</summary>

1. [Nanjing Univ. of Sci. and Tech. Alliance: Engineer Technical Report (RM2024, 52 pages)](https://bbs.robomaster.com/article/43607), 2024
2. [Scaled-down master arm custom controller for the engineer](https://bbs.robomaster.com/wiki/8628672/573084), I Hiter (Harbin Institute of Technology), 2025
3. [RM2025 engineer mechanical design: six-axis arm and mecanum chassis](https://bbs.robomaster.com/wiki/13136008/637005), South China Tiger (South China University of Technology), 2025
4. [2027 heavy robot (merged hero and engineer) design comparison](https://bbs.robomaster.com/wiki/78890980/2226804), Jingang (Hebei Normal University), 2027
5. [Engineer robot test log and problem-fix record](https://bbs.robomaster.com/wiki/20260548/809856), ARTINX (Southern University of Science and Technology), 2025
6. [CUBOT engineer arm and wheel-legged jump control report](https://bbs.robomaster.com/wiki/91166/814277), CUBOT (China University of Mining and Technology), 2025
7. [Delta-arm custom controller design for an engineer robot](https://bbs.robomaster.com/wiki/36756457/1645628), Nangong Xiaoying (Harbin Institute of Technology, Shenzhen), 2026
8. [Engineer robot design choices for 2026 energy units (Triple i)](https://bbs.robomaster.com/wiki/24969388/874074), Triple i (Civil Aviation University of China and Tiangong University), 2026
9. [Engineer Robot Technical Document, USTC RoboWalker (2024)](../translations/mechanical/engineer/ustc-robowalker-engineer-report-2024/ustc-robowalker-engineer-report-2024.pdf), 2024
10. [RPS 2024 engineer: software design for chassis, arm and controller](https://bbs.robomaster.com/wiki/460455/43552), RPS (China University of Petroleum, East China), 2024
11. [RPS 2024 engineer: match performance review](https://bbs.robomaster.com/wiki/460455/43560), RPS (China University of Petroleum, East China), 2024
12. [RPS comparison of motion-sensing custom controller designs](https://bbs.robomaster.com/wiki/5660226/378371), RPS / RoboPioneers (China University of Petroleum, East China), 2025
13. [Beijing University of Technology PIP RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9556), 2023
14. [Northwestern Polytechnical University WMJ RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9572), 2023
15. [HKUST ENTERPRIZE Wheeled Six-Axis Arm Engineer Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803685), 2025
16. [SDUST SmartRobot Custom Controller Gravity Compensation Report (RM2026)](../translations/mechanical/custom-controller/sdust-controller-gravity-comp-2026/sdust-controller-gravity-comp-2026.pdf), SmartRobot, 2026
17. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
18. [HUST Langya (Wolf Fang) RM2023 Engineer Robot Technical Report](https://bbs.robomaster.com/article/9458), 2023
19. [Foshan University Xingshi (Lion Dance) Team Season Summary (2024)](https://bbs.robomaster.com/article/9675), 2024
20. [RM2026 "Pacific Rim" custom controller built from spare motors](https://bbs.robomaster.com/article/1970331), Ambition (Shenyang Ligong University), 2026
21. [Filtering ADC noise from analog joint angle encoders on STM32H750](https://bbs.robomaster.com/wiki/40640484/1691929), CUBOT (China University of Mining and Technology), 2026
22. [RoboMaster 2026 University Series Communication Protocol V1.3.1 (May 19, 2026)](https://github.com/Zsdhak1/robomaster-custom-client), 2026
23. [OmniX 2026 engineer robot and custom controller firmware (STM32H723)](https://github.com/Chenxi-Li24/OmniX_Engineer), OmniX, 2026
24. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
25. [Engineer arm firmware and bug notes from the 2026 Engineer Challenge](https://bbs.robomaster.com/article/1882732), NOTOS (Nanfang College Guangzhou), 2026
26. [RCS 2027 custom terminal design: Qt6 operator client and arm controller](https://bbs.robomaster.com/wiki/79252748/2062079), RCS (Xiamen University), 2027
27. [(注意)请在文末设置参考文献](https://bbs.robomaster.com/article/636995), SouthChinaTiger, 2025
28. [HERO 2026: robot quality control from design review to maintenance](https://bbs.robomaster.com/wiki/50445425/1969731), HERO (Harbin Institute of Technology, Weihai), 2026

</details>

<sub>Written from 284 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
