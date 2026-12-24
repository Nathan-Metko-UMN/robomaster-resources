# Xidian University IRobot: RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8692 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from Xidian University's IRobot team, with robot designs, schedules, parts prices, budget and team rules. -->

Full RMUC 2022 season plan by Xidian University's IRobot team, dated December 2021. It covers rule analysis, robot plans, parts lists (none for the radar station), team structure, budget control, publicity and bylaws. Rules have changed since 2022, and most designs here are plans, not tested results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/225311qgkkq9rqn93r3g7x.attach/%E8%A5%BF%E5%AE%89%E7%94%B5%E5%AD%90%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%20IRobot%E6%88%98%E9%98%9F%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8692) · 88 pages · IRobot, Xidian University · 2022

## Key points

- Infantry: last season's mecanum wheels splayed outward, so the new chassis clamps each wheel from both sides with carbon fiber plate. The one-piece aluminum feeder wheel sometimes jammed and gives way to a stacked aluminum and carbon design. The magazine must hold 300 projectiles.
- Hero: lower ammo feed through a 44 mm path for 42 mm projectiles, a six-claw feeder wheel, and bearings in the bends instead of resin-printed elbows. Spread was about one small armor plate at 5 m; the goal was the same spread at 10 m before the regional.
- Hero wheels stay fixed on one side because double-sided mounting conflicts with a narrower track. The team instead runs the wheel shaft into the chassis tubes and fills those tubes with aluminum inserts for strength.
- Sentry: upper and lower gimbals, with the lower one turning 360 degrees. The octagonal magazine turns with yaw, so ammo skips the yaw motor and a smaller slip ring works. A motor-driven brake and a 4 m laser rangefinder support irregular motion; optical and contact switches back each other up at the rail ends.
- Engineer: 16 mm bore air cylinders clamp the ore, two 3508 motors flip the claw, and a two-stage lift reaches both ground and falling ore. It should store at least two extra ore blocks and find the barcode face by comparing horizontal and vertical image gradients.
- Drone: six-axis E2000 frame with four TP48 batteries and a central magazine, so the center of mass stays put as ammo runs out. Target priority is robots on the R4 high ground, then the engineer, other ground robots, outpost, base and sentry.
- Dart: the team admits its dart work had stalled. Elastic and spring launchers and powered darts did poorly in 2021, so it moves to a friction wheel launcher and puts unpowered darts first, with powered guided darts in parallel. Target: 50% hits on the outpost.
- Radar station: 2021 used YOLOv4 for whole robots plus a second network for armor numbers, but distant robots were too low-resolution to classify. The 2022 plan tests newer detectors, cameras with different focal lengths, and LiDAR fused with a single camera.
- Supercapacitor: the third-version module measures 130 x 80 x 40 mm, handles 30 A in and out, and uses an STM32F334. Its known limit is that battery and capacitor cannot feed the chassis together. A PC program tunes and calibrates it over USB serial.
- Resources: about 200,000 yuan from the school plus 100,000 yuan listed as carried over, around 40 members, three rooms, and a sponsorship goal of at least 50,000 yuan from two or more companies.
- Cost control: fiberglass plate where strength is not critical, shared connector parts, one combined order for standard parts, an old-parts stock for testing, and machining shops that accept payment after the season so members do not pay up front.
- Management: requirements go through a pool, review and scheduling in Tapd, and need more than half the votes in the meeting. Members set their own hours; only those behind at the weekly check have their hours enforced the next week.

## Where to look

| Pages | Topic |
|---|---|
| 6 | Season goals |
| 7-8 | 2022 rule changes and their effects |
| 9-13 | Infantry plan, schedule, parts prices |
| 14-18 | Sentry |
| 19-23 | Hero |
| 24-28 | Engineer |
| 29-34 | Drone |
| 35-39 | Dart and dart launcher |
| 40-42 | Radar station |
| 43-45 | Supercapacitor tuning software |
| 45-54 | Existing skills and new technical targets |
| 55-60 | Team roles, recruiting, training |
| 61-66 | Resources, collaboration tools, file links |
| 67-69 | Budget and cost control |
| 70-75 | Publicity and sponsorship |
| 76-87 | Bylaws, reviews, meetings, purchasing, attendance |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
