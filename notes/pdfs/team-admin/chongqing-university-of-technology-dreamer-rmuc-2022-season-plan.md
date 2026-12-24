# Chongqing University of Technology DREAMER: RMUC 2022 Season Plan

<!-- source: https://bbs.robomaster.com/article/8695 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from Chongqing University of Technology's DREAMER team, covering robot designs, a vision study path, staffing, funding and team rules. -->

Season plan by the DREAMER team of Chongqing University of Technology for RMUC 2022, dated December 2021. It covers robot plans, vision, staffing, budget, publicity and team rules. It is a plan, not a test report, and it relies on 2022 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/02/171704pehqenan1ahned1n.attach/%E9%87%8D%E5%BA%86%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20%E5%A3%AB%E7%BB%A7%20DREAMER%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8695) · 55 pages · DREAMER, Chongqing University of Technology · 2022

## Key points

- Useful as a picture of a mid-level team: 36 members (14 mechanical, 12 embedded control, 6 vision, 4 operations), fifth season, with a second prize in the southern regional and a third prize nationally in 2021.
- Scope was cut on purpose. The team skipped the balancing infantry because it is demanding and they had no prior experience, and postponed the radar station because industrial cameras cost too much and it lacked people and skills.
- Infantry: top ammo feed, new suspension for the larger bumpy road area, a lighter gimbal with a lower center of mass, and U-shaped bearings to locate the projectile. Control uses cascaded PID, with a Kalman filter for the gyro angle.
- Sentry: aluminum extrusion frame with latch-type quick release, two M3508 drive motors instead of one to even out the load, and polyurethane-coated wheels of 55 Shore hardness. It has a 500-round magazine and a slip ring for 360-degree rotation.
- Hero: smaller and lower than the previous version, with bottom ammo feed and the slip ring removed. Mecanum wheels sit between two fiberglass plates, and aluminum tubes take radial load off the gimbal joint. Target effective range is at least 6 m.
- Engineer: two air cylinders extend the ore gripper, two M3508 motors flip it and two more drive a chain lift. The lift should clear the large resource island by about 100 mm. Rescue uses a hook plus a cylinder-driven clamp.
- Dart launcher: 3 to 4 friction wheel stages with stepped speeds, chosen over springs and rubber bands because their force is uneven. It holds 4 darts, must stay under 18 m/s, and is aimed by hand using angle scales.
- Vision: Jetson Xavier NX, 720p 60 fps camera, and YOLOv5 or YOLOX for armor plates at 30 FPS within 7 m. A Kalman filter or neural network predicts about 200 ms ahead to cover computing and aiming delay. These are targets, not results.
- New vision members get about 2 months of basics at roughly 10 hours a week: Python, PyTorch, OpenCV, linear algebra, neural networks and Git. Hardware, detection, other modules and integration follow in two-week blocks to late January 2022.
- Funding is listed as 82k (currency not stated), which adds up the top of each range: 30k from the school, 20k-30k from advisors, 7k-10k from selling report booklets, 5k-7k from a research grant and 3k-5k from club dues. The sponsorship goal was 30,000 RMB.
- Admitted weaknesses: few members stayed from the previous season, strict rules were lacking, code storage was messy, and no company had shown interest in sponsoring. The previous season's drone never competed because it was too large to transport.
- Freshmen live on a distant campus, so they train remotely, then attend a one-month summer camp and an interview before joining. Work communication moved to DingTalk, ONES stayed in use for progress tracking, and a fingerprint clock records attendance.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Team history, goals and existing skills |
| 9 | 2022 rule changes as the team read them |
| 9-12 | Infantry plan |
| 12-15 | Sentry plan |
| 15-17 | Hero plan |
| 17-19 | Engineer plan |
| 19-21 | Dart system plan |
| 21-23 | Drone plan and radar decision |
| 23-29 | Vision targets, hardware, study path and schedule |
| 30 | Existing skills and planned breakthroughs |
| 32-35 | Team structure, recruiting and training |
| 36-38 | Funding, space, parts stock and machines |
| 39-43 | Software tools, purchasing and finance rules |
| 44-48 | Publicity and sponsorship plans |
| 49-52 | Team rules and design review stages |
| 53-54 | Project check and test process headings (little or no extractable text) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
