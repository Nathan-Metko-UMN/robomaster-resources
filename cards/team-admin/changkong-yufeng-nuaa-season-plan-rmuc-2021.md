# Changkong Yufeng (NUAA) season plan, RMUC 2021

<!-- source: https://bbs.robomaster.com/article/7686 -->
<!-- section: team-admin/season-plans -->
<!-- about: NUAA's 2021 season plan with per-robot design goals and schedules, a 147,200 yuan budget, spending rules and a first-year training path. -->

50-page season plan by the Changkong Yufeng team of NUAA, dated November 2020, for the 2021 University Championship. It covers goals and schedules per robot, budget, spending control, training and publicity. It is a plan, not a results report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/26/114436em5b656mmrd5b93u.attach/%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/7686) · 50 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2021

## Key points

- Budget: about 147,200 yuan planned against roughly 100,000 yuan expected from the university. Student innovation project funds and other competitions are named as the backup if cash runs short late in the season.
- Robot budgets in yuan: infantry 20,000 for three, drone 17,000, hero 10,000, sentry 7,000, automatic infantry 6,000, darts 2,200. The engineer's stages add up to 30,000 but its total cell prints 3,000. Even with 30,000, all rows sum to 142,200, not the printed 147,200, so check the table before reusing it.
- Spending control: purchases above 1,000 yuan, or by a project already over its stage limit, need approval from both the project lead and finance. Budgets are released by stage because members who do not yet know the robot well tend to buy on impulse early on.
- Infantry: adaptive suspension for the new bumpy road, a slip ring for spinning, and a crossed roller bearing so the yaw motor no longer carries the gimbal directly. Pitch moves to a GM6020 motor with a linkage. The team chose not to build a balancing infantry.
- Hero: ammo feed moves below the gimbal to lower the center of gravity and lighten the gimbal. A separate camera measures distance for lob shots. The mid-term goal was over 80% hits at 20 m, plus a 15 degree slope climb.
- Engineer: full redesign because ore now pays for the whole team's ammo. Plans include a two-axis gripper for the resource island, ground ore pickup, automatic ore rotation by reading its code, and a touch-triggered rescue claw. A robot arm was ruled out because of technical difficulty and rule limits.
- Dart: targets are under 5 degrees of flight wobble and 18 m/s launch speed. Ideas include spinning the propeller before launch, an OpenMV-based guidance board, and pulleys or stiffer elastic bands to shorten the launcher.
- Drone: switches from a three-axis to a four-axis frame to fix unstable flight and weak power. Flight control is tested on a small quadcopter first, then moved to the large one.
- Radar and automatic infantry share work: robot heading comes from comparing robot motion with UWB position, with LiDAR scan matching for when the robot stands still. The automatic infantry plans a reinforcement learning decision model tested in Gazebo.
- Design review: mechanical drawings are checked by mechanical members of other projects, and code by other control groups. No material is bought or machined until the project passes this review.
- Training: a first-year path runs from C and 8051 to C++, STM32, SolidWorks, OpenCV, FreeRTOS and board design, mostly with a practical test such as a line-following car. Reserve members can replace full members who slack off.

## Where to look

| Pages | Topic |
|---|---|
| 6 | Rule changes: economy and bumpy road |
| 6-8 | Infantry plan and schedule |
| 9-10 | Automatic infantry plan |
| 10-12 | Sentry plan |
| 12-14 | Engineer plan |
| 14-18 | Hero plan and mid-term targets |
| 18-20 | Drone plan |
| 20-23 | Dart and dart launcher plan |
| 23-24 | Radar station plan |
| 25-27 | Team roles and expected skills |
| 28-29 | Funding sources, workshop tools, parts stock |
| 29-34 | Collaboration tools and knowledge handover |
| 34-38 | Budget analysis and table |
| 38-40 | Purchase approval and spending control |
| 41-44 | Publicity training and posting rules |
| 45-49 | Design review, training syllabus, member selection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
