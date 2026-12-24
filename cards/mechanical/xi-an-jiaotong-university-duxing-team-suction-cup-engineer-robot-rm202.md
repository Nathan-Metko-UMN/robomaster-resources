# Xi'an Jiaotong University Duxing team: suction-cup engineer robot, RM2022 technical report

<!-- source: https://bbs.robomaster.com/article/9167 -->
<!-- section: mechanical/engineer -->
<!-- about: Report on a 2022 engineer robot built around one vacuum suction mechanism, with cup sizing, air circuit, parts list, lift design and lessons learned. -->

Mechanical write-up of the Duxing team's 2022 engineer, which uses one vacuum suction mechanism for mined ore, ground ore, obstacle blocks and rescue. Robot-arm exchange positions were left out on purpose. Check units: the listed -0.73 MPa vacuum is physically impossible, so it is probably a decimal slip.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/23/172322li988998zcdni8li.attach/RM2022-%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6-%E7%AC%83%E8%A1%8C%E6%88%98%E9%98%9F-%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/9167) · 16 pages · Duxing, Xi'an Jiaotong University · 2022

## Key points

- Overall numbers: 36.82 kg, 600 x 600 x 590 mm at start, 1100 x 600 x 998 mm fully extended, 720 mm of lift, suction face height from 185 to 985 mm, up to 3 ores carried, and a mid-air ore catch in 0.2-0.3 s.
- Why suction: the cups can meet a falling ore at the robot's full extension limit. The author accepts that a claw may win a direct struggle over an ore, but says mid-air catching largely removes that contest.
- Cup sizing: a 0.7 kg ore dropping 0.25 m, a response target of 0.3 s and a safety factor of 8 gave about 12.6 N and a cup of at least 20 mm. The team used two 50 mm sponge cups, a size Northeastern University had already proven.
- The author calls the force figures early estimates, not strict calculations, and admits the vacuum flow theory was not fully worked out. Leakage data was missing for the pump actually used.
- Air circuit: each cup has its own pump, and a third pump feeds both through check valves. Joining the cups directly makes vacuum very hard to build when only one touches the ore; with this layout, one-cup catches worked in regional matches.
- Mistake to avoid: for a long time they released the cups with a solenoid valve made for positive pressure, then found in testing that it cannot work under vacuum. They changed to a VQ21A1-5E-C6-F fluid control valve.
- Main parts: DP-50 cups, KDMP-C60 pumps, 6 x 4 mm PU tube, CV-02 check valves, an MQR2-1/8 rotary air joint, a 12-channel 5 A slip ring and E3Z-D62 photoelectric switches.
- The cup head rotates freely, with the slip ring and rotary air joint on opposite sides. A Hall encoder reads its angle, after a gyro plus 2006 motor encoder proved unreliable. A small sideways rack drive with two photoelectric switches centers the ore.
- Extension uses two air cylinder stages, 400 mm on drawer slides and 175 mm on linear rails, giving four positions. The author is not satisfied with it, because speed and low impact shock are hard to get together.
- The lift doubles its travel like a forklift: motors drive racks to raise the second frame, and an 04C chain pulls the ore frame up on LRM9 rails. The ore-turning unit follows Shanghai Jiao Tong University's 2021 design and adds one-key 90 degree turns.
- Service access: outer panels are separate from the structure and come off by slightly loosening screws. Wiring is split into chassis, transition and gimbal zones with adapter boards, and three J-Link debuggers stay mounted on the robot.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Review of four other schools' 2021 engineers |
| 4 | Function priorities and core specifications |
| 4-5 | Parts list with shop links |
| 6-7 | Suction force and response time estimate |
| 7-9 | Cup diameter, cup types and materials |
| 9-10 | Vacuum flow and leakage estimate |
| 10 | Air circuit diagram and reasons |
| 11-12 | Suction head and sideways centering |
| 12 | Two-stage extension |
| 12-13 | Ore-turning unit |
| 13 | Two-stage lift with chain |
| 13-15 | Removable panels, wiring layout, fixed debuggers |
| 15 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
