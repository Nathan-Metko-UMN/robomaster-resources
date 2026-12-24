# University of South China MA Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9566 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from a low-budget Chinese team, with robot targets, a budget by robot, training schedules and an honest review of 2023 failures. -->

Season plan by Team MA of the University of South China (Nanhua University, Hengyang) for RMUC 2024, dated December 2023. Covers goals, all robots, staffing, training, budget and sponsorship for a low-budget team. It is a plan, not results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/234455k7x5htku5k47oxcb.attach/%E5%8D%97%E5%8D%8E%E5%A4%A7%E5%AD%A6-MA%E6%88%98%E9%98%9F-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9566) · 89 pages · MA, University of South China · 2024

## Key points

- Starting point: the team won no points at its 2023 regional. It blames campus closures, late robots, overweight and unreliable machines, and poor sentry planning. The 2024 target is top eight at the regional, with a national third prize as the minimum.
- Budget is 98,979 yuan: infantry 20,270, hero 14,873, sentry 11,310, radar 3,000, drone 1,900, dart 1,783, engineer 85, travel 33,500. Known cash is about 90,000 from the school and 10,000 from sponsors, against a sponsorship goal of at least 50,000. Sponsor tiers: 50,000, 80,000 and 100,000.
- 2023 mistakes admitted: three unusable sentry versions in a row, then a copied mecanum robot sent as the sentry; an armor module fell off the swerve infantry in the last match; fiberglass plate, filament, wire and spare boards were bought twice.
- Swerve infantry targets 17 kg or less, using 3D-printed hubs with rubber tread, vertical slide-rail suspension and cut-out 3-4 mm fiberglass plate. The new version ran 4 hours on a grass field with only loose screws.
- Mecanum infantry targets: under 18 kg, 400+ projectiles, over 20 Hz fire rate, and spread within one small armor plate (the text gives both 5 m and 7 m as the distance). The plan is a half-bottom-fed gimbal, U-groove bearings to center the projectile, and a reshaped feeder outlet.
- The new hero moves from two friction wheels to three because the 2023 spread was too wide for auto-aim. It adds center ammo feed, a feed chain about 44 mm wide for 42 mm projectiles, and firing timed by the onboard computer.
- Balancing infantry is sized for the 500 mm wide, 450 mm high tunnel. LQR handles balance and motion; PID with variable P and D and no I term covers slipping, slopes and hard braking. A wheel-legged version is the next step.
- The engineer's custom controller uses three IMUs to track the operator's fingers relative to the shoulder, then inverse kinematics drives the arm. The math was checked only in MATLAB; communication and IMU drift were still open.
- Sentry plan: omni wheels at 45 degrees, 750-projectile magazine, double barrel with bottom feed, 3D plus 2D LiDAR and an 11th-gen NUC. Only 2D SLAM navigation worked at the time of writing; 3D SLAM with slopes was a goal.
- Electronics move from the DJI A board to a self-made STM32H723 board, plus own power control, supercapacitor and 24-to-19 V boards. Only five H7 boards existed, so STM32F4 boards are kept as match spares.

## Where to look

| Pages | Topic |
|---|---|
| 5-11 | Resources, goals and management rules |
| 12-15 | 2023 review by robot and 2024 rule analysis |
| 16-22 | Infantry: mecanum, swerve and balancing |
| 22-28 | Hero |
| 28-31 | Engineer |
| 31-34 | Sentry |
| 34-37 | Drone |
| 37-39 | Dart and dart launcher |
| 39-41 | Radar station |
| 41-42 | Custom controller method |
| 42-47 | Existing and planned technical skills |
| 48-65 | Team structure, roles and headcount |
| 65-71 | Recruiting and training schedules by group |
| 72-76 | Past waste, inventory and budget table |
| 76-81 | Risks, fixes and purchasing rules |
| 82-88 | Publicity and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
