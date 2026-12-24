# Robot build limits and inspection

[Home](../README.md) › [Guides](README.md)

**In short:** Design below the 2027 limits, and count everything: a standard robot's 28 kg includes the battery and the referee system (official armor, power and tracking modules)<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Reserve space for those official modules first. Then test your robot against every rule marked S#, because those rules are mandatory<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Do not rely on pre-inspection: several 2026 teams passed it, then failed formal inspection too late to fix the robot<sup>[2](https://bbs.robomaster.com/article/1970801)</sup>.

Always check the current manual. In 2026 the English version lagged behind the Chinese one<sup>[3](https://bbs.robomaster.com/wiki/20204847/809872)</sup>.

## Find your robot's 2027 limits

"Stowed" means folded to its smallest pose. "Extended" means its largest pose.

| Robot | Max weight | Size (mm) | Energy and power |
|---|---|---|---|
| Standard, sentry (automatic) | 28 kg<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 600 cube stowed, 800 cube extended<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 300 Wh, 30 V<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Heavy Engineer, or heavy robot (hero and engineer merged) | 36 kg, or 41 kg with 42 mm launcher<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 600 cube stowed without launcher; 1200x1200x1100 extended<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 300 Wh, 30 V; 50 W chassis<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149) [4](https://bbs.robomaster.com/wiki/78890980/2226768)</sup> |
| 42 mm launcher module | 6 kg<sup>[5](https://bbs.robomaster.com/wiki/79756928/2000060)</sup> | 400 cube stowed<sup>[5](https://bbs.robomaster.com/wiki/79756928/2000060)</sup> | 140 V inside, no battery<sup>[6](https://bbs.robomaster.com/wiki/81046149/2134931)</sup> |
| Small drone | 150 to 249 g; larger must be lighter<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 141 at most<sup>[8](https://bbs.robomaster.com/wiki/104148053/2155910)</sup> | 4 Wh, 30 V<sup>[9](https://bbs.robomaster.com/wiki/78919082/1980387)</sup> |
| Drone hangar | Check manual | 300x300x200 stowed, 600x300x400 extended<sup>[10](https://bbs.robomaster.com/wiki/103309542/2018432)</sup> | 300 Wh, 30 V<sup>[10](https://bbs.robomaster.com/wiki/103309542/2018432)</sup> |
| Radar | Check manual | Computer side 600x350x600<sup>[11](https://bbs.robomaster.com/wiki/79756928/2000092)</sup> | 750 W; sensor side 60 V<sup>[11](https://bbs.robomaster.com/wiki/79756928/2000092)</sup> |

The heavy robot has a second option for reaching out: a box 900 deep, 1800 wide and 1250 high, with the chassis fixed against a limit plane<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Settle these before you finish CAD

- **Armor:** Set plates at 75° to the vertical axis, measured as the manual's drawing shows<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Keep lower edges at most 400 mm high and within 100 mm of each other<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Positioning module (radio tag):** Mount it level, 150 mm from the video transmitter and 100 mm from motors and magnets. Keep metal out of the 145° above it<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Energy:** Ground robots use DJI batteries or established-brand dry cells only<sup>[5](https://bbs.robomaster.com/wiki/79756928/2000060)</sup>. One reading of the rules caps supercapacitors (fast energy stores) at a 2000 J rating<sup>[12](https://bbs.robomaster.com/article/1936347)</sup>.
- **Lasers and remotes:** Buy unmodified, invisible Class I lasers and a remote on the allowed list<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Compressed gas:** Store at most 20 MPa in a cylinder rated for at least 30 MPa, and work at 0.8 MPa or less<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Edges:** Up to 400 mm above ground, round edges that could touch another robot's armor to at least 10 mm radius<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Copied designs:** Make 1 full redesign, such as a new wheel type, or 3 partial ones<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Run these tests before inspection

1. Weigh the complete robot and measure every pose. Inspectors at RMUL 2026 (the smaller league) required teams to show them all<sup>[13](https://bbs.robomaster.com/wiki/39853612/1683766)</sup>.
2. Push up with 60 N at the middle of each armor plate's lower edge. The angle may change by 2.5° at most<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
3. Push the positioning module's bracket with 40 N. The module may tilt 10° at most<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
4. Push each side flat against a wall. No armor may touch it<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
5. On a heavy robot, cut the referee system's launcher power. The feeder motor must stop too<sup>[14](https://bbs.robomaster.com/wiki/104157318/2166021)</sup>.
6. Test the charger that makes 17 mm balls glow, at 10 Hz or faster and above 20 m/s<sup>[15](https://bbs.robomaster.com/wiki/86243714/1988282)</sup>.

## Avoid the failures other teams had

| What went wrong | What to do |
|---|---|
| Balls glowed too weakly<sup>[16](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf) [17](../translations/mechanical/drone/wust-chongshi-folding-drone-2026/wust-chongshi-folding-drone-2026.pdf)</sup> | Mount the charger close to the shooter<sup>[17](../translations/mechanical/drone/wust-chongshi-folding-drone-2026/wust-chongshi-folding-drone-2026.pdf)</sup> |
| No legal spot left for the positioning module<sup>[18](https://bbs.robomaster.com/article/761042)</sup> | Place it first |
| Armor position found illegal three weeks before an event<sup>[19](https://bbs.robomaster.com/wiki/98109555/2002860)</sup> | Check armor rules at the first CAD review |
| LiDAR (laser scanner) failed a later laser check<sup>[20](https://bbs.robomaster.com/article/1970800)</sup> | Measure power at the device; the higher of label and reading counts<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Remote had a modified antenna<sup>[2](https://bbs.robomaster.com/article/1970801)</sup> | Use an unmodified remote |
| Supercapacitor kept driving the chassis after a referee power cut<sup>[21](https://bbs.robomaster.com/article/9678)</sup> | Detect the cut and disable its output<sup>[21](https://bbs.robomaster.com/article/9678)</sup> |
| Legs and arm could extend together | Link them with mechanical stops, as DreamChaser (BIT) did<sup>[22](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)</sup> |
| Speed-monitor bolts removed or transmitter vents blocked<sup>[2](https://bbs.robomaster.com/article/1970801)</sup> | Leave both as supplied |

## Plan match day (RMUL 2027)

- Arrive 60 minutes early for 3v3 or 40 for 1v1. Bring at most 2 members per robot plus 1 coordinator<sup>[23](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- Expect a new inspection for every match, and after any repair outside the waiting area<sup>[23](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- Keep chassis wiring easy to see. Referees may make you remove parts to check it<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Read next

- **[RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149)**: Official 2027 limits and mounting rules for every robot type and referee module, in Chinese and [English (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf).
- **[RMUC 2026 pre-match self-check guide](https://bbs.robomaster.com/wiki/8337157/1883859)**: Organizer's RMUC 2026 self-check guide to work through before inspection.
- **[RMUC 2026 regionals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970800)**: Real 2026 regional inspection failures with the organizers' answers.
- **[BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)** `EN`: English report on linked mechanical stops and folding armor that meet size limits.
- **[Central South University FYT Engineer Robot Mechanical Design (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf)** `EN`: English engineer design report showing chassis size margin and the 2026 extension limit.
- **[RM2025 CAD pack of official parts: referee system, motors, ESCs](https://bbs.robomaster.com/article/772526)**: CAD of 2025 official modules for early placement; check changes against the 2027 manual.

<details><summary>Sources (23)</summary>

1. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
2. [RMUC 2026 finals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970801), 2026
3. [RMUL 2026 rulebooks in English and Chinese, all versions](https://bbs.robomaster.com/wiki/20204847/809872), 2026
4. [RMUC 2027 rule changes analyzed against 2026](https://bbs.robomaster.com/wiki/78890980/2226768), Jingang (Hebei Normal University), 2027
5. [RMUC 2027 rule analysis for season planning](https://bbs.robomaster.com/wiki/79756928/2000060), Mas robot (Hebei University of Technology), 2027
6. [SRM 2027 heavy robot design: lift chassis, six-axis arm, swappable 42 mm shooter](https://bbs.robomaster.com/wiki/81046149/2134931), SRM (Shanghai University), 2027
7. [RoboMaster 2027 University Series Rule Changes Preview (September 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
8. [RMUC 2027 rule changes and what they mean for robot priorities](https://bbs.robomaster.com/wiki/104148053/2155910), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
9. [RM2027 autonomous impact micro-drone design with stereo VIO](https://bbs.robomaster.com/wiki/78919082/1980387), TARS Go (Jilin University), 2027
10. [RM2027 small autonomous ramming drone design plan](https://bbs.robomaster.com/wiki/103309542/2018432), IRobot (Xidian University), 2027
11. [2027 radar station design with separate vision and radio computers](https://bbs.robomaster.com/wiki/79756928/2000092), Mas robot (Hebei University of Technology), 2027
12. [RM2026 one board design for supercapacitor and joint-motor buffer capacitor control](https://bbs.robomaster.com/article/1936347), Hello World (Zhejiang University), 2026
13. [RMUL 2026 team leader meeting slides (online session)](https://bbs.robomaster.com/wiki/39853612/1683766), 2026
14. [Combined hero and engineer robot design for RMUC 2027](https://bbs.robomaster.com/wiki/104157318/2166021), ride the wind (Jiangxi University of Science and Technology), 2027
15. [RMUC 2027 rule changes: analysis by the HERO team](https://bbs.robomaster.com/wiki/86243714/1988282), HERO (Harbin Institute of Technology, Weihai), 2027
16. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
17. [RM2026 Wide-Folding Drone Technical Design V1.0 (Wuhan Univ. of Sci. and Tech., ChongShi)](../translations/mechanical/drone/wust-chongshi-folding-drone-2026/wust-chongshi-folding-drone-2026.pdf), ChongShi, 2026
18. [Dongguan University of Technology ACE: 2025 Engineer Robot Technical Report](https://bbs.robomaster.com/article/761042), 2025
19. [2026 season review: what went wrong and the fixes](https://bbs.robomaster.com/wiki/98109555/2002860), FGT (Chongqing University of Education), 2027
20. [RMUC 2026 regionals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970800), 2026
21. [Univ. of Science and Technology Liaoning COD Team Technical Report (2024)](https://bbs.robomaster.com/article/9678), 2024
22. [BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf), DreamChaser, 2026
23. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969150), 2026

</details>

<sub>Written from 523 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
