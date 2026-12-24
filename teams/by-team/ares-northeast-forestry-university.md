<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Ares (Northeast Forestry University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 24 links · China

Shares robot firmware for the 2018 hero, engineer and sentry, the 2022 drone gimbal (unfinished, Apache-2.0) and the 2023 sentry, plus 2018 CAD files, circuit boards and infantry vision code. The team reached the national top 8 in 2015, and its 2023 sentry reportedly won a national first prize. Everything is in Chinese, and most links state no license.

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Ares RM2018 second design report with attachments](https://bbs.robomaster.com/article/4262) | report | The team's second design report for RM2018 as a PDF, plus a ZIP of its attachments. The post does not describe which robots or topics the report covers. | Ares (Northeast Forestry University) · 2018 | [English notes](../../notes/pdfs/mechanical/ares-northeast-forestry-university-robomaster-2018-design-report-v2-0.md) · [Second design report (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/14/185954wnacat6fyeayb7ua.attach/东北林业大学-Ares战队-RMDK-2018-DDEPU-第2次设计报告.pdf) · [Report attachments (ZIP)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/14/190023wsihhw882h2mm982.zip/东北林业大学-Ares战队-RMDK-2018-DDEPU-第2次设计报告-附件包.zip) |

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Northeast Forestry University 2018 CAD pack: hero, engineer, infantry, sentry, drone](https://bbs.robomaster.com/article/4803) | CAD | Baidu Pan share posted after the 2018 season that, by its title, holds mechanical files for all five robot types. The post gives only the link and code, with no notes on formats or versions. | Ares (Northeast Forestry University) · 2018 | [Baidu Pan (code 652m)](https://pan.baidu.com/s/1hdjXMXZGsTlH2fPGDaWngQ) · Baidu account needed |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Robot circuit board set from Northeast Forestry University (2018)](https://bbs.robomaster.com/article/4806) | electronics | Baidu Pan folder of 2018 boards: MOSFET relay, gimbal, main controller, current sensing, SWD debug interface, center board and one for an island-climbing engineer robot. The post does not give chips or file formats. | Ares (Northeast Forestry University) · 2018 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Northeast Forestry University 2023 sentry firmware: chassis and gimbal boards](https://github.com/TDC-TangChaoBanLi/RM_SentryGimbal) | code | Two Keil projects in C with CubeMX files, one for the gimbal and one for the chassis. The author says the robot won a national first prize. The gimbal code adds a three-position patrol routine. No usable documentation. | Ares (Northeast Forestry University) · 2023 | [Chassis firmware](https://github.com/TDC-TangChaoBanLi/RM_SentryChssis) |
| [STM32 CAN filter setup and sending through all three mailboxes](https://ittuann.github.io/2021/12/25/CANFilter.html) | article | HAL code for filter setup, a C620 ESC send function that uses whichever of the three mailboxes is free, and a FIFO0 receive callback that fills message queues. Explains list and mask filter modes. Links the author's 2022 drone gimbal firmware. | Ares (Northeast Forestry University) · 2022 | [FreeRTOS basics](https://ittuann.github.io/2021/12/25/FreeRTOSBasic.html) · [WS2812 by SPI and DMA](https://ittuann.github.io/2022/05/15/ws2812.html) · [Power rune prop electronics](https://ittuann.github.io/2022/05/14/EnergyOrgan.html) · [Drone gimbal framework post](https://ittuann.github.io/2022/08/17/RMGimbal.html) · [Drone gimbal code](https://github.com/ittuann/RoboMaster_UAV-Gimbal_Ares2022) |
| [Northeast Forestry University RM2018 firmware: hero, engineer, sentry, supply station](https://bbs.robomaster.com/article/4804) | code | Forum post linking the team's Ares2018 GitHub repo. Lists code for the hero (gimbal and chassis), engineer (island-climbing and non-climbing versions), sentry (chassis and gimbal) and supply station. The post itself has no documentation. | Ares (Northeast Forestry University) · 2018 | [GitHub repository (now redirects to Zyxiv/-Ares2018)](https://github.com/InfiniteCooperation/-Ares2018/tree/master) |
| [ARES hero gimbal firmware (STM32F407, lead-screw pitch)](https://github.com/Wangfuhen/robomaster_heavy_robot) | code | Keil and FreeRTOS code for a hero gimbal whose pitch axis is a lead screw driven by an M3508 with C620. Covers gimbal, shooter, IMU, USB and remote control. Docs include a C620 protocol check and pitch-axis problem analysis. | Ares (Northeast Forestry University) |  |
| [RM2022 drone gimbal firmware framework for the RoboMaster C board](https://bbs.robomaster.com/article/9055) | code | STM32F407 and FreeRTOS framework in reusable layers with message passing. Covers GM6020 yaw, GM3510 pitch, Snail friction wheels and BMI088. Unfinished: paused after three drone crashes. | Ares (Northeast Forestry University) · 2022 · Apache-2.0 | [Source code (GitHub)](https://github.com/ittuann/RoboMaster_UAV-Gimbal_Ares2022) · [Project page](https://ittuann.github.io/2022/08/17/RMGimbal.html) · [GitHub](https://github.com/ittuann/RoboMaster-NEFU-Ares-UAVGimbal) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Northeast Forestry University 2018 infantry vision code: auto-aim and power rune](https://github.com/moxiaochong/NEFU-ARES-Vison-Robomaster2018) | code | C++ vision code from the 2018 season for infantry, covering aim assist plus the small and large power rune. The hero and sentry shared the aim-assist part. The README is one paragraph with no build steps. | Ares (Northeast Forestry University) · 2018 | [Forum post](https://bbs.robomaster.com/article/4807) |
| [Northeast Forestry University ARES vision project: short overview](https://blog.csdn.net/gitblog_00032/article/details/138149707) | article | Short introduction to the open-source vision project from Northeast Forestry University. It combines deep learning with computer vision algorithms to detect and locate targets on the field. | Ares (Northeast Forestry University) |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2021 season plan and team charter from Ares, Northeast Forestry University](https://bbs.robomaster.com/article/7672) | PDF | Planning PDF focused on the organization side: team culture, team building, and the team's charter and internal rules. | Ares (Northeast Forestry University) · 2021 | [English notes](../../notes/pdfs/team-admin/northeast-forestry-university-ares-rmuc-2021-season-plan.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/25/125017gmoxllmmm173bbzq.attach/东北林业大学%20Ares战队%20规划文档.pdf) |
| [Building a publicity group from one person to seven: a publicity lead's account](https://bbs.robomaster.com/article/5124) | article | Personal account of a first publicity group that fell apart and a second that held. Blames the losses on members not feeling involved and on recruiting the wrong people; open recruiting then brought in seven. | Ares (Northeast Forestry University) · 2019 |  |
| [RM2015 advisor recap with full season budget and funding sources](https://bbs.robomaster.com/article/1599) | article | Faculty advisor lists real 2015 numbers: 90,000 RMB spent (74,000 on robots, 16,000 on finals travel), 58,000 from prizes and sponsors, 40,000 from the school. Also covers bridging cash early in the season. | Ares (Northeast Forestry University) · 2015 |  |
| [RMUC 2022 season plan: Northeast Forestry University Ares](https://bbs.robomaster.com/article/8683) | PDF | Season planning PDF for the 2022 University Championship, written jointly by the whole team. The post itself gives no detail on the contents. | Ares (Northeast Forestry University) · 2022 | [English notes](../../notes/pdfs/team-admin/northeast-forestry-university-ares-rmuc-2022-season-plan.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/184029sd8o7f3so674sedl.attach/东北林业大学%2BAres%2B规划文档.pdf) |
| [Recruiting through a two-track campus contest, plus 2021 rule notes](https://bbs.robomaster.com/article/7798) | article | Selection by contest: first-years build a car from supplied material, older students add some design work, then each group sets further tasks. Rule notes argue for hero long-range accuracy and engineer ore mining speed. | Ares (Northeast Forestry University) · 2021 |  |
| [Northeast Forestry University Ares team promo video 2.0](https://bbs.robomaster.com/article/1551) | video | Second RoboMasters publicity video from the Ares team, posted in December 2015 and hosted on Tencent Video. The post gives only the link, with no production notes. | Ares (Northeast Forestry University) · 2016 | [Promo video 2.0 (Tencent Video)](http://v.qq.com/boke/page/x/0/9/x0174ai48u9.html) |
| [Northeast Forestry University's 2015 season story and tribute to its advisor](https://bbs.robomaster.com/article/1623) | article | A project manager recalls the first RoboMasters season: entering on a budget of about 90,000 RMB, weekly driver practice, the provincial contest and reaching the national top 8. A personal tribute with no technical detail. | Ares (Northeast Forestry University) · 2015 |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2023 technical report from Northeast Forestry University](https://bbs.robomaster.com/article/9464) | PDF | One PDF: the Ares team's technical report for the 2023 season. The post does not say which robots or subsystems it covers. | Ares (Northeast Forestry University) · 2023 | [English notes](../../notes/pdfs/mechanical/northeast-forestry-university-ares-2023-infantry-technical-report-omni.md) · [Ares technical report (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/18/203255pcohojol9kc89vhx.attach/东北林业大学%2BAres%2B技术报告.pdf) |
| [Ares team talk on winning a first prize at the 2015 contest](https://bbs.robomaster.com/article/1356) | article | Campus news report on a talk by three Ares members after their first prize. They describe the path from 3D modeling to building and competing, the roles they recruit for, and balancing the contest with classes. No technical files. | Ares (Northeast Forestry University) · 2015 |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2016 North Regional Group C match videos: Ares vs Mars and TDT1](https://bbs.robomaster.com/article/2747) | video | Four group-stage games of Northeast Forestry University's Ares: two against Mars (North China Electric Power University) and two against TDT1 (Northeastern University, China). Ares' hero reaches the resource island in Mars game 2. | Ares (Northeast Forestry University) · 2016 | [Ares vs Mars, game 1](http://v.qq.com/x/page/m0318bgg3i7.html) · [Ares vs Mars, game 2](http://v.qq.com/x/page/t0318rn6gyg.html) · [Ares vs TDT1, game 1](http://v.youku.com/v_show/id_XMTY0NTI3MDE0OA==.html?from=s1.8-1-1.2) · [Ares vs TDT1, game 2](http://v.youku.com/v_show/id_XMTY0NTM3MjQwMA==.html?from=s1.8-1-1.2) |
| [Northeast Forestry University Ares team Weibo account](http://weibo.com/u/5573466509) | community | Weibo account of the Ares team and its DJI robot club, opened in March 2015 for progress updates and team life. No sign of recent use was found. | Ares (Northeast Forestry University) · 2015 | [Launch post](https://bbs.robomaster.com/article/443) · [Team profile, 2018](https://www.robomaster.com/zh-CN/resource/pages/activities/897) · login may be needed |

## Parts and suppliers

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2016 beta 17 mm projectile test: weight, size and muzzle speed summary](https://bbs.robomaster.com/article/1873) | report | Averages 2.5 g, which is off the rulebook weight, and 16.8 mm diameter, with muzzle speed about equal to the old ball. Concludes that shooters can be designed to the rulebook's nominal values. Links the three detailed test posts. | Ares (Northeast Forestry University) · 2016 |  |
| [Action cameras with live HDMI output for the 2015 sentry video link](https://bbs.robomaster.com/article/549) | article | Compares cameras for DJI's HDMI video link. GoPro works but is costly. Xiaomi Yi works but needs a power bank for longer runs. The SJCAM-type camera they bought only played recordings over HDMI, so check live output before buying. | Ares (Northeast Forestry University) · 2015 |  |
| [Projectile test 1: measured weight against the nominal 2.8 g (2015)](https://bbs.robomaster.com/article/1803) | report | Short weighing test from December 2015. Projectiles with a nominal weight of 2.8 g averaged 2.5 g each on a household scale with 1 g steps, so the author offers it for reference only. Includes 5 photos. | Ares (Northeast Forestry University) |  |
