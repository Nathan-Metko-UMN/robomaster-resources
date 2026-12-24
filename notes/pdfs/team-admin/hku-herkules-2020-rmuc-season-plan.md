# HKU HerKules 2020 RMUC Season Plan

<!-- source: https://bbs.robomaster.com/article/6823 -->
<!-- section: team-admin/season-plans -->
<!-- about: HerKules (University of Hong Kong) 2020 season plan with measurable targets, schedules and budgets for each robot, plus training, Git workflow and funding rules. -->

A 69-page season plan by HerKules (University of Hong Kong) for RMUC 2020, dated December 2019. It covers robot requirements, budgets, staffing, training, reviews and purchasing. These are plans, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201912/20/162915n02wp66qjs2otsse.attach/%E9%A6%99%E6%B8%AF%E5%A4%A7%E5%AD%A6%20HerKules%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/6823) · 69 pages · HerKules, The University of Hong Kong · 2020

## Key points

- Every robot gets a requirements table with measurable targets. The infantry frame must survive repeated hits from a 30 kg robot at 4 m/s, weigh under 5 kg without referee parts, and pass repeated 0.2 m drops.
- Infantry targets at a 120 W limit: 4.5 m/s without the supercapacitor and 5 m/s with it. The feeder must run at 20 Hz with a jam rate of 0.01% or less. At a 30 m/s muzzle speed limit, at least 80% of shots must hit a static large armor plate from beyond 8 m.
- The team admits its previous infantry had weak suspension, too little pitch range and a gimbal so heavy that yaw and pitch responded slowly. The new one targets +35/-25 degrees of pitch and keeps only proven parts such as the feeder.
- Planned cost in RMB: infantry 10,150 each (three planned), hero 12,150, engineer 19,800, sentry 9,450, drone 24,299, four darts 16,000, dart launcher 8,200, radar station 8,000. Practice field props add about 5,300.
- The dart concept is a powered fixed-wing aircraft with a ducted fan, launched by strong springs at 17 m/s (+/-0.5). It flies on inertial navigation first, then homes with an infrared CMOS sensor that must detect a 940 nm target within 10 m.
- The engineer plan drops island climbing, grabs one ammo box at a time, and uses a plate-walled bin for about 100 large projectiles. A sieve floor lets 17 mm projectiles fall out and keeps the 42 mm ones.
- Firmware starts from one shared base repository, cloned per robot. Features go on branches and need a pull request and review by the robot lead; git rebase pushes protocol changes to all robots. Unstable software the year before prompted this.
- Mechanical recruits get four weeks of evening and Saturday classes with five assignments, covering SolidWorks, 3D printing, assembly, pneumatics, mechanisms, structures and materials. They then join a robot group.
- At weekly robot group meetings, progress only counts if members show drawings, test footage or similar evidence. After acceptance, 2-3 people per robot run a checklist weekly and before every match.
- University funding is capped at HKD 270,000 and paid only as reimbursement. Members therefore pool cash in HKD 100 shares, at least ten each, and are repaid after the season from what remains in the pool.

## Where to look

| Pages | Topic |
|---|---|
| 7-8 | Reading of the 2020 rule changes and resulting strategy |
| 8-12 | Infantry requirements, schedule and budget |
| 12-16 | Hero requirements, schedule and budget |
| 16-21 | Engineer requirements, schedule and budget |
| 21-24 | Sentry requirements, schedule and budget |
| 24-27 | Drone requirements, schedule and budget |
| 27-30 | Dart and dart launcher requirements and budget |
| 30-31 | Radar station plan and practice field prop costs |
| 32-37 | Team structure, job duties and headcount per robot |
| 37-39 | Team events and knowledge handover |
| 40-47 | File structure, Git workflow and Slack setup |
| 47-53 | Training syllabus for mechanical, test and flight control members |
| 54-58 | Development process, progress reviews, acceptance tests and maintenance |
| 59-65 | Purchasing, tools, workspaces, the member cash pool and member time planning |
| 66-69 | Publicity and sponsorship plan, including sponsor benefits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
