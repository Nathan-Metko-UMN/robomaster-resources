<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# WGSPARK (Zhengzhou University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 10 links · China

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Zhongzhou Zhulong RMUL 2026 full-robot review: lap times and hit rates](https://bbs.robomaster.com/wiki/29664700) | wiki | Technical review submission. Lap times on a square track: infantry 12.20 s, hero 12.5 s, sentry 18.46 s. Hit rates on a spinning small plate at 3 m: 30%, 15% and 70%. The infantry duel section is an unfilled template. | WGSPARK (Zhengzhou University) · 2026 · CC0 1.0 | [Infantry function tests](https://bbs.robomaster.com/wiki/29664700/1333905) · [Hero function tests](https://bbs.robomaster.com/wiki/29664700/1333904) · [Sentry function tests](https://bbs.robomaster.com/wiki/29664700/1333903) · [Engineer function tests](https://bbs.robomaster.com/wiki/29664700/1333916) |
| [RM2019 design report graded B, Zhengzhou University](https://bbs.robomaster.com/article/5601) | report | Design report for the 2019 season that the team says received a B grade. Most sections were revised at least twice. Hosted on Baidu Pan; the post does not list the contents. | WGSPARK (Zhengzhou University) · 2019 | [Baidu Pan (code 3ch9)](https://pan.baidu.com/s/1ofLr0zLftvBbSCuqluUbqQ) |

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Budget omni-wheel chassis for bottom-feed infantry and sentry robots](https://bbs.robomaster.com/article/1937999) | CAD | STEP model of a 560 mm square, 12 kg chassis. Holds about 800 rounds, costs about 5,000 RMB without drive motors, and has suspension units that come off with four screws. Stable but average in performance. The feeder is not included. | WGSPARK (Zhengzhou University) · 2026 · CC BY 4.0 | [Chassis assembly (STEP, 56 MB)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/66bb6e8171c74201a983ab85f593b1ca1785262889606/%E6%AD%A5%E5%85%B5%E6%80%BB%E8%A3%85.STEP) · [STEP (Chinese)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/66bb6e8171c74201a983ab85f593b1ca1785262889606/步兵总装.STEP) |
| [Redesigning official RM2015 chassis parts for cheaper machining](https://bbs.robomaster.com/article/194) | article | Worked examples with images: milled supports become sheet metal, a body shell mount is 3D printed with a wider base to limit warping, and a bearing seat quoted at 150 RMB is split into sheet metal and engraved acrylic. | WGSPARK (Zhengzhou University) · 2015 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2026 engineer robot firmware for STM32H723 (three boards)](https://github.com/no-saying/2026_zzu_engineer) | code | FreeRTOS firmware for chassis, remote-receiver and gimbal boards, adapted from Hunan University's basic_framework. Adds claw control, power limiting and a buffer that aligns vision data in time. Drives DJI, DM, GO, HT04 and LK motors. | WGSPARK (Zhengzhou University) · 2026 | [Repo notes](../../notes/repos/no-saying-2026-zzu-engineer.md) · [Code tour](../../notes/code-tours/no-saying-2026-zzu-engineer.md) · [Base framework (Hunan University basic_framework)](https://gitee.com/hnuyuelurm/basic_framework) · [STM32H723 port of the framework...](https://gitee.com/LitzJ/basic_framework_mc02) |
| [Zhongzhou Zhulong wheel-legged infantry firmware with LQR (STM32H723)](https://github.com/no-saying/2027_legged_infantry_mc02) | code | Chassis firmware adapted from Nanchang Hangkong University's MC02 framework. Adds power limiting and a buffer of up to 20 past cycles to fix vision timing offset. Repo is labeled 2027, but its README says 2026. | WGSPARK (Zhengzhou University) · 2027 · MIT | [NCHU base framework (Gitee)](https://gitee.com/LitzJ/basic_framework_mc02) · [Hunan University basic_framework (Gitee)](https://gitee.com/hnuyuelurm/basic_framework) |
| [Zhulong 2026 hero robot firmware based on Hunan University's basic_framework](https://github.com/no-saying/2026_ZZU_Hero) | code | STM32F407 and FreeRTOS code for gimbal, chassis, shooter and supercap. Adds VT13 remote support with CRC16, and fixes a USB stack overflow, a USART busy check and CMake link order in the Hunan University framework. | WGSPARK (Zhengzhou University) · 2026 · MIT | [Repo notes](../../notes/repos/no-saying-2026-zzu-hero.md) · [Repo notes: basic_framework](../../notes/repos/hnuyuelurm-basic-framework.md) · [Upstream basic_framework](https://github.com/HNUYueLuRM/basic_framework) |
| [RT-Thread drivers for C610, C620, GM6020, BMI088 and IST8310](https://github.com/PermissionDenied7335/Robomaster_RTT_Drivers) | code | C drivers for the RT-Thread V1 driver framework: C610 and C620 ESCs, GM6020 motor, BMI088 IMU and IST8310 magnetometer. The readme says they are used on the team's 2024 season sentry. | WGSPARK (Zhengzhou University) · 2024 · Apache-2.0 | [Driver sources](https://github.com/PermissionDenied7335/Robomaster_RTT_Drivers/tree/main/src) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2020 season plan: Zhengzhou University WG_SPARK](https://bbs.robomaster.com/article/6703) | PDF | Season plan PDF that the Zhengzhou University team released for RMUC 2020. Posted November 2019; the post gives no summary of the contents. | WGSPARK (Zhengzhou University) · 2020 | [English notes](../../notes/pdfs/team-admin/zhengzhou-university-wg-spark-2020-rmuc-season-plan.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/29/221644mk029zddn223duk1.attach/郑州大学WG_SPARK战队赛季规划.pdf) |
| [Zhengzhou University drone base: 2015 recruiting recap and lessons learned](https://bbs.robomaster.com/article/1821) | article | Steps for a campus recruiting drive: posters, booth, sign-up records and first meeting. Lists what went wrong: most posters torn down by the next day, too few helpers, few photos, and text sign-ups not asked to come to the booth. | WGSPARK (Zhengzhou University) · 2016 | [Longer recap with first member meeting](https://bbs.robomaster.com/article/1780) |
