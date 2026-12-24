# Using open designs and code at ARC

[Home](../README.md) › [Guides](README.md)

**In short:** Do not field a copied design or copied code. Learn the method, make your own version, and disclose the source at inspection. Check every Chinese design against the [ARC limits](arc-dji-limits.md) first, because DJI's 2027 robots have different roles, a faster 42 mm launcher and different tasks. Version 1.1 of the ARC building specifications will rework the open-source rule<sup>[Q4]</sup>, so read it before you freeze a design.

## The open-source rule

- **Banned:** verbatim (copied) use of an open robot design, subassembly or code. Confirmed cases are subject to disqualification<sup>[R16]</sup>.
- **Allowed:** concepts, architectures, algorithms, and key dimensions or subcomponents<sup>[R16]</sup>. Our reading: a gear or a bracket is a subcomponent, a complete gimbal is a subassembly.
- **Disclose:** any use of an open design, during inspection<sup>[R16]</sup>. The manual gives no form for this. A team asked how to do it and got no method<sup>[Q4]</sup>.
- **Responsible:** the team captain<sup>[E65]</sup>.
- **Also banned:** reverse engineering or replication that violates intellectual property rights. ARC tells teams to respect the rights of DJI and RoboMaster<sup>[E5]</sup>.

ARC's own Q&A answers outrank the manuals. Official RoboMaster Q&A does not apply<sup>[E6]</sup>.

| Question | Official ARC answer |
|---|---|
| What is "verbatim"? | Work without a substantial transformation that took your members' understanding and labor<sup>[Q3]</sup> |
| Open vision pipeline, only tuned? | Not acceptable<sup>[Q3]</sup> |
| Only the input resolution changed for another camera? | Not acceptable<sup>[Q3]</sup> |
| Preprocessing changed? | Acceptable if preprocessing is a significant part of the pipeline<sup>[Q3]</sup> |
| Linking against an open component? | Acceptable if the component is not an entire system on its own. ARC points to Taproot, an open robot code library, as the example<sup>[Q3]</sup> |
| Open robot arm with your own code? | No ruling yet. Check again after version 1.1<sup>[Q4]</sup> |
| Official DJI robot kit, such as Type A? | We found no ruling. Ask through ARC's [Q&A form](https://forms.gle/a5sTr9pz3bcybqNP9) before you field one |
| Stock DJI drone with your own turret? | Generic off-the-shelf flight controllers, motors and propellers may be reused. ARC did not clearly rule on the complete airframe. Updated open-source rules will follow<sup>[Q27]</sup> |

DJI accepts one complete or three partial redesign steps<sup>[C26]</sup>. ARC has no such count, so passing DJI's test proves nothing at ARC.

## Third-party parts

Third-party subsystems are banned unless a rule says otherwise. ARC, DJI RoboMaster and your own team are not third parties<sup>[R16]</sup>.

- **Banned examples:** suspension modules, launchers, gimbals (aiming mounts), supercapacitor control boards, feeders, robot arms<sup>[R16]</sup>.
- **Allowed examples:** NVIDIA Jetson, STM32, LIDAR modules, 3D cameras<sup>[R16]</sup>.
- **Off-the-shelf test:** the product was on public sale before the registration deadline, serves a general market, and is not promoted mainly for one competition<sup>[R17]</sup>. The manual does not say which deadline counts. Team Registration ends December 31, 2026, and Event Registration ends March 14, 2027. ARC can still change these dates<sup>[P5]</sup>.
- **Certification:** electronics should meet the usual US safety and interference standards. ARC lists UL and FCC<sup>[R17]</sup>, but does not clearly say that they are mandatory.

So another company's board that is sold mainly to RoboMaster teams fails the test, even if its files are open.

## How to work with this library

This is our advice, not an ARC procedure.

1. Read the design for its method: layout, equations, control structure, test results.
2. Write your own requirements from the [ARC limits](arc-dji-limits.md).
3. Close the source. Draw your own CAD or schematic, or write your own code.
4. Link generic libraries (drivers, math, middleware). Write the robot logic yourself.
5. Keep a log for each subsystem: source link, version, license, what you took, what you changed, who did it, test evidence.
6. Have the responsible member explain the design without notes.
7. Bring a one-page source list to inspection.
8. Check licenses. NC means no commercial use, ND means do not share modified versions, GPL means publish your source when you share the code, and "not stated" means ask the team. ARC's conference rules say that code based on [Taproot](https://gitlab.com/aruw/controls/taproot) or [HuskyBot](https://gitlab.com/aruw/controls/huskybot), the University of Washington's control library and starter code for 1v1 teams, must be GPLv3 or AGPLv3<sup>[E48]</sup>.

