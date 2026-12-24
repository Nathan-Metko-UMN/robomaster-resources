# Sichuan University Hot Pot Team: Bow-Limb Dart System Mechanical Report (RM2025)

<!-- source: https://bbs.robomaster.com/article/803747 -->
<!-- section: mechanical/dart -->
<!-- about: Sichuan University's 2025 bow-limb dart launcher: yaw base, release, feed, self-braking string, force loop, causes of spread and lessons learned. -->

Open-source mechanical report on the 2025 dart launcher of Sichuan University's Hot Pot team (SCURM), which stores energy in bow limbs instead of springs or rubber bands. Target rules and damage values are those of the 2025 season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7c4c3f18cbf14e89a5fb9dfc7194a9401756114556011/RM2025-%E5%9B%9B%E5%B7%9D%E5%A4%A7%E5%AD%A6-%E7%81%AB%E9%94%85%E6%88%98%E9%98%9F-%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/803747) · 31 pages · Hot Pot (SCURM), Sichuan University · 2025

## Key points

- Energy storage: 90 lb bow limbs in a reversed-bow layout with 2.5 mm D-loop cord as the string. The team chose limbs for easy braking, shot consistency and long life; the costs are weight and the need for a very strong frame.
- Force loop: a stepper motor with a 1:670 gearbox pulls secondary strings through a 100 kg HYLY-019 load cell to set limb preload, which sets the range. Launcher pitch is fixed to save weight, so it cannot be used to correct range.
- Yaw base: the regional launcher had a tilted yaw plane, so each yaw correction also moved pitch and roll and made the impact point hard to adjust at 25 m. They rebuilt it with a level yaw plane, turning about the front axis, before the repechage.
- Braking: rubber bands wore out and extension springs stretched permanently, so the bowstring itself now stops the slide. This is gentle and durable but uses up a lot of launch stroke.
- The string-pulling plate must return to the same spot every shot (Hall sensor plus hard stop). The string hits its bearings late in braking, and uneven contact shakes the slide and widens the spread.
- Rails: MGN rails twisted along with the aluminum tube beneath them and made darts roll in flight. Dual-shaft SGR8 rails are stiffer and last longer, but they are heavier and their eccentric wheels loosen, so check them regularly.
- Release: a self-made 6061 aluminum trigger modeled on compound-bow releases, driven by a servo and re-latched when the slide blocks a photoelectric switch. Suggested changes: extension springs inside, a clear cover and a reshaped hook.
- Cams: string can wind unevenly, and the two cams drift about half a turn apart after one or two shots; the fix is clamping the string at the slide. A 3D-printed cam broke in testing, and a metal-printed pair cost 540 yuan.
- Darts: four 64D darts matched to within 0.05 g still flew differently because their centers of mass differed, so each gets its own yaw and force settings. Aluminum hooks bent, so POM is planned. The ammo feed cannot hold large-finned darts.
- Results: the best practice run was 20 straight hits on the base target with one dart. Only two darts hit at the regional. At the repechage they scored 6 fixed-target hits and 1 random-fixed hit, but nearly a third of the darts never launched.
- Admitted mistakes: about three months lost to missing staff and a dropped guided-dart project, damaged inherited drawings, and under 20 days of vision work before the regional. Loose serial cables, unflashed code and bugs kept the darts from firing in almost half of the regional matches.
- Safety: nobody may stand near the limbs during tests. Release the preload before unstringing, and brace the limb while disconnecting the secondary strings; stringing usually takes two or more people.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | 2025 targets and launcher types compared |
| 7-10 | Yaw base designs and fixed pitch |
| 10-13 | Release mechanism: operation, upkeep, improvements |
| 13-15 | Dart feed gantry, gripper and angle rules |
| 15-16 | Slide and rail design, MGN vs SGR8 |
| 16-17 | Braking options and self-braking bowstring |
| 18-19 | String-pulling system and cautions |
| 19-21 | Bow limb mounting, force-loop motor, load cell |
| 21-23 | Cams, string routing, stringing and unstringing steps |
| 24 | Dart body structure and weight matching |
| 25-27 | Causes of spread, part by part |
| 28-29 | Season timeline, test results, mistakes |
| 31 | References to other teams' dart releases |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
