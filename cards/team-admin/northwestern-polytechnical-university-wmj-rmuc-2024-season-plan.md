# Northwestern Polytechnical University WMJ: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9572 -->
<!-- section: team-admin/season-plans -->
<!-- about: WMJ's full RMUC 2024 season plan with targets, motor choices, costs and staffing for every robot, plus lessons from 2023. -->

81-page season plan by team WMJ of Northwestern Polytechnical University (Xi'an), dated December 2023, for RMUC 2024. It covers goals, a plan for every robot, team structure, budget and publicity. These are plans, not test results, and the rule analysis applies to 2024 only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/161937l403kkgje9kg9xe4.attach/西北工业大学%2BWMJ战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9572) · 81 pages · WMJ, Northwestern Polytechnical University · 2024

## Key points

- Goals: regional top 4, or at least qualifying for the national finals, after a regional top-32 exit in 2023. The team says loose schedule control cut into testing and training time that season. Fixes are weekly all-hands meetings, a public progress board and moving management from QQ to Feishu.
- Internal mid-term review before winter break: a robot group that misses its targets loses half of its official member slots and must rethink its design and schedule. Members can earn a slot back through extra tasks or spring work.
- The 2023 wheel-legged infantry slipped because its embedded developer, a senior, got busy graduating and no one experienced could take over. For 2024 the plan moves from a serial leg to a parallel leg, with LQR and VMC control and a chassis under 14 kg. One table on page 29 still says serial.
- Hero targets: under 25 kg, 42 mm spread within a 20 cm circle at 10, 20 and 25 m, muzzle speed variation of at most 0.2 m/s at 16 m/s, and destroying the outpost in the first 30 s with 8 shots. The plan uses three friction wheels and a zoom scope on the video link for lob shots.
- The 2023 hero jams were solved by reshaping the feed tube curve to cut drag, changing the roughness of surfaces the projectile rubs on, and improving the feeder, after comparing with open-source designs from other teams.
- Engineer: a six-axis arm (yaw-pitch-pitch-roll-pitch-roll) with three DM8009 and three DM4310 motors, budgeted at 17,000 RMB and 8 weeks. A separate 2-axis mechanism takes gold ore from the narrow island slots, and suction cups store three ores.
- Infantry: two chassis options, two swerve plus two omni wheels (saves two steering motors over full swerve) or adaptive omni wheels. Targets are a chassis under 14 kg, 22 Hz fire rate and 7 m spread within a small armor plate. Friction wheel speed is corrected by motor temperature.
- Sentry: omni chassis, with a slow large yaw platform carrying the magazine and PC, and two independent gimbals on top for fast aiming. 3D LiDAR handles localization. Radar station: two-stage detection (robot, then armor plate) plus a Livox Mid-70 LiDAR to place robots on the map.
- Drone: returns to 3508 friction wheel motors, because the T-Motor ones could not adjust speed for temperature and the operator had to correct muzzle speed by hand in matches. Goals are 1,000 rounds, about 20 Hz and a gooseneck feed.
- Dart: switches from friction wheels to a spring launcher for smoother acceleration and less disturbance to attitude sensing. The guided dart uses a small Linux board with a CSI camera above a custom board with IMU, magnetometer and servo control.
- Custom controller: one version is a Delta-style linkage with three motors for position plus an IMU in the handle for angle. The other uses a RealSense D435i with VINS-Fusion, which drifted when facing blank walls, so they may bring a calibration board.
- Budget is 334,000 RMB: 150,000 travel, 40,000 for two balancing infantry, 30,000 for two infantry, 20,000 each for hero, engineer and sentry, 18,000 drone, 8,000 each for dart and radar, and 20,000 for operations and tools.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Team status, goals and progress tracking |
| 8-10 | Lessons from the 2023 season |
| 10-11 | 2024 rule changes overview |
| 11-16 | Hero robot plan |
| 16-21 | Engineer robot plan |
| 21-26 | Infantry robot plan |
| 26-32 | Balancing infantry: type comparison and plan |
| 32-37 | Sentry plan |
| 37-43 | Drone plan |
| 44-48 | Dart and dart launcher plan |
| 48-51 | Radar station plan |
| 51-52 | Robot communication and custom controllers |
| 52-55 | Longer-term technical projects |
| 56-62 | Team structure and role descriptions |
| 63-71 | Past spending, inventory, suppliers and budget |
| 72-80 | Publicity calendar and sponsorship packages |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