## What to change in a Chinese design

| Check | In a 2027 Chinese design | At ARC |
|---|---|---|
| Robot roles | The Heavy Engineer assembles parts and also shoots 42 mm. RMUC has a radar and a drone hangar too<sup>[U22]</sup> | Split the roles. The engineer has no launcher<sup>[R19]</sup>. Only engineers may control objectives, the game pieces<sup>[E70]</sup>. No event lineup has a radar or hangar<sup>[E11] [E34] [E40] [E41] [E45]</sup> |
| 42 mm launcher | 16.5 m/s<sup>[U98] [L18]</sup>, up to 140 V<sup>[C38]</sup>. The ball weighs 44.5 g at RMUC<sup>[U62]</sup> and 41 g at RMUL<sup>[L31]</sup> | Retune to 15 m/s<sup>[E11]</sup>, 30 V<sup>[R18]</sup> and a 41 g ball<sup>[E24]</sup>. Above 15 m/s the launcher locks for 15 s, above 16.5 m/s for 20 s, above 18 m/s for the rest of the game<sup>[E26]</sup> |
| Armor mounts | Older designs may use another size or frame | Use only the official frame, unmodified<sup>[R42]</sup>. The hit face leans 15° from vertical (the manual gives 75° between its normal and the vertical axis), as at DJI<sup>[R44] [C77]</sup> |
| Engineer armor clearance | The load and the gripper may block one module<sup>[U146]</sup> | The event rule exempts only the objective<sup>[E68]</sup>. ARC answered that a gripper blocking the same module does not break that rule<sup>[Q31]</sup>. The clearance rule in the building specifications<sup>[R49]</sup> still applies and will change in version 1.1<sup>[Q30] [Q31]</sup> |
| Edges below 400 mm | Same 10 mm radius. DJI also suggests soft covers<sup>[C18]</sup> | 10 mm radius on exposed edges that can touch another robot's armor<sup>[R11]</sup>. This holds for every material, so a soft cover does not replace it<sup>[Q26]</sup> |
| Vision targets | Trained on old armor stickers, on field markers or on the Power Rune, RMUC's rotating light target<sup>[U55]</sup> | Armor shows a dot-matrix screen, as at DJI. The patterns will be published later<sup>[R10] [C18]</sup>. The 3v3 field list has no Power Rune<sup>[E15]</sup>. No AprilTags on the 3v3 and 1v1 fields<sup>[Q15]</sup> |
| Remote controllers | Same list in 2027<sup>[C15] [C16]</sup>. Older designs may use another model | Only DT7, FS-i6X, WFLY ET08, ET08A, ET16S, ET16<sup>[R8] [R9] [Q29]</sup>. A team asked about custom firmware and wiring. There is no answer yet<sup>[Q38]</sup> |
| Custom controller | Wired by rule<sup>[C22]</sup> | Also wired only<sup>[R13]</sup>, through the RJ45 port. No other team computer in the pilot room<sup>[E67]</sup> |
| Radios | RMUC allows a radar receiver<sup>[C16]</sup> and uses a UWB (radio) position module<sup>[C60]</sup> | Remove or disable all Wi-Fi and similar radios<sup>[R9]</sup>. No team wireless equipment in the competition areas<sup>[E64]</sup>, no wireless debuggers<sup>[E69]</sup>. The module list has no UWB, so replace its position data<sup>[R33]</sup> |
| Supercapacitor board | Often bought or copied | The team builds the power-control board<sup>[R62]</sup> |
| Chassis shutdown | Loads on the chassis port must lose power with it<sup>[C71]</sup> | When the chassis port switches off, all chassis motor controllers must lose power at once, including capacitor energy. A software stop is not enough<sup>[R40]</sup> |
| Capacitor management module (measures capacitor energy) | The rule text names infantry and sentry<sup>[C108]</sup>. The module table also lists the Heavy Engineer<sup>[C60]</sup> | Required on hero, engineer, infantry and sentry, even without capacitors<sup>[R63] [R64]</sup> |
| Computer | Open-source operating system only<sup>[C25]</sup>, price or computing limits<sup>[C32]</sup> | We found no such limits in the ARC specification. The off-the-shelf test applies<sup>[R17]</sup> |
| Certificates | Chinese CCC marks count as evidence for a general product<sup>[C32]</sup> | ARC names UL and FCC instead<sup>[R17]</sup> |
| Power and heat code | Levels, chassis types, sentry modes<sup>[U98] [U119]</sup> | Fixed values per robot and event<sup>[E11] [E12] [E13] [E34] [E40]</sup> |
| 17 mm charging light (UV light that makes the balls glow) | Not required at RMUL<sup>[C23]</sup> | Required on every robot that shoots 17 mm, also the drone<sup>[R15] [R22]</sup> |
| Sentry control | RMUC: semi-automatic option and commander orders<sup>[U118]</sup>, sends data to teammates<sup>[U26]</sup>. RMUL: fully automatic, no robot-to-robot communication<sup>[L21]</sup> | Fully autonomous<sup>[E12]</sup>. No communication through the referee system<sup>[E7] [E13]</sup>. ARC said yes to visible-light messages from teammates, but also yes to the question whether they break the rules. Ask again<sup>[Q11]</sup> |
| Sentry ammunition | RMUC: starts at 300 and can grow<sup>[U27]</sup>. RMUL: 750, fixed<sup>[L22]</sup> | Fixed: 750 in 3v3<sup>[E13]</sup>, 250 in the Sentry Tournament<sup>[E40]</sup> |
| Engineer tasks | RMUC: pull 400 g energy units off magnets<sup>[U47] [U61]</sup> and fit them on a Tech Core that changes its position and angle<sup>[U80] [U84]</sup>. RMUL needs no gripping<sup>[C34]</sup> | 100 mm cube<sup>[E20]</sup>, 500 mm pipes into a 52.5 mm hole 600 mm above the floor<sup>[E21]</sup>, 100 mm donuts from a pole<sup>[E22]</sup>. The gripper must release on power loss<sup>[E22]</sup> |
| Dart guidance | Green 520 nm light on a target on top of the base<sup>[U39]</sup>. The target may move<sup>[U121]</sup> | No green light<sup>[Q23]</sup>. Aim at the vertical lights beside the armor module<sup>[R30]</sup>. Any base armor hit that registers as a 17 or 42 mm impact counts<sup>[E46]</sup> |
| Drone | Tiny autonomous drone that hits its target<sup>[C41] [C42] [C44]</sup> | Design a different aircraft: 17 mm launcher, enclosed guards, 1.2 m/s wall test<sup>[R22]</sup>, 20 N guard test, more than 1500 mm of light strip<sup>[R23]</sup>, emergency propeller stop<sup>[R24]</sup>. Test it without GPS, because it may fly indoors<sup>[R22]</sup>. A pilot must fly it<sup>[E41]</sup>. No vertical safety rod required<sup>[Q34]</sup> |
| Robot height | Built for another field | Two low bars on the 3v3 field: 420 mm high (600 mm wide) and 300 mm high (1000 mm wide)<sup>[E23]</sup> |
| Size check | Storage size in one compliant pose<sup>[C33]</sup> | The storage pose must work powered on. Software limits do not count for the expanded size<sup>[R17]</sup> |
| Pneumatics | Carbon dioxide allowed. Hoses rated for the working pressure<sup>[C13]</sup> | Air or nitrogen only. Hoses rated for twice the maximum working pressure<sup>[R7]</sup> |
| Shell color | Same limit for the opponent's color<sup>[C19]</sup> | Purple always counts as the opponent's color<sup>[Q40]</sup>: at most 4 areas of 60x60 mm<sup>[R11]</sup> |

