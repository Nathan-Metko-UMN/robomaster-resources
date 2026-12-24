<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboFuture (Zhejiang Fashion Institute of Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 9 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2022 course salon Zhejiang 03: tuning infantry ballistics](https://www.bilibili.com/video/BV13V4y1j7uR/) | video | Replay of a 2022 university course salon talk on tuning infantry ballistics, team structure and solving season preparation problems. The video page has no course summary but links a forum thread with past salons and slides. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2022 | [Forum post](https://bbs.robomaster.com/article/8876) |
| [RM2025 pneumatic hero robot CAD from RoboFuture](https://bbs.robomaster.com/article/716321) | CAD | Parasolid x_t model of a pneumatic hero, exported from SolidWorks 2023. CAD only: build notes were promised for later. Cites earlier hero designs from TRoMaC (2024) and Taurus (2023, pneumatic). | RoboFuture (Zhejiang Fashion Institute of Technology) · 2025 | [Pneumatic hero model (x_t)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/63b1200f0c6447578106f719f3269ed01749099229869/气动HERO.x_t) |
| [RM2018 hero and engineer robot CAD from Robofuture](https://bbs.robomaster.com/article/4708) | CAD | SolidWorks 2016 models of the hero and engineer robots in both their regional and finals versions. The team says the regional design, including its lift, held up in long use but still has some flaws. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2018 | [Finals hero and engineer (RAR, file name says...](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201808/28/220320o9a799xmhgl177u9.rar/总决赛工程英雄链接.rar) · [Regional engineer CAD (RAR)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201807/05/211001skjwjqnl5eg4kn5e.rar/工程.rar) · [Regional hero CAD (RAR)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201807/05/211124wmbk5ja2gibvigk7.rar/英雄.rar) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [2021 mecanum infantry firmware for the DJI Type C board](https://github.com/Robofuture-RM/Infantry-Arc) | code | STM32CubeIDE and FreeRTOS project for two Type C boards; shorting PB12 selects gimbal or chassis code. README has a wiring diagram and LED/buzzer fault tables for each motor and link. The PC link to the gimbal board is unfinished. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2021 · MIT | [Repo notes](../../notes/repos/robofuture-rm-infantry-arc.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Power rune aiming scripts in Python with YOLOv5 and a Galaxy camera](https://github.com/Octoberes/Robomaster) | code | Windmill scripts for the power rune. WindMillSolution.py runs YOLOv5, estimates distance, computes gimbal yaw and pitch, and sends them over serial with CRC8. Bundles the Galaxy camera SDK. No trained weights or usage guide. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2021 | [WindMillSolution.py](https://github.com/Octoberes/Robomaster/blob/master/WindMillSolution.py) · [WindMill_5.py](https://github.com/Octoberes/Robomaster/blob/master/WindMill_5.py) |
| [Python serial link between radar station and referee system (RM2021)](https://bbs.robomaster.com/article/8699) | article | Python version of the official serial protocol, so the radar computer talks to the referee system without a C board. Explains a CRC16 mismatch with Python's crc library, fixed by reversing the output. Code is shown only as screenshots. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2021 | Code only as screenshots; the attachment failed to upload |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Campus robot battle event plan by RF-CLUB (2015)](https://bbs.robomaster.com/article/1165) | article | Application for a public drive-a-robot event in November 2015: 4 x 6 m wooden arena with a winding obstacle section and a closed clear battle zone, two robots per team, 3-minute rounds decided by remaining health. Also gives venues and entry conditions. | RoboFuture (Zhejiang Fashion Institute of Technology) | [Part 2: staffing, publicity and goals](https://bbs.robomaster.com/article/1166) · [Supply list PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/26/124622lm9uilmxyl4xiabx.attach/物资清单.pdf) |
| [RF-CLUB one-month new-member training plan and first-cycle schedule](https://bbs.robomaster.com/article/1025) | article | Beginner plan for electronics, mechanical and logistics recruits: soldering, circuits, C and Keil, CAD, SolidWorks, machine tool safety, purchasing and stores. A second post gives the evening timetable, ending in an elimination test. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2016 | [First-cycle training timetable (Oct 10-25, 2015)](https://bbs.robomaster.com/article/1026) |
| [RF-CLUB two-week new member training timetable, autumn 2015](https://bbs.robomaster.com/article/1079) | template | Two-week evening timetable (Oct 26 to Nov 8, 2015) with parallel tracks for Keil programming, Altium circuit design, manual and CNC turning, bench fitting and chassis CAD. Wider goal: newcomers build their own robot in four months. | RoboFuture (Zhejiang Fashion Institute of Technology) · 2016 | [English notes: Two-week member training timetable, RF-CLUB, Zhejiang...](../../notes/pdfs/team-admin/two-week-member-training-timetable-rf-club-zhejiang-fashion-institute.md) · [Second cycle training timetable (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/12/154147jzxlxca1whf1afy0.attach/2015年届机械与电子创新协会第二周培训计划表.pdf) · [Companion post on the plan's goals](https://bbs.robomaster.com/article/1080) · [Follow-up post on training and motivation](https://bbs.robomaster.com/article/1118) |
