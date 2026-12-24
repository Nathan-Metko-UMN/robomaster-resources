<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# PoTenTial (Nanjing University of Posts and Telecommunications)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 15 links · China

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMUL 2026 field model updated to rule manual V1.2.0](https://bbs.robomaster.com/article/1639469) | CAD | Team-made STEP model of the RMUL 2026 field. The official model stayed at V1.0.0 after rule manual V1.2.0 changed some dimensions, so this version applies those changes. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · CC BY-NC-SA 4.0 | [RMUL 2026 field, manual V1.2.0 (STEP)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/340f0271c5644767a3a3755a74f1c5491771663032253/RMUL2026.step) |

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2026 low-cost RMUL sentry with two steering wheels and dual yaw](https://bbs.robomaster.com/article/1969325) | CAD | STEP model of a budget sentry: two diagonal steering wheels plus cheap ball casters, low-cost yaw axis and dampers, M3508 feeder and a 600-700 round magazine. Built on Shenzhen University's chassis and USTC RoboWalker's gimbal. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · CC BY-NC-SA 4.0 | [Sentry model (STEP)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/3b6a5eaff2594308a6c1d9abecf70e651789218541378/南邮25-26赛季哨兵.step) |
| [Beginner robot files for the RoboMaster campus freshman contest](https://bbs.robomaster.com/article/811106) | CAD | Two downloadable robot packages, an example car and the 2023 version of the team's No. 1 starter robot, plus a bill of materials. Shared to help first-year students enter the campus contest. The post does not describe the archive contents. | PoTenTial (Nanjing University of Posts and Telecommunications) | [Example car (7z)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f9f2920cb8754affb1475410820b6dea1758097904925/机甲小师示例小车.7z) · [Starter robot No. 1, 2023 version (7z)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6060d547537f40c0bc1096022408d9e91759311178421/机甲小师壹号2023版.7z) · [Bill of materials (xlsx)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/324873b48be94034a35eae1bceb860f71759311390620/材料明细表.xlsx) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [N630 VESC-based motor ESC for M3508 and M2006](https://bbs.robomaster.com/article/811470) | electronics | Motor ESC simplified from the VESC 6 hardware, with a zip download. Reads M3508 and M2006 encoders and tunes with the VESC desktop tool. To build firmware, set the 1 mOhm shunt and 50x amplifier gain. The usage guide is a linked WeChat article. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2025 | [N630 ESC open-source package (ZIP)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/29d07313ab11439592af648faf801a9a1758714256381/南邮N630电调开源.zip) · [Usage tutorial (WeChat article)](https://mp.weixin.qq.com/s/eo4Z7zX9QEANzh_B1-b1Pw) |
| [ESP32-C3 UART to ESP-NOW bridge for RoboMaster protocol frames](https://github.com/njupt-robomasters/c3-sender) | code | PlatformIO firmware that relays whole RoboMaster 2026 V2.0.0 protocol frames, up to 1470 bytes, both ways between two ESP32-C3 boards at 921600 baud. No CRC check or retransmission. Includes wiring table and fault notes. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 | [Repo notes](../../notes/repos/njupt-robomasters-c3-sender.md) |
| [UART-to-CAN bridge firmware for a power distribution board (STM32F042)](https://github.com/njupt-robomasters/uart2can) | code | Firmware that converts between UART and CAN in both directions on the team's power distribution board. STM32F042 with a CubeMX .ioc file, CMake build and ring buffer code. No README and no board files. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RMPP: NJUPT Potential robot firmware for STM32F407 boards](https://github.com/njupt-robomasters/rmpp) | code | One CMake project with an app per robot type plus examples, over shared libraries for motors, PID, IMU, remote and referee system. Board support uses CubeMX. README covers CLion, VS Code and command-line builds with OpenOCD flashing. | PoTenTial (Nanjing University of Posts and Telecommunications) | [Repo notes](../../notes/repos/njupt-robomasters-rmpp.md) · [Code tour](../../notes/code-tours/njupt-robomasters-rmpp.md) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Campus contest kit: rules, DIY referee system hardware and software, trophies](https://github.com/njupt-robomasters/SmallMaster) | electronics | Files for running a campus match between small cars that fire water gel balls: editable rules, referee system PCB and 3D model folders, hit-sensing armor plate code, player and referee apps, trophies, graphics and hosting steps. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 | [English notes](../../notes/pdfs/team-admin/njupt-potential-team-rules-for-its-freshman-campus-gel-ball-robot-cont.md) · [Repo notes](../../notes/repos/njupt-robomasters-smallmaster.md) · [Code tour](../../notes/code-tours/njupt-robomasters-smallmaster.md) · [Referee system PCB and 3D model folders](https://github.com/njupt-robomasters/SmallMaster/tree/master/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F) · [Code: armor plate, player client, referee client...](https://github.com/njupt-robomasters/SmallMaster/tree/master/code) · [Contest rules (PDF)](https://github.com/njupt-robomasters/SmallMaster/blob/master/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/RoboMaster%E6%A0%A1%E5%86%85%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99.pdf) · [Contest highlights video](https://www.bilibili.com/video/BV1rbUkBVELW) · [Full contest recording with commentary](https://www.bilibili.com/video/BV1k1C9BYEXR) · [Rulebook PDF](https://raw.githubusercontent.com/njupt-robomasters/SmallMaster/master/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/RoboMaster%E6%A0%A1%E5%86%85%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99.pdf) |
| ⭐ [MiniArmor: half-size light-up armor plate souvenir](https://github.com/njupt-robomasters/MiniArmor) | electronics | Team giveaway about half the size of an official armor plate, powered by a CR1220 coin cell. Includes 3D models, print slicing files, an EasyEDA (LCEDA) board project, photos and a parts list. Shell is a two-color 3D print. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · CC BY-SA 4.0 | [Forum post](https://bbs.robomaster.com/article/1883403) · [Design files, RMUL 2026 edition (zip)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/11592b08cc4d49a799ed6c2d95feaeee1776012286180/迷你装甲板_2026联盟赛周边版.zip) |
| [Printable trophies for a campus RoboMaster contest](https://bbs.robomaster.com/article/830204) | CAD | Two models on MakerWorld China: a champion's cup and a best-creativity cup with the cartoon dragon Nailong. Tips: silk gold PLA, a metal weight in the column, denser infill in the base, gold foil outside. Logo editable in SolidWorks 2025. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · Non-commercial use only | [Champion's cup (MakerWorld China)](https://makerworld.com.cn/zh/models/1776447-robomasterguan-jun-jiang-bei) · [Best-creativity cup, Nailong version (MakerWorld...](https://makerworld.com.cn/zh/models/1776407-robomasterxiao-nei-sai-jiang-bei-zui-jia-chuang-yi) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NJUPT Potential channel with 31-video campus contest archive](https://space.bilibili.com/3546863781283927) | community | Official channel. A 31-video playlist holds matches of the November 2025 campus contest, useful as a picture of a small in-house RM event. Also has a league season review and wheel-legged robot clips. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 | [Campus contest playlist](https://space.bilibili.com/3546863781283927/channel/collectiondetail?sid=6774346) · [Campus contest highlights](https://www.bilibili.com/video/BV1rbUkBVELW) · [2026 league season review](https://www.bilibili.com/video/BV1dPSDBxEPS) |
| [NJUPT's Potential team: visit vlog and league season review](https://www.bilibili.com/video/BV1XvnizoE6o) | video | Visit to a young team (5:52), covering its campus contest through to its self-made ESCs. A second video (5:25) reviews the league season the team calls its first milestone. | PoTenTial (Nanjing University of Posts and Telecommunications) | [League season review](https://www.bilibili.com/video/BV1dPSDBxEPS) |
| [NJUPT Potential team takes third at the RMUL 2026 Jiangsu station](https://news.njupt.edu.cn/2026/0331/c7822a298860/page.htm) | article | The school's best league result, at a 30-team stop in Jiangyin that ended March 29, 2026. Notes that the engineering lab teaching department founded the team and supplies its space, equipment and technical support. | PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 |  |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [LoopMaster: live variable scope for ARM MCUs over SWD](https://github.com/njupt-robomasters/LoopMaster) | tool | Python GUI that reads variables from a running Cortex-M chip through a CMSIS-DAP/DAPLink probe and plots them at preset rates of 1 to 1000 Hz. Parses ELF/AXF symbols, expands structs and exports CSV. Uses pyOCD and PySide6. Archived repo. | PoTenTial (Nanjing University of Posts and Telecommunications) | [Repo notes](../../notes/repos/njupt-robomasters-loopmaster.md) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NJUPT Potential team on GitHub](https://github.com/njupt-robomasters) | code | 11 repos. LoopMaster (archived, last updated May 2026) reads microcontroller variables live over SWD with a DAPLink probe and plots them. Also the VESC-based N650 ESC, SmallMaster campus contest material, a UART-CAN bridge and a mini armor plate. | PoTenTial (Nanjing University of Posts and Telecommunications) | [English notes: NJUPT Potential team: rules for its freshman campus...](../../notes/pdfs/team-admin/njupt-potential-team-rules-for-its-freshman-campus-gel-ball-robot-cont.md) · [Repo notes: LoopMaster](../../notes/repos/njupt-robomasters-loopmaster.md) · [Repo notes: SmallMaster](../../notes/repos/njupt-robomasters-smallmaster.md) · [Code tour: SmallMaster](../../notes/code-tours/njupt-robomasters-smallmaster.md) · [LoopMaster variable scope (archived)](https://github.com/njupt-robomasters/LoopMaster) · [SmallMaster campus contest](https://github.com/njupt-robomasters/SmallMaster) · [MiniArmor](https://github.com/njupt-robomasters/MiniArmor) · [UART to CAN bridge](https://github.com/njupt-robomasters/uart2can) · [vesc_tool in Chinese](https://github.com/njupt-robomasters/vesc_tool-zh) |