## What carries over unchanged

- **Referee system** (the official modules that measure power, shots and hits): DJI's organizers lend it to ARC<sup>[R32]</sup>. You may use your own modules, but the main control module must be ARC's loaner<sup>[R31]</sup>.
- **Communication code:** ARC points to the RoboMaster 2027 protocol<sup>[R8]</sup>. A parser that you wrote yourself stays useful.
- **Mounting geometry:** armor angle, height, stiffness and clear zones match DJI's<sup>[R44] [R45] [R48] [R49] [C77] [C78] [C79] [C82] [C83]</sup>. The engineer's clear zone will change.
- **Chassis wiring:** chassis boards stay separate from the gimbal and launcher supply. Only signal cables of 24 AWG or thinner may link them, with 50 mA at most in total<sup>[R40] [C72] [C73]</sup>.
- **Capacitor numbers:** at most 10 mF of other capacitors on the chassis port<sup>[R7] [C12]</sup> and 15 A per connector<sup>[R63] [C108]</sup>.
- **Damage model:** 200 HP (health points) per 42 mm hit and 20 HP per 17 mm hit<sup>[E26] [L33] [U68]</sup>. Heat of 10 per 17 mm shot and 100 per 42 mm shot<sup>[E26] [L33] [U69]</sup>. 60 J buffer energy<sup>[E27] [L34] [U70]</sup>.
- **17 mm ball and speed:** 3.2 g<sup>[E25] [L31] [U62]</sup>, 25 m/s<sup>[E13] [L19] [U25]</sup>.
- **Infantry in 1v1:** power, heat, health and ammunition equal RMUL<sup>[E34] [L44]</sup>. In both, a robot regains half of the damage it deals<sup>[E38] [L49]</sup>.
- **RoboMaster motors and boards:** DJI RoboMaster is not a third party<sup>[R16]</sup>, so we read the ban as not covering its products.
- **Methods:** control, estimation, ballistics, simulation and test procedures.

