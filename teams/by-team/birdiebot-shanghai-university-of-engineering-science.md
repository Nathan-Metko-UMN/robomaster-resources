<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Birdiebot (Shanghai University of Engineering Science)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 21 links · China

Shares its ROS 2 vision stack Bubble (2022 season, AGPL-3.0), a 2021 season folder covering hero, engineer, infantry, sentry and dart, and recorded 2020 lessons on mechanics, hardware and control. It also keeps a browsable copy of the official RMU 2027 rules Q&A with more than 740 answers. Most material is in Chinese, but Bubble also has English text.

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [BirdieBot browsable copy of the RMU 2027 official rules Q&A](https://birdiebot.org/rules/) | website | More than 740 official RMU 2027 rule answers on one page, grouped by topic. Each keeps its original number, asking team and a link to the official panel. Also groups repeated questions and lists open items. Last synced 23 December 2026. | Birdiebot (Shanghai University of Engineering Science) · 2027 |  |

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [SUES Birdiebot 2021 full lineup: hero, engineer, infantry, sentry and dart](https://bbs.robomaster.com/article/8481) | CAD | One Baidu Pan folder with the 2021 season hero, engineer, infantry, sentry and dart system from a team in its first in-person season. The drone is left out because it crashed before the pilot assessment. | Birdiebot (Shanghai University of Engineering Science) · 2021 | [Baidu Pan (code 2ux4)](https://pan.baidu.com/s/1Eewy6RWANZ8iEP6xAztkRw) · Baidu account needed |
| [Mechanical design software and part libraries used by BirdieBot](https://bbs.robomaster.com/article/6822) | article | Nine tools and tips with their uses: GearTrax for gears and belt pulleys, Mufeng toolbox for sprockets, Maidi and MISUMI part libraries, Motion Generator for linkages, KISSsoft, OptiStruct, Altium STEP export and AxGlyph. | Birdiebot (Shanghai University of Engineering Science) · 2020 | [Maidi part library download](http://www.maidiyun.com/download/) · [Motion Generator linkage design](http://cadcam.eng.sunysb.edu/) · [Blog post cited for OptiStruct](http://blog.sina.com.cn/s/blog_9e19c10b0102vj8x.html) |
| [SUES Birdiebot SolidWorks modeling rules for team files](https://bbs.robomaster.com/article/7340) | manual | Internal SolidWorks standard on Baidu Pan (code bj0p), written because small edits to models drawn by other members caused many errors. Aims to give all members the same modeling habits. The post itself does not list the rules. | Birdiebot (Shanghai University of Engineering Science) · 2020 | [Baidu Pan (code bj0p)](https://pan.baidu.com/s/1bJgoVE8GW9ON7coZwgCl1Q) · Baidu account needed |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Birdiebot Communication Protocol (BCP) specification](https://github.com/Ligcox/BTP_DM/blob/main/doc/%E6%9C%A8%E9%B8%A2%E9%80%9A%E8%AE%AF%E5%8D%8F%E8%AE%AE.pdf) | PDF | 10-page definition of the message protocol used by the team's BTP&DM perception and decision framework. Covers the frame format, basic configuration and a quick start. The repository was archived in August 2022. | Birdiebot (Shanghai University of Engineering Science) · Apache-2.0 | [PDF download](https://raw.githubusercontent.com/Ligcox/BTP_DM/main/doc/%E6%9C%A8%E9%B8%A2%E9%80%9A%E8%AE%AF%E5%8D%8F%E8%AE%AE.pdf) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [2020 hero robot firmware for STM32F427 (SUES Birdiebot)](https://github.com/13651924886/2020SUES_BDT-Hero) | code | C firmware for a hero on the STM32F427IIX, run by a simple task scheduler. Covers chassis, gimbal, PWM friction wheels, GM6020 feeder with limit switches, UART IMU and referee data. One-line README; code comments are in Chinese. | Birdiebot (Shanghai University of Engineering Science) · 2020 · Apache-2.0 |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Bubble ROS 2 vision stack: armor and rune detector and camera driver modules](https://github.com/Birdiebot/bubble_detector) `EN` | code | Two C++ modules split out of the ROS 2 Bubble stack. Per the README, armor detection uses classical vision and rune detection uses a neural network. The camera repo supports V4L, Daheng and Hikrobot cameras, each on its own branch. | Birdiebot (Shanghai University of Engineering Science) · 2022 | [Camera module](https://github.com/Birdiebot/bubble_camera) · [Bubble main repo](https://github.com/Birdiebot/bubble) · [Bubble documentation](https://birdiebot.github.io/bubble_documentation/) |
| [Bubble: ROS 2 vision and decision stack from Birdiebot](https://github.com/Birdiebot/bubble) `EN` | code | Entry repo that pulls in Birdiebot's ROS 2 modules: classic and YOLOv5 armor detection, rune detection (RMUC 2019-2022), aiming, state-machine decisions, microcontroller link and camera drivers. Has a docs site, ROS bag test data and a Jetson Docker image. | Birdiebot (Shanghai University of Engineering Science) · 2022 · AGPL-3.0 | [Documentation site](https://birdiebot.github.io/bubble_documentation/) · [bubble_detector (armor and rune detection)](https://github.com/Birdiebot/bubble_detector) · [bubble_contrib (aiming and decision)](https://github.com/Birdiebot/bubble_contrib) · [bubble_core (MCU communication)](https://github.com/Birdiebot/bubble_core) · [bubble_camera (camera drivers)](https://github.com/Birdiebot/bubble_camera) · [bubble_bringup (launch files and configs)](https://github.com/Birdiebot/bubble_bringup) |
| [Birdiebot RM2021 vision and decision framework (BTP&DM)](https://bbs.robomaster.com/article/8441) | code | Framework used on 2021 hero, infantry, sentry and radar. Has OpenCV armor and rune detection, deep learning target classification, match decision logic, and a serial protocol (BCP) with a live data viewer. | Birdiebot (Shanghai University of Engineering Science) · 2021 · Apache-2.0 | [English notes: Birdiebot serial protocol (BCP) between onboard computer...](../../notes/pdfs/electrical/birdiebot-serial-protocol-bcp-between-onboard-computer-and-embedded-co.md) · [GitHub repo](https://github.com/Ligcox/BTP_DM) |
| [Birdiebot basic training video for the algorithm group](https://www.bilibili.com/video/BV1La4y1475w) | video | Basic training video for the team's algorithm group, linked from the README of its BTP&DM project. The video page could not be opened for checking, so the exact topics are unconfirmed. | Birdiebot (Shanghai University of Engineering Science) |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Birdiebot 2022 campus contest kit: rules, training slides, forms and baseline robot](https://bbs.robomaster.com/article/9125) | template | Baidu archive (code jbty) and PDF from the team's first campus contest: four rule versions, training slides, sign-up and review files, a baseline robot model, schematic and PCB, control and vision starter files. The PDF covers what went wrong. | Birdiebot (Shanghai University of Engineering Science) · 2022 | [Baidu Pan (code jbty)](https://pan.baidu.com/s/1ZfJTlG0JrwuFmTouU6wvVQ) · Baidu account needed |
| [RM2022 campus contest and training camp plan at Shanghai University of Engineering Science](https://www.sues.edu.cn/_t528/4e/b9/c17466a216761/page.psp) | article | Notice from September 2021 covering sign-up, a two-day training camp, team forming, a technical report review and a December final. Tracks: management, engineering (omnidirectional vehicle) and power rune vision. PDFs attached. | Birdiebot (Shanghai University of Engineering Science) · 2022 | [Contest handbook (PDF)](https://www.sues.edu.cn/_upload/article/files/d5/1b/b25143dd45ffa0f4bfd5c3b7d09b/14236a1a-0337-4276-8283-aad897b0ac5b.pdf) · [Contest rules manual (PDF)](https://www.sues.edu.cn/_upload/article/files/d5/1b/b25143dd45ffa0f4bfd5c3b7d09b/2e836df0-209e-4f73-b953-22226ffa2483.pdf) · [RM2022 series invitation letter (PDF)](https://www.sues.edu.cn/_upload/article/files/d5/1b/b25143dd45ffa0f4bfd5c3b7d09b/9bc24d28-bd7d-42e6-a38c-05e2feb31597.pdf) |
| [BirdieBot publicity group: visual identity rules and content workflow](https://birdiebot.org/media/) | website | Shows how one team organizes publicity: brand colors with hex codes, logo, font and layout rules, group duties, and a workflow from topic choice to data review. Logo and other source files are internal and available only on request. | Birdiebot (Shanghai University of Engineering Science) |  |
| [RMUC 2023 season plan from Birdiebot](https://bbs.robomaster.com/article/9204) | report | PDF of the team's planning document for the RMUC 2023 season, shared in December 2022. The post gives no outline of its contents. | Birdiebot (Shanghai University of Engineering Science) · 2023 | [English notes](../../notes/pdfs/team-admin/birdiebot-2023-rmuc-season-plan-shanghai-university-of-engineering-sci.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/14/210004u7zun3qn71k1nueo.attach/上海工程技术大学%20木鸢Birdiebot战队%20规划文档.pdf) |
| [RMUC 2020 season plan: BirdieBot, Shanghai University of Engineering Science](https://bbs.robomaster.com/article/6678) | PDF | PDF plan for the team's full 2020 season, posted November 2019 with an invitation for suggestions. | Birdiebot (Shanghai University of Engineering Science) · 2020 | [English notes](../../notes/pdfs/team-admin/birdiebot-shanghai-univ-of-engineering-science-season-plan-rmuc-2020-f.md) · [2020 season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/28/183601zijts6ucfcumt0vv.attach/上海工程技术大学木鸢BirdieBot赛季规划.pdf) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [BirdieBot team website with group pages and season record](https://birdiebot.org/) `EN` | website | Team site with pages for mechanical, embedded, control, algorithm and media groups, plus results from 2021 to 2026, including RMUC national first prizes in 2022 and 2023. Links the team GitHub and a 2021 vision framework post. English version linked. | Birdiebot (Shanghai University of Engineering Science) | [Control group page](https://birdiebot.org/rowletbot/) · [Algorithm group page](https://birdiebot.org/algo/) · [Embedded group page](https://birdiebot.org/embed/) · [Mechanical group page](https://birdiebot.org/mech/) · [English version](https://birdiebot.org/en/) |

## Events and results

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMUL 2025 Shanghai station: press report from the host university's site](https://news.sues.edu.cn/49/f4/c13990a281076/page.htm) | article | Press report on the March 2025 event with 40 schools. Explains 3V3 victory points, infantry duels and the two-round engineer challenge, and lists winners: NJUST (3V3), Fudan University (infantry), Shanghai University of Electric Power (engineer). | Birdiebot (Shanghai University of Engineering Science) · 2025 | [2024 results: SJTU wins both events](https://news.sues.edu.cn/10/9b/c13990a266395/page.htm) · [2024 event report and format](https://news.sues.edu.cn/0a/3f/c13990a264767/page.htm) · [2025 second press report](https://news.sues.edu.cn/49/75/c13990a280949/page.htm) |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [SUES RoboMaster mechanical basics: chassis, gimbal, shooter and feeder](https://www.bilibili.com/video/BV1N7411m75S/) | course | Six recorded lessons: chassis (113 min), gimbal (103 min), shooter principles (82 min), feeder mechanisms (47 min), a CAD/CAE/CAM overview and SolidWorks working rules. Posted in 2020. | Birdiebot (Shanghai University of Engineering Science) · 2020 |  |
| [Birdiebot (SUES) control training: infantry code and chassis follow mode (4 parts)](https://www.bilibili.com/video/BV1he411x745/) | course | Four long 2020 lectures: microcontroller basics, robot hardware basics, a walkthrough of an infantry code framework, and the principle of chassis follow mode. | Birdiebot (Shanghai University of Engineering Science) · 2020 | [Chassis follow code walkthrough](https://www.bilibili.com/video/BV1gK411L7GY/) |
| [Birdiebot RoboMaster hardware basics course](https://www.bilibili.com/video/BV1zK41177Y6/) | course | Four lectures from 2020: overview of RoboMaster hardware, reading STM32 schematics, Altium Designer footprint libraries and schematic capture, and a short introduction to PCB layout. | Birdiebot (Shanghai University of Engineering Science) · 2020 |  |
| [Servo systems lectures: sensing parts, stepper, DC, brushless and AC motors](https://www.bilibili.com/video/BV1Hk4y1k7WY/) | course | 14 university lecture recordings shared as extra study for control and hardware members. Covers electronic parts and sensors, then the principles and control of stepper, DC, BLDC and asynchronous AC motors. | Birdiebot (Shanghai University of Engineering Science) · 2020 |  |
