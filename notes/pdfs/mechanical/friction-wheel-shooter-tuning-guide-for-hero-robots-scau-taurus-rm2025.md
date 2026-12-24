# Friction Wheel Shooter Tuning Guide for Hero Robots, SCAU Taurus, RM2025

<!-- source: https://bbs.robomaster.com/article/813002 -->
<!-- section: mechanical/shooter -->
<!-- about: Taurus (SCAU) explains how it designed, tested and tuned a five-wheel 42 mm hero shooter, with compression values, variance targets and failures. -->

Design and tuning guide for a two-stage, five-wheel (2+3) 42 mm hero shooter, written in August 2025 by the hero group of Taurus, South China Agricultural University. It compares the regional and national finals versions. The team has no six-wheel tuning experience.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bf0641636acd4e31893668fc91b45c171759835342437/%E5%8D%8E%E5%86%9C%E6%91%A9%E6%93%A6%E8%BD%AE%E8%B0%83%E8%AF%95%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/813002) · 16 pages · Taurus, South China Agricultural University · 2025

## Key points

- Stage split: the first stage (2 wheels) does about 90% of the acceleration, to 15.5 m/s. The second (3 wheels) adds only 0.2-0.4 m/s to reach 15.8 m/s and must never slow the projectile, so avoid retuning first-stage speed often. Each compression has its own best wheel speed, lower as compression rises.
- Bigger wheels fixed the speed versus accuracy conflict. The 70/65 mm (outer/middle diameter) wheels slipped at low compression and scattered at high compression, blamed on thin rubber bottoming out on the metal hub. The 80/75 mm thick-rubber wheels hit small armor at 11 m at 15.5 m/s, variance 0.0006 over 80 shots.
- Silicone damping studs (3 per motor) stopped vibration on wheels supported at both ends, but let the wheels shift under load and hurt accuracy. The team then hand-picked old 3508 motors with low runout (about 0.005-0.02 mm), which ran acceptably with no damping.
- A rigid first stage clearly beat a soft one, by roughly 1 m of accuracy in their test. A rigid first stage with a soft second stage was slightly better than rigid on both. With 50A wheels, second-stage compression around 37.25-37 mm began to cause left-right spread.
- Concave wheels in the three-wheel stage performed poorly, because the wheel shape and the three-wheel layout each try to center the projectile and assembly error makes them disagree. They moved to flat wheels, but say concave can win if alignment is very good.
- The single-shot stop uses three rubber-coated bearings, one above and two below. Tighter compression centers better until feeding jams: 40.3 mm gave uneven firing delay, so they ran 40.5 mm. A 2 mm gap between leaving the stop and touching the wheels was best for both wheel sizes.
- Do not leave the projectile pressed against the stop. Backing off to give about 2 mm of free play in the feed path nearly eliminated double shots and reduced delay variation. Keep this preset identical between vision tuning and matches.
- Test order: first stage alone with hand-pushed projectiles, then with the feeder wheel, then both stages, then the full robot. Change one variable at a time, fire 80 projectiles per group with at least two groups per setting, and preheat the wheels, since hubs can warm by over 10 C.
- They log muzzle speed, range, variance, wheel speeds and feeder wheel position on a PC. Variance targets: at most 0.003 for the first stage alone and 0.001 with both stages; the final shooter reached 0.0003-0.0005 on the test stand. Uneven wheel speed dips point to centering, assembly or wear faults.
- Admitted failures: brittle resin-printed barrels cracked, so they moved to sintered nylon and tied the two wheel plates together with long aluminum standoffs. Changing from an 18-wire to a 12-wire slip ring altered the feed path length and caused jams throughout the national finals.
- On the full robot, check pitch stiffness, suspension and gimbal play if accuracy drops from the test stand. Play in the pitch linkage hurt the regional robot, so use shoulder screws there. 4340P pitch motors develop output shaft play under sustained high torque, so carry spares.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Feeder wheel, gooseneck ammo feed, slip ring jam problem |
| 4-5 | Three-bearing single-shot stop, one-hole one-slot pin location |
| 6-7 | Friction wheel supports, damping studs, motor runout checks |
| 7-9 | Rigid versus soft mounting, wheel size, shape and suppliers |
| 9-10 | Barrel cracks, materials and plate reinforcement |
| 10-12 | Test method, data logging, variance targets, speed dip curves |
| 12-13 | Hand-push tests and first-stage testing |
| 13-14 | Double-step feeding, compression, best speed, projectile preset |
| 14 | Second-stage tuning |
| 14-15 | Full robot tests, pitch and suspension checks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
