# GMaster (Xi'an Jiaotong-Liverpool University) RMUC 2022 Season Plan

<!-- source: https://bbs.robomaster.com/article/8685 -->
<!-- section: team-admin/season-plans -->
<!-- about: GMaster's RMUC 2022 season plan, with robot-by-robot goals, budgets and staffing, 10 to 11 week training plans, sponsorship timeline and team rules. -->

An 82-page season plan, dated December 2021, by team GMaster of Xi'an Jiaotong-Liverpool University for RMUC 2022. It covers rule analysis, plans and budgets for every robot, training, sponsorship and team rules. It relies on early 2022 rules, which later seasons changed. It holds plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/203337ada5ag5ldoogvv9x.attach/%E8%A5%BF%E4%BA%A4%E5%88%A9%E7%89%A9%E6%B5%A6%20GMaster%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8685) · 82 pages · GMaster, Xi'an Jiaotong-Liverpool University · 2022

## Key points

- Budget: about 115,000 RMB for the season. The listed sources add up to 122,700 RMB: 113,700 from the school, 8,000 in prizes and 1,000 in sponsorship. The long-term goal is for sponsors to supply over 40% of resources.
- Planned spend, summed from each robot's budget table (RMB): infantry 9,900, sentry 9,800, hero 12,500, engineer 15,000, drone 10,900, dart 3,000, radar station 4,000. Motors and referee parts are reused from last season, so a new team would pay more.
- Infantry: keep last season's chassis frame but add self-adapting suspension and damping for the wider bumpy road areas. The onboard computer moves from chassis to gimbal, and finite element analysis decides where fiberglass or 3D-printed parts can replace carbon fiber or CNC parts.
- Balancing infantry is seen as the season's key robot: with only front and rear large armor plates, its sides cannot be damaged. The new rules also count swerve steering motors in chassis power, which weakens the case for swerve infantry.
- Hero: the lob shot spot refunds 10 coins per 42 mm projectile. The team puts the net cost at 5 coins a shot, but its quoted price of 75 coins for ten does not fit that. It plans a new lower ammo feed and radar station feedback to correct aim, because the video link image is too poor for long shots.
- Sentry: quick-release gimbals and chassis, an internal brake for sudden stops, and irregular motion to defeat auto-aim prediction within 30 W and a 200 J buffer. Friction wheels use 3508 motors without gearboxes. Shooting down darts is an ambition only.
- Engineer: one-button ore grabbing with vision alignment, three ores per grab, and a mechanism to flip ore. The team warns that without accurate alignment, the one-button routine wastes more time than it saves. Its vision code starts from zero.
- Drone: judged poor value, since firing costs 300 coins for 30 seconds and uses up a 17 mm barrel slot that an infantry robot could have. The team suggests most teams use it as a flying camera. Dart: laser calibration at match start, hand-set yaw and pitch, and magazine or revolver loading.
- Vision runs two tracks: neural network detection as the main path and classical OpenCV as backup. Time estimates are 1 week for data, 3 for network choice and training, 3 for tuning and 1 for deployment. The team distrusts labels in public datasets and plans to recheck them.
- Training runs 10 to 11 weeks per group with a final task: embedded recruits write full infantry code, vision recruits detect armor on a spinning robot in video, and hardware recruits design an expansion board for the DJI C board with power, CAN and debug ports.
- Team rules worth borrowing: a design review before CAD and another before machining, a staged test list (functions, inspection, performance, vision, robustness, sparring), a shared fault log, and anonymous feedback forms sent weekly.
- Admitted weak points: the team had never hit the power rune, had little radar station experience, and had not tested its new supercapacitor design. Experienced hardware members were short of time because of coursework.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | 2022 rule changes and what they favor |
| 7-15 | Infantry and balancing infantry plan |
| 15-20 | Sentry plan |
| 21-27 | Hero plan and lob shot reasoning |
| 27-32 | Engineer plan |
| 32-37 | Drone plan |
| 37-40 | Dart and dart launcher plan |
| 40-43 | Radar station plan |
| 43-45 | Operator interface, existing technology and technical goals |
| 46-53 | Team structure and recruiting numbers |
| 54-57 | Week-by-week training for each group |
| 58-65 | People, parts inventory, tools, backups and finance |
| 66-68 | Publicity and sponsorship timeline |
| 69-71 | Communication, decision and penalty rules |
| 71-77 | Build reviews, test list, fault log and parts management |
| 77-81 | Lab, travel and meeting rules, operator selection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
