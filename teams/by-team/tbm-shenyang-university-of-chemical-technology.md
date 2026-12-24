<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# TBM (Shenyang University of Chemical Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 8 links · China

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [3D-printed TB47/TB48 battery holder with gold-plated contacts](https://bbs.robomaster.com/article/1891722) | CAD | From about 8 RMB each. Holds 1.4 mm gold-plated copper contacts that closely match the official ones, sold on 1688 (a Chinese wholesale site). Printed in PETG-GF, tested on a drone. SolidWorks model, no STL. | TBM (Shenyang University of Chemical Technology) · 2026 · CC BY-NC-SA 4.0 | [Holder and contact models, SolidWorks (zip)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8131255577f14318a00e5be86b1478fe1781595006665/%E9%95%80%E9%87%91%E7%94%B5%E6%B1%A0%E6%9E%B6.zip) · [First version post, wall-plug contacts, about 3 RMB](https://bbs.robomaster.com/article/1889405) · [ZIP (Chinese)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8131255577f14318a00e5be86b1478fe1781595006665/镀金电池架.zip) |
| [JY60 gyro mounting board for the RoboMaster C board](https://oshwhub.com/grubaxu/tuo-luo-yi-an-zhuang-ban) | electronics | Small PCB that mounts a JY60 gyro above the C board, used on the gimbal of an omni-wheel infantry robot in RMUL 2025. Author estimates 50 RMB to build. Design opens in the EasyEDA editor; no BOM or attachments are posted. | TBM (Shenyang University of Chemical Technology) · 2025 · GPL 3.0 | [Infantry firmware that uses it (GitHub)](https://github.com/LTGBLSN/RM2025_infantry_robot) |
| [LTC7820 2:1 charge pump, 48 V to 24 V at 20 A](https://oshwhub.com/boynextdoorfa/48v-to-24v-15a-step-down-high-po) | electronics | Halves the input voltage without a large inductor, which saves weight on the drone. 60x60 mm, XT30 connectors, up to 52.2 V in. The author advises 10 A or less for long runs without a fan. Build cost is about 150 RMB. | TBM (Shenyang University of Chemical Technology) · 2025 · CC BY-NC-SA 3.0 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Omni-wheel infantry firmware walkthrough, TBM team 2025](https://www.bilibili.com/video/BV1NbjgzwE3r) | video | Video walkthrough of the team's 2025 omni-wheel infantry firmware, posted May 2025. The linked GitHub code targets an STM32F407 with FreeRTOS and is built with CubeMX and CLion (GCC, OpenOCD). | TBM (Shenyang University of Chemical Technology) · 2025 | [RM2025_infantry_robot source code](https://github.com/LTGBLSN/RM2025_infantry_robot) |
| [RM2026 sentry firmware for the RoboMaster C board (STM32F407)](https://github.com/LTGBLSN/RM2026_sentinel_robot) | code | C firmware for a sentry on the RoboMaster C board, using its onboard IMU. Built with STM32CubeMX, CLion, GCC and OpenOCD. The README is a few lines long and still carries the team's 2025 infantry title. | TBM (Shenyang University of Chemical Technology) · 2026 |  |
| [RM2025 omni-wheel infantry firmware for STM32F407](https://github.com/LTGBLSN/RM2025_infantry_robot) | code | C firmware for an omni-wheel infantry robot, built with CubeMX, CLion, GCC and OpenOCD. Uses a JY60 gyro mounted above the C board; the gyro mounting board is linked. The README is very short. | TBM (Shenyang University of Chemical Technology) · 2025 | [JY60 gyro mounting board (OSHWHub)](https://oshwhub.com/grubaxu/tuo-luo-yi-an-zhuang-ban) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Embedded learning path and entry tasks on the RoboMaster C board (RM2026 recruits)](https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document) | course | Step-by-step path on the RoboMaster Type C board: GPIO, UART, CAN motors, PID, RTOS, BMI088 IMU, omni chassis. Adds 2025-26 entry and second-stage tasks, a C basics PDF and the Type C manuals. Some steps rely on Bilibili courses. | TBM (Shenyang University of Chemical Technology) · 2026 | [English notes](../../notes/pdfs/learning/c-language-basics-223-page-beginner-course-notes-shared-by-the-syuct-e.md) · [Learning path (Markdown)](https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document/blob/main/%E7%94%B5%E6%8E%A7%E9%80%9A%E8%AF%86%E6%8A%80%E8%83%BD%E5%AD%A6%E4%B9%A0%E6%B5%81%E7%A8%8B%E6%96%87%E6%A1%A3.md) · [2025-26 entry tasks (Markdown)](https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document/blob/main/RM20252026%E7%94%B5%E6%8E%A7%E7%BB%84%E5%85%A5%E9%98%9F%E4%BB%BB%E5%8A%A1.md) · [Second-stage selection tasks (Markdown)](https://github.com/LTGBLSN/SYUCT_Electronic_Control_Learning_Document/blob/main/%E7%94%B5%E6%8E%A7%E7%BB%84%E7%AC%AC%E4%BA%8C%E9%98%B6%E6%AE%B5%E7%AD%9B%E9%80%89%E4%BB%BB%E5%8A%A1.md) · [Team RM2025 infantry code](https://github.com/LTGBLSN/RM2025_infantry_robot) |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Shenyang University of Chemical Technology TBM team Bilibili channel](https://space.bilibili.com/3546666533652549) | video | Video channel of the TBM RoboMaster team in Shenyang, with about 54 videos and 400 followers when indexed. | TBM (Shenyang University of Chemical Technology) |  |
