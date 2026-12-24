# Qilu University of Technology Adam: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9226 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from a small-budget team, with design choices for every robot, training schedules, funding and team rules. -->

Season plan (67 pages, December 2022) by a third-year, low-budget team for RMUC 2023. It covers every robot, staffing, training, budget, publicity and team rules. It is a plan, not test results, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/19/172144hm09d9r3xiwz4xrm.attach/%E9%BD%90%E9%B2%81%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6Adam%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3%20.pdf) · [Forum post](https://bbs.robomaster.com/article/9226) · 67 pages · Adam, Qilu University of Technology · 2023

## Key points

- Budget: the plan needs 158,245 yuan. Expected income is 80,000 from the school and 40,000 from the advisor in cash, plus goods worth 10,000 each from companies and former members. The team states it has a funding gap and warns it may grow.
- Workshop: one lab, one small engraving machine and three desktop 3D printers, with no metal machining. Metal parts and PCBs go to outside shops, so the plan lists bad tolerances and trouble finding shops for non-standard parts as risks.
- Sentry: enlarged infantry chassis frame with an extra main beam, stiffer springs and shared infantry wheel modules for quick swaps. A 750-round magazine sits in the gimbal neck and feeds two independent shooters through the pitch axis, driven by two GM6020 motors.
- Sentry autonomy: LiDAR plus depth camera for SLAM, localization and path planning, with a decision tree for behavior. The team was starting this from zero, and embedded control passes referee system data to the onboard computer.
- Engineer: with no engineer know-how carried over from last season, the team rejected a robot arm and split the ore exchange motion into stages. X uses an electric push rod, Y a lead screw, Z a two-stage lift, and roll, yaw and pitch each get their own motor.
- Dart launcher: extension-spring launch with pitch fixed to remove a source of error, so range is set by launch speed. Yaw moves 15 degrees each way using a GM6020 and gears. Darts have a fixed core and replaceable outer skin to speed up iteration.
- Infantry: goals are lower weight, a redesigned suspension, a crossed roller bearing on yaw for ramp jumps, a quick-release gimbal and a microswitch in the ammo feed. The risk list names overly stiff springs as a cause of a rough ride on the bumpy road.
- Hero: work targets better 42 mm projectile positioning, a jam-free 80-round feed, lower weight for ramp jumps, and drop compensation for lob shots. Staff shortages paused it until the sentry design was finished.
- Auto-aim: classical detection is combined with YOLO, and an extended Kalman filter predicts target motion. Old vision code was lost because members kept private copies, so the code moved to GitHub.
- Longer-term work: a wheel-legged balancing infantry chassis was designed last season, and its control algorithm starts this season for use next season. The supercapacitor board is to move to a bidirectional DC-DC design that recovers braking energy.
- Training: embedded control recruits get a 12-week path from C to 8051 to STM32, CAN and FreeRTOS, then write power rune control code over winter break. Vision recruits go from C++ to cameras, OpenCV and neural networks by week 13.

## Where to look

| Pages | Topic |
|---|---|
| 5-6, 12 | Team goals and 2023 rule reading |
| 13-17 | Infantry design, risks and schedule |
| 17-20 | Sentry design and schedule |
| 21-22 | Hero plan |
| 23-26 | Engineer: staged ore exchange mechanism |
| 26-29 | Dart and dart launcher |
| 29-30 | Radar station |
| 30-32 | Drone and operator interface |
| 33-34 | Existing technology, supercapacitor and balancing infantry plans |
| 35-39 | Team structure and recruiting |
| 39-41 | Training schedules by group |
| 42-43 | Workshop resources and parts inventory |
| 44-48 | Collaboration tools (GitHub, CAD sharing, NAS, Feishu) and reference links |
| 49-50 | Funding and cost control |
| 51-56 | Publicity and sponsorship |
| 57-66 | Design reviews, meetings, attendance, purchasing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
