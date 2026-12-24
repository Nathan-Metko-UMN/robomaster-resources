# Tongji University SuperPower: RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8708 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tongji SuperPower's RMUC 2022 season plan, with robot design targets, lessons from 2021, schedules, budget, recruiting and team rules. -->

The 112-page season plan of Tongji University's SuperPower team for RMUC 2022, dated December 2021. It covers rule analysis, plans for each robot, existing and planned technology, staffing, budget and team rules. Later seasons changed the rules it relies on, so check every rule number.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/04/193505cpw61sq7gz45wsqs.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6SuperPower%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8708) · 112 pages · SuperPower, Tongji University · 2022

## Key points

- Infantry: the team moves from bottom feed to a magazine on the yaw axis, because the long bottom-feed path still jammed. The feed path runs through a hollow pitch axis on 25x37x7 mm flanged bearings. Targets: under 20 kg (ideally 17 kg), under 5% light jams in 50+ round bursts, spread within one small armor plate at 5 m.
- Barrel connectors change from resin prints to turned and milled parts, since print tolerance and surface roughness hurt accuracy. Curved bearings replace micro switches as the projectile stop before the friction wheels.
- Balancing infantry: a wheel-legged design with four joint motors and five-bar legs. Targets are 18 kg, over 17 N·m per joint motor, 300 mm of leg travel, a 200 mm step jump, a 17° slope and surviving a 3 m/s hit from a 20 kg robot. One member holds nearly every task from October to January.
- Hero lob shots: the team plans for 15-16 m/s and calculates that speed error must stay within 0.1 m/s. Allowed angle error is 0.10-0.12 (no unit given). The goal is 80% of shots inside a circle 0.15 m across. A 3D-printed snake-joint feed tube keeps its length constant as pitch changes, to reduce jams and double shots.
- Sentry: the belt-driven chassis was heavy, hard to assemble and slipped in matches, so a side-drive chassis with directly driven polyurethane wheels and adjustable clamping replaces it. A spiral-spring energy recovery unit worked poorly: fishing line was too weak and steel cable too stiff.
- Engineer: the wheel axle assembly was 155 mm long. Putting the M3508 motor inside the mecanum wheel should cut it to about 100 mm and free 110 mm of chassis width. Tangled air, signal and power lines made repairs very hard last season, so wiring is redesigned and labeled.
- Dart: last season went through three concepts at a high trial-and-error cost, and the team keeps the unpowered missile shape. The new launcher uses three friction wheel stages, a servo linkage loader and motorized pitch and yaw. It must reach 25 m and reload within a 15 s gate opening.
- Embedded: code moves from a bare-metal loop to FreeRTOS. System identification and a MATLAB/Simulink tuning GUI are meant to replace PID tuning by feel. Chassis power control limits wheel speed increases according to the remaining buffer energy, so the buffer gets used without a penalty.
- Budget: base funding is about 150,000 yuan, up from 115,000. Planned lines include 61,460 for travel, 42,799 for equipment, 38,180 for materials and 14,180 for machining and services. Bulk buying saved about 4,000 yuan in 2021, and a project group more than 10% off budget gets a review.
- Recruiting: 97 people applied against a target of about 100. Three weeks of shared training and an internal contest cut about 40%, followed by up to five weeks of training in each technical group.
- Management lessons: flexible hours failed, so fixed shifts are required. Feishu rules made for companies did not fit a student team and were trimmed. Outsourced machining is named as the worst source of delay, with two weeks allowed for it. At times the embedded and vision groups were done but had no robot to test on.

## Where to look

| Pages | Topic |
|---|---|
| 9-11 | 2022 rule changes and what they mean for each robot |
| 12-16 | Infantry goals, changes and schedule |
| 16-18 | Balancing infantry requirements, schedule and hard problems |
| 18-23 | Automatic infantry: reinforcement learning roadmap |
| 24-27 | Sentry plan and schedule |
| 28-31 | Hero plan, costs and schedule |
| 32-35 | Engineer plan, costs and schedule |
| 36-39 | Dart and dart launcher |
| 39-43 | Radar station, one-key ore grab, operator UI |
| 43-55 | Mechanical designs: feed paths, feeder wheel code, sentry chassis |
| 56-64 | Embedded: power limit, jam clearing, system identification, practice power rune |
| 65-69 | Hardware and vision plans |
| 70-78 | Roles, recruiting and training |
| 79-91 | Equipment list, collaboration tools, scheduling and budget |
| 92-95 | Publicity and sponsorship offer |
| 96-111 | Team rules: reviews, testing, meetings, purchasing, lab safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