**Next:** [ARC and DJI limits side by side](arc-dji-limits.md) · [ARC 2027 season at a glance](arc-2027-season.md)

**Sources.** A letter and a number mark the source: R = [ARC Robot Building Specifications 1.0](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf), E = [ARC Events Manual 1.0](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf), P = [ARC Participant Manual 1.0](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Participant_Manual.pdf), Q = [official ARC Q&A sheet (question number)](https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true), C = [DJI 2027 Robot Specification Manual](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf), L = [DJI RMUL 2027 Rule Manual](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf), U = [DJI RMUC 2027 Rule Manual](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf). The number is the page of the PDF, or the question number for Q.

<sub>Written from the official manuals (ARC version 1.0) and Q&A and checked twice, December 2026. The current manual always decides.</sub>

[C12]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=12
[C13]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=13
[C15]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=15
[C16]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=16
[C18]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=18
[C19]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=19
[C22]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=22
[C23]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=23
[C25]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=25
[C26]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=26
[C32]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=32
[C33]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=33
[C34]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=34
[C38]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=38
[C41]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=41
[C42]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=42
[C44]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=44
[C60]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=60
[C71]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=71
[C72]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=72
[C73]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=73
[C77]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=77
[C78]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=78
[C79]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=79
[C82]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=82
[C83]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=83
[C108]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a3aab722e6444a4baaaa5d4d3eb87cb1793168309354/RoboMaster%202027%20University%20Series%20Robot%20Specification%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=108
[E5]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=5
[E6]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=6
[E7]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=7
[E11]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=11
[E12]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=12
[E13]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=13
[E15]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=15
[E20]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=20
[E21]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=21
[E22]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=22
[E23]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=23
[E24]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=24
[E25]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=25
[E26]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=26
[E27]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=27
[E34]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=34
[E38]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=38
[E40]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=40
[E41]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=41
[E45]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=45
[E46]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=46
[E48]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=48
[E64]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=64
[E65]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=65
[E67]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=67
[E68]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=68
[E69]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=69
[E70]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=70
[L18]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=18
[L19]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=19
[L21]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=21
[L22]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=22
[L31]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=31
[L33]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=33
[L34]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=34
[L44]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=44
[L49]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=49
[P5]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Participant_Manual.pdf#page=5
[Q3]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q4]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q11]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q15]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q23]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q26]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q27]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q29]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q30]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q31]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q34]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q38]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[Q40]: https://docs.google.com/spreadsheets/d/e/2PACX-1vSs4GiIhq2d259VWLSBI5EBmx3HQpX_QMh2yYZs21ygkvznMiPOgpa0M6S1P7yGiI6EpY1ovGUGba46/pubhtml?gid=2031279298&single=true
[R7]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=7
[R8]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=8
[R9]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=9
[R10]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=10
[R11]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=11
[R13]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=13
[R15]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=15
[R16]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=16
[R17]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=17
[R18]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=18
[R19]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=19
[R22]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=22
[R23]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=23
[R24]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=24
[R30]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=30
[R31]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=31
[R32]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=32
[R33]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=33
[R40]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=40
[R42]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=42
[R44]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=44
[R45]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=45
[R48]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=48
[R49]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=49
[R62]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=62
[R63]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=63
[R64]: https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=64
[U22]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=22
[U25]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=25
[U26]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=26
[U27]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=27
[U39]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=39
[U47]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=47
[U55]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=55
[U61]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=61
[U62]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=62
[U68]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=68
[U69]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=69
[U70]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=70
[U80]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=80
[U84]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=84
[U98]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=98
[U118]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=118
[U119]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=119
[U121]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=121
[U146]: https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf#page=146
