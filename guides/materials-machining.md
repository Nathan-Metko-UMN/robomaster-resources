# Materials and machining

[Home](../README.md) › [Guides](README.md)

**In short:** Teams typically build robots from flat-cut glass or carbon fiber plate and aluminum square tube, and keep CNC (computer-controlled) machining for highly loaded parts<sup>[1](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf) [2](https://bbs.robomaster.com/article/43607) [3](https://bbs.robomaster.com/article/9458)</sup>. Build your first prototype from glass fiber plate and 3D prints, and buy carbon and aluminum parts only once the mechanism design is frozen<sup>[4](https://bbs.robomaster.com/wiki/23486459/854145)</sup>. Prevent three failures from the start: crushed tubes, prints that carry heavy load, and slipping set screws<sup>[5](https://bbs.robomaster.com/article/761042) [6](https://bbs.robomaster.com/article/9046) [7](https://bbs.robomaster.com/article/1969502)</sup>.

## Pick the material by load

| Material | Use it for | Numbers teams report | Watch out for |
|---|---|---|---|
| Glass fiber plate | Prototypes, connecting plates | 2-3 mm<sup>[1](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf)</sup>; 50 yuan per 600 x 500 x 3 mm sheet<sup>[8](https://bbs.robomaster.com/article/9323)</sup> | A 4 mm infantry (standard robot) frame cracked<sup>[9](https://bbs.robomaster.com/wiki/39659128/1682445)</sup> |
| Carbon fiber plate | Final load-bearing plates | 2-5 mm<sup>[1](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf)</sup>; a 3 mm redesign replaced that cracked frame<sup>[9](https://bbs.robomaster.com/wiki/39659128/1682445)</sup> | Conducts electricity, not tough<sup>[10](https://bbs.robomaster.com/article/713286)</sup> |
| Aluminum square tube | Frame | 2 mm wall for main beams, 1 mm for most others<sup>[11](https://bbs.robomaster.com/wiki/36259839/1672391)</sup> | Bolts crush it<sup>[5](https://bbs.robomaster.com/article/761042)</sup> |
| CNC 6061 (common aluminum alloy) | Bearing seats, wheel mounts | One wheel mount: about 170 g, under 80 yuan<sup>[11](https://bbs.robomaster.com/wiki/36259839/1672391)</sup> | 7-10 days to make<sup>[12](https://bbs.robomaster.com/article/1980723)</sup> |
| PLA or PETG print | Shells, fixtures, trial parts<sup>[13](https://bbs.robomaster.com/wiki/103904966/2129179)</sup> | PETG tube inserts: 4 walls, 25% infill<sup>[14](https://bbs.robomaster.com/article/803656)</sup> | Splits between layers under load<sup>[15](../translations/mechanical/design-skills/gafa-artlnnov-rc-mechanical-2026/gafa-artlnnov-rc-mechanical-2026.pdf)</sup> |
| Nylon print | Printed parts that take impacts | PA12 nylon tray survived a 2025 regional after PLA broke<sup>[5](https://bbs.robomaster.com/article/761042)</sup> | Costs more than PLA or ABS<sup>[16](https://bbs.robomaster.com/article/9211)</sup> |
| Polycarbonate sheet | Projectile covers | 1 mm survived 42 mm projectiles; 2 mm broke after about 20 hits<sup>[17](https://bbs.robomaster.com/article/803707)</sup> | Loose covers get knocked off<sup>[17](https://bbs.robomaster.com/article/803707)</sup> |

Bolt your first frame together. Welded frames are light and rigid, but hard to repair, and heat can warp them<sup>[18](https://bbs.robomaster.com/article/435141) [19](https://bbs.robomaster.com/article/9414)</sup>.

## Go from prototype to final parts

1. Test the mechanism in printed material. Fengxinzi (Chengdu University of Information Technology) plans this for 2027 because slow CNC parts exposed bad designs late<sup>[12](https://bbs.robomaster.com/article/1980723)</sup>.
2. Check size and weight limits in the current rules manual.
3. To save weight, make plates thinner before you cut holes in them<sup>[20](https://bbs.robomaster.com/article/1937989)</sup>. Round every corner<sup>[21](https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook)</sup>.
4. Write material, tolerances and surface finish on every drawing<sup>[13](https://bbs.robomaster.com/wiki/103904966/2129179) [22](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf)</sup>.
5. Order CNC parts first because they take longest. Make later changes in the plates<sup>[23](https://bbs.robomaster.com/article/1969866)</sup>.
6. Measure the first part before the rest of the batch is made<sup>[24](https://bbs.robomaster.com/wiki/46329876/1884606)</sup>.

Cut simple plates in-house if you can, and send precise or pocketed ones to a shop<sup>[25](https://bbs.robomaster.com/wiki/36756457/1645628)</sup>. One team says its own engraver (small CNC router) cuts the time for glass fiber parts from 8 days to within 4<sup>[26](https://bbs.robomaster.com/wiki/5322089/346452)</sup>.

## Fix the parts that usually break

| Failure | Fix |
|---|---|
| Bolts crush the tube and the joint loosens | Plug the tube: 6061 at high loads, printed PLA at low loads<sup>[5](https://bbs.robomaster.com/article/761042)</sup> |
| Nuts spin in worn printed pockets<sup>[27](https://bbs.robomaster.com/wiki/8552994/564555)</sup> | Rivet nuts, with 2 mm carbon plate inside the tube<sup>[28](https://bbs.robomaster.com/article/9114)</sup> |
| Loaded print snaps; one could not be repaired mid-match<sup>[29](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf)</sup> | Machined aluminum<sup>[6](https://bbs.robomaster.com/article/9046) [30](https://bbs.robomaster.com/article/803637)</sup> |
| Glass fiber plate breaks at the frame | Carbon plate, better cutouts, one more fixing point<sup>[31](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup> |
| Long plate link bends | Two 4 mm plates joined by 10 mm spacer posts<sup>[17](https://bbs.robomaster.com/article/803707)</sup> |
| Set screws slip on shafts | Pins, keys, clamping couplings or expansion sleeves<sup>[7](https://bbs.robomaster.com/article/1969502) [32](https://bbs.robomaster.com/wiki/36312070/1638374) [33](https://bbs.robomaster.com/article/9485)</sup> |
| Carbon tube snaps at its clamp | Wider tube, not a thicker wall<sup>[20](https://bbs.robomaster.com/article/1937989)</sup> |

## Copy these numbers into your drawings

| Screw | Hole it passes through | Hole to drill before tapping |
|---|---|---|
| M3 | 3.4 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> | 2.5 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> |
| M4 | 4.5 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> | 3.3 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> |
| M5 | 5.5 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> | 4.2 mm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup> |

- **Pin and bearing holes:** 0.02-0.03 mm oversize at one Chinese CNC shop; ask yours<sup>[35](https://github.com/yaohuihu2222/quanzhou-cnc-dfm-skill)</sup>.
- **Inside corners of pockets:** radius at least 1/5 of the depth<sup>[35](https://github.com/yaohuihu2222/quanzhou-cnc-dfm-skill)</sup>; another guide asks for 1/3<sup>[36](https://bbs.robomaster.com/article/7058)</sup>.
- **Metal walls:** at least 0.8 mm<sup>[36](https://bbs.robomaster.com/article/7058)</sup>.
- **CNC sizes with no tolerance marked:** expect about ±0.2 mm or looser<sup>[36](https://bbs.robomaster.com/article/7058)</sup>.
- **Critical gaps:** set them with aluminum spacers, because 5 mm glass fiber plate measured 5.2-5.3 mm<sup>[37](https://bbs.robomaster.com/article/9447) [38](https://bbs.robomaster.com/article/715236)</sup>.

## Check before you assemble

- Locate parts with two pins: two round holes on the base, one round hole and one slot on the mating part<sup>[39](https://bbs.robomaster.com/article/813002) [31](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup>.
- Use socket cap screws, and leave room for the wrench<sup>[34](https://bbs.robomaster.com/article/1945317)</sup>.
- Check screw length against the motor drawing; a long screw can hit internal parts<sup>[34](https://bbs.robomaster.com/article/1945317)</sup>.
- Use low-strength threadlocker (screw glue) on joints you will reopen, and keep it off plastics it may harm<sup>[34](https://bbs.robomaster.com/article/1945317)</sup>.
- Practice heat-set inserts (metal threads melted into prints) on scrap<sup>[34](https://bbs.robomaster.com/article/1945317)</sup>.
- Name one person responsible for each machine<sup>[40](https://bbs.robomaster.com/wiki/1215716/85148) [41](https://bbs.robomaster.com/wiki/2555052/115542)</sup>.

## Read next

- **[TUP Mechanical Design Process Guide, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf)** `EN`: Start here: English design guide from first idea to drawings, with real beginner mistakes.
- **[CNC design rules, calculator and STEP checker for the Chinese shop Quanzhou Zhizao](https://github.com/yaohuihu2222/quanzhou-cnc-dfm-skill)**: CNC design limits, a hole and pocket calculator, and a script that checks your STEP files.
- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: English 2026 engineer robot report that shows how to reinforce bolted tube joints.
- **[Guangzhou Academy of Fine Arts Artlnnov R1 and R2 Robot Mechanical Report (RC2026)](../translations/mechanical/design-skills/gafa-artlnnov-rc-mechanical-2026/gafa-artlnnov-rc-mechanical-2026.pdf)** `EN`: English account of which filaments cracked under load on a ROBOCON robot, and what replaced them.
- **[Beginner mechanical tutorial 03: common parts and tools handbook](https://bbs.robomaster.com/article/1945317)**: Beginner handbook on screws, inserts, threadlocker and tools, with hole size tables (Chinese).
- **[TUP CNC Engraver Operating Rules, Shenyang Aerospace University](../translations/mechanical/manufacturing/tup-cnc-engraver-rules/tup-cnc-engraver-rules.pdf)** `EN`: English operating rules for a team's own CNC engraver; read it before you use one.

<details><summary>Sources (41)</summary>

1. [Central South University FYT Engineer Robot Mechanical Design (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf), FYT, 2026
2. [Nanjing Univ. of Sci. and Tech. Alliance: Engineer Technical Report (RM2024, 52 pages)](https://bbs.robomaster.com/article/43607), 2024
3. [HUST Langya (Wolf Fang) RM2023 Engineer Robot Technical Report](https://bbs.robomaster.com/article/9458), 2023
4. [NUDT Junlin 2025 spending review and 2026 resource plan, with budget spreadsheet](https://bbs.robomaster.com/wiki/23486459/854145), Junlin (National University of Defense Technology), 2026
5. [Dongguan University of Technology ACE: 2025 Engineer Robot Technical Report](https://bbs.robomaster.com/article/761042), 2025
6. [Shenyang Aerospace University TUP Team Technical Report (RMUC 2022)](https://bbs.robomaster.com/article/9046), 2022
7. [Step-climbing swerve chassis for hero, with front tracks and rear lift](https://bbs.robomaster.com/article/1969502), SKY Team (Hefei University of Technology), 2026
8. [Northeastern University TDT: RM2023 cost report](https://bbs.robomaster.com/article/9323), 2023
9. [RM2026 steered-wheel infantry: design validation and drop tests](https://bbs.robomaster.com/wiki/39659128/1682445), Cangqiong (Hefei University of Technology), 2026
10. [Seven-Axis Robot Arm Design Report (Mechanical Course Project, 2025)](https://bbs.robomaster.com/article/713286), 2025
11. [Dual-arm engineer mechanical design walkthrough, from swerve modules up](https://bbs.robomaster.com/wiki/36259839/1672391), FYT (Central South University), 2026
12. [Fengxinzi 2027 plan: root causes and fixes for last season's failures](https://bbs.robomaster.com/article/1980723), Fengxinzi (Chengdu University of Information Technology), 2027
13. [Budget for a one-robot RMUL 2027 season (65,000 RMB)](https://bbs.robomaster.com/wiki/103904966/2129179), Ouwo (Lanzhou University of Technology), 2027
14. [SCUT South China Tiger Wheel-Legged Infantry Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803656), 2025
15. [Guangzhou Academy of Fine Arts Artlnnov R1 and R2 Robot Mechanical Report (RC2026)](../translations/mechanical/design-skills/gafa-artlnnov-rc-mechanical-2026/gafa-artlnnov-rc-mechanical-2026.pdf), 2026
16. [Southwest Petroleum University Tieren (Iron Man) Season Plan (RMUC 2023)](https://bbs.robomaster.com/article/9211), 2022
17. [SCUT South China Tiger: Yingxing Engineer Robot Mechanical Design Report (2025)](https://bbs.robomaster.com/article/803707), 2025
18. [SCUT South China Tiger RM2025 TIG (Argon Arc) Welding Guide](https://bbs.robomaster.com/article/435141), 2025
19. [RM2023 Technical Report, Taiyuan University of Science and Technology NewMaker](https://bbs.robomaster.com/article/9414), 2023
20. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
21. [Mechanical Group Training Handbook V1.0 (SJTU Jiaolong, October 2020)](https://github.com/SJTU-RoboMaster-Team/Robomaster-training-handbook), 2020
22. [TUP Mechanical Design Process Guide, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf), TUP, 2025
23. [Ling BUG RM2026 handover review: people, code framework, robot testing](https://bbs.robomaster.com/article/1969866), Ling BUG, 2026
24. [Robot quality control process, from incoming parts to match day](https://bbs.robomaster.com/wiki/46329876/1884606), Cangxia (Fujian University of Technology), 2026
25. [Delta-arm custom controller design for an engineer robot](https://bbs.robomaster.com/wiki/36756457/1645628), Nangong Xiaoying (Harbin Institute of Technology, Shenzhen), 2026
26. [RM2025 tech notes: gimbal pitch feedforward, supercap, practice armor plate](https://bbs.robomaster.com/wiki/5322089/346452), WDR (Hefei University of Technology, Xuancheng), 2025
27. [Omni-wheel infantry mechanical design with adaptive suspension (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564555), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
28. [Engineer Robot Mechanical Design Report, GDUT DynamicX (RM2022)](https://bbs.robomaster.com/article/9114), 2022
29. [Xi'an UST QinFeng Three-Friction-Wheel Hero Robot Mechanical Design for RMUL (RM2026)](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf), QinFeng, 2026
30. [South China Univ. of Technology: Ciqian Sentry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803637), 2025
31. [Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf), wild wolf, 2026
32. [RM2026 engineer problem and fix log with version history (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638374), SuperPower (Tongji University), 2026
33. [Six-Axis Arm Engineer Robot Technical Report, RM2023 (Zhejiang University Hello World)](https://bbs.robomaster.com/article/9485), 2023
34. [Beginner mechanical tutorial 03: common parts and tools handbook](https://bbs.robomaster.com/article/1945317), AIM (University of Nottingham Ningbo China), 2026
35. [CNC design rules, calculator and STEP checker for the Chinese shop Quanzhou Zhizao](https://github.com/yaohuihu2222/quanzhou-cnc-dfm-skill), 2026
36. [RM2020 Livestream 12: Cost Management and Control in RoboMaster](https://bbs.robomaster.com/article/7058), 2020
37. [Jilin University TARS_Go Hero Mechanical Design Report (RM2023)](https://bbs.robomaster.com/article/9447), 2023
38. [Harbin Engineering University: Friction-Wheel Dart System Design Guide (RM2025)](https://bbs.robomaster.com/article/715236), 2025
39. [South China Agricultural University Taurus: Friction Wheel Tuning Guide for Hero (2025)](https://bbs.robomaster.com/article/813002), 2025
40. [Climber RM2025 resource review and budget](https://bbs.robomaster.com/wiki/1215716/85148), Climber (Changzhou University), 2025
41. [Team resources and budget: overspending review and 2025 fixes](https://bbs.robomaster.com/wiki/2555052/115542), Hotpot / Huoguo (Sichuan University), 2025

</details>

<sub>Written from 591 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
