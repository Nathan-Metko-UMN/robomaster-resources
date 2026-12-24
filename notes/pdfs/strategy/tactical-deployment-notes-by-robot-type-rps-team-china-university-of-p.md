# Tactical deployment notes by robot type, RPS team, China University of Petroleum (RMUC 2026)

<!-- source: https://bbs.robomaster.com/article/1970691 -->
<!-- section: strategy/gameplay -->
<!-- about: RPS team's 2026 tactics by robot type, with sentry decision rules, dart timing, drone tasks and operator UI ideas. -->

A short tactics summary by the RPS (RoboPioneers) team of China University of Petroleum (East China), released with its 2026 best tactics award open-source package. It covers hero, drone, infantry, engineer, dart and sentry, plus the custom operator UI and radar station links.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/72b1b0408d5d4e468095e829889be93a1791446317824/%E6%88%98%E6%9C%AF%E9%83%A8%E7%BD%B2%E8%AF%B4%E6%98%8E.docx) · [Forum post](https://bbs.robomaster.com/article/1970691) · RPS (RoboPioneers), China University of Petroleum (East China) · 2026

## Key points

- Hero: a melee hero pushes with the infantry like a heavier infantry robot, using ramp jumps, steps and the central highland. A ranged hero only takes lob shots, to gain a base health lead when the infantry are even or in a team fight. The radar station warns it of enemies coming by ramp jump or step.
- Sentry, defense: with an enemy vehicle in its own half and health under 150, it switches to a super defense stance. If its own fortress is occupied, it switches to super attack. Enemies within 5 m also trigger the attack stance.
- Sentry, supply: it goes home to heal below 100 health and to reload when empty. If it leaves with under 80 projectiles, it holds the fortress when the next whole minute is under 20 s away, otherwise it goes to a random defense point.
- Sentry, attack: it patrols after the outpost falls, returns home at 6:05 for the 6:00 projectile supply, then goes up the island. At 4:00 it returns to defend. Target order is engineer, infantry, hero, but engineers in the ore exchange zone are ignored.
- Sentry, override: a point marked by the operator beats all automatic decisions until the sentry dies and revives. Once the enemy base opens, it moves to a marked point and attacks in super defense stance, then super attack.
- Darts: the team claims a nearly steady 2 hits out of 4 per match. It wants all 4 fired in quick succession to stack blinding time and damage.
- Dart damage timing: bring the enemy base to about 3000 health first, then use 2 darts to reach about 1500. The team says dart damage falls to 125 once the base is below 2000.
- Dart blinding timing: fire when the enemy engineer leaves or crosses terrain, when enemies are about to revive, when they push into your half, or during your base rush and again before they buy revives. If hit by enemy darts, open your own gate and answer at once.
- Drone: destroy the outpost quickly, hit the enemy hero while friendly infantry resupply, and shoot the power rune while infantry hold the ground. It can finish a base below 1000 health, and serves as a spotting camera once out of projectiles.
- Drone UI, fed by the radar station: warnings for power runes, enemy dart gate opening, hero rushes and intruders, plus the enemy drone position. An arrow marks the friendly drone, and timers show remaining call time and cooldown.
- Infantry: radar shows where an enemy hero is lobbing, so a serial-leg infantry can ramp jump or take the tunnel to disrupt it. Its UI shows supercapacitor charge, an auto-aim box that turns yellow on a target, and real projectiles left (about 800 loaded minus shots fired), so operators do not overbuy.
- Engineer: a light structure that fits through the tunnel shortens the time to the first ore exchange, so early income arrives sooner. A custom controller is used for exchange speed, accuracy and stability.

*Short notes in our own words, written and checked by AI. The original is under CC BY-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
