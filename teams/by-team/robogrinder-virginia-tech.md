<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboGrinder (Virginia Tech)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 22 links · USA

Shares STM32 infantry firmware from the 2022 and 2024 seasons for the DJI Type C board, plus English guides on starting, funding and recruiting for a US team. Won the RMUL North America 3v3 title in 2025 and placed second in 3v3 at ARC 2026. Most items are in English, but the 2022 firmware README is in Chinese.

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [DIY half-length sentry rail built from Home Depot parts for about 190 USD](https://bbs.robomaster.com/article/4975) | article | Photo build log of a practice rail for the older rail-mounted sentry: glued 10 mm plywood layers on a zinc-alloy L-profile frame braced with steel cable. Held 30 kg without bending. About 20 hours of work plus glue drying. Receipt included. | RoboGrinder (Virginia Tech) |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RoboGrinder embedded manual (English) and STM32 VS Code setup guide](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme) `EN` | manual | Markdown guide to setting up an STM32 development environment in VS Code, plus a separate embedded robot manual file. JLinkARM.dll is included; the other installers come from the web or the team's Google Drive. | RoboGrinder (Virginia Tech) | [Embedded robot manual](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md) · [VS Code STM32 environment setup](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embed-envir-setup.md) |
| [RoboGrinder 2024 mini omni infantry firmware for the DJI Type C board](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp) `EN` | code | Keil MDK 5 and FreeRTOS firmware for a mini infantry with omni drive on the Type C board (STM32F407). README covers gyro and gimbal calibration, chassis motor ID setup and offline-module alarms, but still lists X-type mecanum wheels as hardware. | RoboGrinder (Virginia Tech) · 2024 | [Repo notes](../../notes/repos/robogrinder-at-virginia-tech-inf-mini-24-temp.md) · [2023 omni infantry code](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_omni_23) · [ICRA 2018 infantry code](https://github.com/RoboGrinder-at-Virginia-Tech/ICRA_18_inf) |
| [RoboGrinder 2024 RMUL infantry firmware (single barrel, M3508)](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp) `EN` | code | STM32F4 firmware for the Type C board using FreeRTOS, CubeMX and Keil MDK 5. README covers remote-stick calibration of gyro, gimbal and chassis motor IDs, plus module-offline alerts. Includes 2020 infantry user and developer manuals. | RoboGrinder (Virginia Tech) · 2024 | [Repo notes](../../notes/repos/robogrinder-at-virginia-tech-inf-24-temp.md) · [2020 infantry robot developer manual (PDF, Chinese)](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/doc/cn/2020%E5%B9%B4%E5%A4%96%E8%B5%A0%E6%AD%A5%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E5%8F%91%E6%89%8B%E5%86%8C.pdf) |
| [Virginia Tech operator client UI code for infantry and hero (RMUL NA 2022)](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI) | code | FreeRTOS task for STM32F4 that draws aim lines, auto-aim status and supercap voltage on the operator screen. Reads the robot ID from the referee serial port. Fixes text and float drawing in the Shandong UT code it extends. | RoboGrinder (Virginia Tech) · 2022 | [Repo notes](../../notes/repos/robogrinder-at-virginia-tech-infantry-client-ui.md) |
| [Virginia Tech 2022 infantry firmware for the DJI Type C board](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_22) | code | C firmware on STM32F407 HAL and FreeRTOS, with Keil and CubeMX projects. Chinese README explains gyro, gimbal and chassis motor ID calibration by remote stick gestures, plus OLED, buzzer and USB fault alerts. English readme is empty. | RoboGrinder (Virginia Tech) · 2022 |  |
| [Dynamixel servo driver for STM32 over UART (unfinished)](https://github.com/RoboGrinder-at-Virginia-Tech/Dynamixel) `EN` | code | STM32 HAL code over UART for Dynamixel H54-100, H54-200 and H42-20 actuators. Builds write, reboot and factory-reset packets with CRC. Reads and sync/bulk commands are missing and receive parsing is a stub. From December 2022. | RoboGrinder (Virginia Tech) |  |
| [RoboGrinder STM32 starter notes for the RoboMaster Type A board](https://github.com/RoboGrinder-ECE/Wiki) `EN` | wiki | Short English notes from 2019: a CubeMX and Keil walkthrough that blinks an LED on the STM32F427 Type A board, a CAN page, and PDFs of the DJI board guide and an STM32L4 CAN API migration note. | RoboGrinder (Virginia Tech) · GPL-3.0 | [First project walkthrough](https://github.com/RoboGrinder-ECE/Wiki/blob/master/FirstProject.md) · [STM32L4 CAN API migration note (PDF)](https://github.com/RoboGrinder-ECE/Wiki/blob/master/STM32L4%20CAN%20new%20API%20and%20migration.pdf) · [DJI Type A board user guide (PDF)](https://rm-static.djicdn.com/tem/RoboMaster%20Development%20Board%20Type%20A%20User%20Guide.pdf) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Small U-Net training pipeline for armor plate segmentation](https://github.com/RoboGrinder-at-Virginia-Tech/autoaim-unet-basic) `EN` | code | PyTorch Lightning code to train a U-Net on COCO-format armor plate data. W&B sweep script tunes small, medium, large and MobileNet models. No dataset included. Known issue: small model hits a cuDNN error at batch size 4 or more. | RoboGrinder (Virginia Tech) · 2026 |  |
| [Intel RealSense video recorder in C++](https://github.com/RoboGrinder-at-Virginia-Tech/cv_video_recording) `EN` | code | Records the color stream of an Intel RealSense camera (640x480, 30 FPS) to MP4 with OpenCV, starting a new file every minute until Esc is pressed. Small CMake project from November 2022 with no README. | RoboGrinder (Virginia Tech) |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RoboGrinder RG27 recruiting info packet](https://drive.google.com/file/d/1dPKVgfsZsqFPmRFKj1RKhFYBK3TIvm6W/preview) `EN` | PDF | PDF information packet for the RoboGrinder team's Fall 2026 recruiting, usable as an English example of a new-member handout. Hosted on Google Drive; the contents have not been checked. | RoboGrinder (Virginia Tech) · 2027 |  |
| ⭐ [RoboGrinder sponsorship tiers and packet (Virginia Tech)](https://robogrinder.org/sponsors/) `EN` | website | Four yearly tiers: Friend $290+, Bronze $2,990+, Silver $7,990+, Gold $14,990+. Perks run from a website logo to a resume book, robot and apparel logos, a shop tour and a custom outreach event. Links a sponsorship packet and a tax-deductible giving guide. | RoboGrinder (Virginia Tech) · 2027 | [Sponsorship packet (PDF)](https://robogrinder.org/packets/RoboGrinder_Sponsorship_Packet.pdf) · [Tax-deductible giving guide (PDF)](https://robogrinder.org/packets/RoboGrinder_Donation_Info.pdf) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [How to establish a RoboMaster team in the US, by Virginia Tech](https://bbs.robomaster.com/article/5489) `EN` | article | Captain's account of starting in 2016: finding a faculty advisor, getting $5,000 from the ECE department, and becoming a lab project to reach research funds and equipment. Also covers senior design credit and where to buy parts. | RoboGrinder (Virginia Tech) · 2019 | [Chinese version](https://bbs.robomaster.com/article/5497) |
| [Q&A for overseas teams: cost, sponsors, recruiting, shipping and vision (Virginia Tech)](https://bbs.robomaster.com/article/5492) `EN` | article | English answers from a US team that spent about $25,000 a year, mostly on mechanical work. Covers team structure, recruiting, sponsors, shop access, shipping robots to Shenzhen and vision hardware. Chinese version linked. | RoboGrinder (Virginia Tech) · 2019 | [Chinese version](https://bbs.robomaster.com/article/5496) · [Zyltech, suggested aluminum extrusion supplier](http://www.zyltech.com/) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RoboGrinder team site (Virginia Tech)](https://robogrinder.org/) `EN` | website | Virginia Tech team founded in 2016, with 72 members in five subteams. Covers its robots, results since 2017, sponsors and how to join. Won RMUL North America 3v3 in 2025 and took 2nd in 3v3 at ARC 2026. | RoboGrinder (Virginia Tech) | [GitHub organization](https://github.com/RoboGrinder-at-Virginia-Tech) · [YouTube channel](https://youtube.com/@vt_robogrinder) · [Instagram](https://instagram.com/vt_robogrinder) · [Robots page](https://robogrinder.org/robots/) · [Project page](https://linktr.ee/robogrinder) · [Info packet Fall 2026](https://drive.google.com/file/d/1dPKVgfsZsqFPmRFKj1RKhFYBK3TIvm6W/preview) |
| [RoboGrinder profile: Virginia Tech's team at the 2026 ARC Championship](https://eng.vt.edu/magazine/stories/fall-2026/robogrinder-virginia-tech-robotics-team.html) `EN` | article | Magazine feature on an 87-member team with five subteams. Covers its infantry, hero and sentry, a launcher with about 50 ms trigger delay, an Engineer in development, and a second-place 3-on-3 finish after a sentry failure. | RoboGrinder (Virginia Tech) · 2026 |  |
| [Virginia Tech RoboGrinder team profile (2018 season)](https://ece.vt.edu/research/annual-report/2019/robogrinder.html) `EN` | article | Department article, May 2019. Much of the team spent 2.5 months in China assembling and testing seven robots. Covers each robot type, a custom infantry supercapacitor, four team branches, and growth from 9 members (2016) to about 90. | RoboGrinder (Virginia Tech) · 2018 |  |
| [RoboGrinder GitHub organization (Virginia Tech)](https://github.com/RoboGrinder-at-Virginia-Tech) `EN` | code | C firmware for 2022 to 2024 infantry robots, including an omni-wheel version and a mini infantry, plus a VS Code setup guide for STM32, MATLAB ballistic fitting and a U-Net auto-aim notebook. | RoboGrinder (Virginia Tech) | [Repo notes: Inf_24_temp](../../notes/repos/robogrinder-at-virginia-tech-inf-24-temp.md) · [Repo notes: Inf_mini_24_temp](../../notes/repos/robogrinder-at-virginia-tech-inf-mini-24-temp.md) · [Repo notes: Infantry_Client_UI](../../notes/repos/robogrinder-at-virginia-tech-infantry-client-ui.md) · [VS Code STM32 setup guide](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme) · [Inf_24_temp (2024 infantry)](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp) · [Inf_mini_24_temp (mini infantry)](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp) · [Inf_omni_23](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_omni_23) · [Inf_22](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_22) · [MATLAB ballistic fitting](https://github.com/RoboGrinder-at-Virginia-Tech/MATLAB-Ballistic) |

## Events and results

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Virginia Tech RoboGrinder wins the 2025 North American 3v3 title](https://me.vt.edu/news/briefs/robogrinder-undergraduate-team-082025.html) `EN` | article | Department news brief on the 2025 win in San Diego. The team lost a group match to Colorado Boulder, then beat the four-time champions from Washington. Notes the autonomous robot's 3D LiDAR and camera fusion. | RoboGrinder (Virginia Tech) · 2025 |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Documentary episode on RoboGrinder at Virginia Tech](https://www.youtube.com/watch?v=dlOEqCMw1xI) `EN` | video | Episode 12 of the official 2019 documentary series spends 25 minutes with an American team. Auto-captions are tagged English, so it is the easiest episode for US readers to follow. | RoboGrinder (Virginia Tech) · 2019 |  |
| [RoboGrinder (Virginia Tech) YouTube channel](https://www.youtube.com/@vt_robogrinder) `EN` | website | Seven videos from the Virginia Tech team founded in 2016: a 2024 lab promo, two RMNA 2022 vlogs, a 2021 workshop tour, 2019 highlights and a product review. The team also posts on Bilibili. | RoboGrinder (Virginia Tech) | [2024 lab promo](https://www.youtube.com/watch?v=gSamMUlUCaA) · [RMNA 2022 vlog part 1](https://www.youtube.com/watch?v=15czgua10Ds) · [2021 workshop tour](https://www.youtube.com/watch?v=oF7OxgWJrtY) · [Team page on Bilibili](https://space.bilibili.com/3546890022946901) · [Team website](https://robogrinder.org/) |

## Parts and suppliers

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Video review of the Manifold Odin1 3D mapping sensor by RoboGrinder (Virginia Tech)](https://www.youtube.com/watch?v=3scf87C7sKM) `EN` | video | A 3-minute look at the Manifold Tech Odin1 module by the Virginia Tech team, covering core features and overall performance. The maker supported the video, so weigh the opinions accordingly. | RoboGrinder (Virginia Tech) · 2026 |  |
