# RMUL 2027 Rules Manual V1.0.0 (University League)

<!-- source: https://bbs.robomaster.com/wiki/20204847/1969150 -->
<!-- section: rules/rmul -->
<!-- about: Official 2027 University League rules: new heavy robot with a modular 42 mm shooter, 3V3 control zones, infantry 1V1, penalties and appeals. -->

The official RoboMaster Organizing Committee (DJI) rules manual for the 2027 University League, first release V1.0.0 dated 2026-10-15. It covers the 3V3 and infantry 1V1 events: robots, field, mechanics, match flow, penalties and appeals. Check for later versions and official Q&A.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7d9d3af15fb94e9a9b29589a40dba80c1792049408959/RoboMaster%202027%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E8%81%94%E7%9B%9F%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8C%20V1.0.0%EF%BC%8820261015%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/1969150) · 68 pages · RoboMaster Organizing Committee (DJI) · 2027

## Key points

- Main changes from 2026: a new heavy robot (number 1) replaces the hero, the engineer challenge is dropped, a tunnel and workbench join the 3V3 field, and the infantry 1V1 gains health recovery. Custom controller and custom client merge into one custom terminal.
- The heavy robot starts with 100 HP, 50 W chassis power and no shooter. It must fit a modular 42 mm shooter at the workbench and fire one detected shot to reach 450 HP, 16.5 m/s, 250 barrel heat and 66/s cooling. Chassis power stays 50 W. Until the shooter is fitted, it is invincible in its own supply zone.
- 3V3 infantry choose a chassis (300 HP and 90 W, or 350 HP and 75 W) and a shooter (heat cap 230 with 14/s cooling, or 88 with 24/s). Muzzle speed limit is 25 m/s. With no choice made, they get the high-HP and fast-cooling options.
- The sentry must run fully automatically: 400 HP, 100 W, heat cap 260 with 30/s cooling, and 750 rounds that cannot be topped up. Robot-to-robot communication is not allowed for it, and its remote may only be used for debugging before the match.
- 3V3 lasts 5 minutes on a 12 x 8 m field. Each side starts with 600 control points and loses 1 per second for each of the 3 zones the enemy holds, plus 10 per own robot destroyed. Reaching 0 loses at once; otherwise the higher score wins.
- Taking a zone needs 5 seconds of uncontested presence, after first draining any enemy progress. A team 200 or 400 points behind gets faster revives (33% or 50% shorter), faster healing (33% or 50% per second) and 200 coins at each mark.
- A 42 mm hit does 200 damage, a 17 mm hit 20 and a collision 2. Coins only buy ammo: 1 coin per 17 mm round, 10 per 42 mm round. Each side receives 1,200 coins over a match, plus up to 400 for trailing.
- Armor ignores 42 mm hits in several cases: the heavy robot has not fired for 4 seconds, was destroyed or went offline 3 seconds ago, fires with no ammo allowance, or its shooter module loses 5% or more of its packets to the main controller. A reliable module link matters.
- Overspeed shots lock the shooter for 15 s, 20 s or the rest of the round. Overheating locks it and cuts the video until heat is 0; passing the cap by over 100 (17 mm) or 200 (42 mm) locks it for the round. The chassis has a 60 J energy buffer; emptying it cuts chassis power for 5 s.
- Destroyed robots revive automatically after 5 s, with 5 s added each time, at 20% HP. They are invincible for up to 30 s but cannot shoot or take zones until they reach their own supply zone, which heals 25% of max HP per second.
- Infantry 1V1 is 2 minutes on a 5 x 5 m field: 200 HP, 120 W, heat cap 80 with 12/s cooling, and 200 rounds. Each hit on the enemy restores half the damage dealt. Both events use BO2 groups and BO3 knockouts.
- A 3V3 team registers up to 4 robots and must field at least 2 in the first round. Arrive for inspection 60 minutes early (40 for 1V1) and at the waiting area 10 minutes early. Setup is 3 minutes for 3V3 and 2 for 1V1.
- A yellow card costs the offender 15% of max HP (doubled if repeated within 30 s) and each living teammate 5%; three in one round become a red card. Ramming, getting physically hooked onto an enemy robot and staying over 3 s in the enemy supply zone are all penalized.
- Each team has one appeal per site and event, kept only if it succeeds. It must be raised within 5 minutes of the match ending and before the captain signs the result; the form is due within 10 minutes and evidence within 30.

## Where to look

| Pages | Topic |
|---|---|
| 11 | Changes from the 2026 season |
| 12 | Official Q&A process and response times |
| 13-16 | Definitions of key terms |
| 17-22 | 3V3 lineup and heavy, infantry and sentry stats; custom terminal |
| 22-29 | 3V3 field drawings, zones, tunnel, projectile specs |
| 30-35 | Damage, muzzle speed, heat, power and module-offline penalties, with flowcharts |
| 35-37 | Healing, revival, coins and ammo exchange |
| 37-39 | Control zones, buffs, heavy robot mechanics, win conditions |
| 40-45 | Infantry 1V1 robot stats, field and win conditions |
| 46-51 | Match flow, inspection, setup and technical timeouts |
| 52-54 | Penalty types and forfeits |
| 55-61 | Numbered rules R1-R47 and serious violations |
| 62 | Abnormal situations and replays |
| 63-65 | Appeals process |
| 66-67 | Pre-inspection and practice sessions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
