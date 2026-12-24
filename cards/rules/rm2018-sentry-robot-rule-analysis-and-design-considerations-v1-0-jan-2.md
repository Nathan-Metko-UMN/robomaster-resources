# RM2018 sentry robot: rule analysis and design considerations (v1.0, Jan 2018)

<!-- source: https://bbs.robomaster.com/article/3957 -->
<!-- section: rules/rule-analysis -->
<!-- about: Explains the RM2018 rules for the rail-mounted automatic sentry and the design choices they raise for drive, shooter, vision and patrol strategy. -->

A 12-page article from January 2018, written with input from the RM2018 rules group, explaining the new rail-mounted sentry and what to think about when designing one. It is old: later seasons changed the sentry and its limits, so use it for history and design reasoning, not as current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201801/10/172443ed9bnbbwxx8dswpb.attach/RoboMaster2018%E5%93%A8%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%A7%84%E5%88%99%E8%A7%A3%E8%AF%BBv1.0%EF%BC%881%E6%9C%8810%E6%97%A5%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/3957) · 12 pages · 2018

## Key points

- The RM2018 sentry hangs on a rail outside the starting zone and must run fully automatically. Direct remote control is banned, but Wi-Fi is not, so another robot may send it commands. Team-built wireless links may carry data but not camera images, so the sentry cannot give operators extra video.
- It may move during the 3-minute setup but may not fire until the match starts. Leaving the rail is a level-3 warning, which the author reads as ejection.
- Limits in 2018: 500 preloaded 17 mm projectiles, 30 m/s muzzle speed, barrel heat cap 4500, cooling 1500 per second. It can receive projectiles but not hand them to other robots.
- For comparison, a level-2 infantry had a 3000 heat cap and 1000/s cooling, and level 3 had 6000 and 1500/s. The author concludes that infantry cannot match the sentry early in a match.
- The base has a 50% defense buff only while the sentry is alive, so dodging matters as well as firing back.
- Rail drive: the rail is metal with a matte baked-paint finish, so the author suggests bearings or wheels to cut friction, plus a spring clamp to hold the robot on. Drive wheels and clamps should pivot for bends, and two-sided drive needs a speed difference between wheels.
- Range is the main shooter problem: mid-rail to the bridge end is a little over 5 m and to targets on the resource island over 6 m, while infantry usually fought within 3 m. Trajectory errors hidden at short range become serious.
- Carrying 500 projectiles on the gimbal may overload it, so a separate or multi-stage magazine is suggested. Covering both sides of the rail needs a gimbal with 360-degree yaw, and pitch range should come from a study of target heights.
- Vision trade-offs: a long lens sees far targets but narrows the view, while several cameras cost computing power and need switching tests. Enemies directly below the sentry are a blind spot, and long shots need dynamic drop compensation.
- Simplest behavior: patrol back and forth, move randomly when hit, and sweep the gimbal. A better version gives more scan time to key spots, using rail position from an encoder or photoelectric sensor, with referee system UWB as a reference.

## Where to look

| Pages | Topic |
|---|---|
| 1-4 | Background and how the sentry and base robot changed from 2015 to 2018 |
| 4 | Movement rules and penalties |
| 5-6 | Projectile, muzzle speed and barrel heat limits compared with infantry |
| 6 | Armor plate and wireless limits |
| 6-7 | Fire coverage, self-defense and networking with other robots |
| 8-9 | Rail drive, clamping and bends |
| 9-10 | Shooter range, magazine layout and gimbal angles |
| 11 | Vision range, blind spots and trajectory compensation |
| 11-12 | Localization, patrol strategy and team communication |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
