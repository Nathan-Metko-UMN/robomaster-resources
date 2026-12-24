# RoboMaster 2027 University Series: Preview of Rule Changes

<!-- source: https://bbs.robomaster.com/wiki/20204847/1969149 -->
<!-- section: rules/rmuc -->
<!-- about: Official preview of the 2027 rule changes: merged heavy robot, modular 42 mm shooter, small automatic drones, custom terminal and tunnel. -->

Official 19-page preview by the RoboMaster Organizing Committee of the main 2027 rule changes against 2026, for RMUC with some RMUL notes. It covers only some key changes; several values are undecided, and the later formal rulebook overrides it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0b660624a64f49b78e8dbd2edb3093191788939340801/RoboMaster%202027%20%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E8%A7%84%E5%88%99%E5%8F%98%E6%9B%B4%E5%89%8D%E7%9E%BB%E6%89%8B%E5%86%8C%EF%BC%8820260909%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/1969149) · 19 pages · RoboMaster Organizing Committee (DJI) · 2027

## Key points

- Hero and engineer merge into one heavy robot. The full RMUC lineup is 1 heavy robot, 2 infantry, 1 sentry, 1 drone with hangar, 1 dart system and 1 radar station. The first round of a match needs at least 3 robots, not counting radar and dart.
- There are 4 operators: 1 for the heavy robot, 2 for infantry and 1 commander, who may also run the drone hangar and dart system. The sentry has no operator.
- The heavy robot starts with 400 HP and no 42 mm shooter fitted. At assembly level 3 or 4 it has 600 HP, a barrel heat limit of 300, cooling of 100 and a 16.5 m/s muzzle speed limit.
- The modular 42 mm shooter waits on a workbench and must be fitted during the match. It unlocks at level 3 assembly or 5 minutes in, and earlier for a team that is behind. In RMUL it is unlocked from the start but still has to be fitted in the match.
- Heavy robot limits: 36 kg without the shooter module, 41 kg with it, 300 Wh, 30 V, and a 600 mm cube when stowed. One expansion option is 1200 x 1200 x 1100 mm; a second option is left to the formal rules.
- The 42 mm module may weigh 6 kg including referee parts and must stow in a 400 mm cube. It carries no battery and runs on robot power, but may use up to 140 V internally, so it must be electrically isolated from the 30 V robot body.
- The drone is now a small, fully automatic craft with no shooter. It can ram outpost and base armor for projectile damage, block darts and projectiles, or hover to scout and bring the data back to the hangar.
- Drone weight must be 0.15 to 0.249 kg, and the size limit shrinks as weight rises: y = -0.001225x + 0.3225 (y in kg, x in mm). That works out to about a 141 mm cube at 0.15 kg and 60 mm at 0.249 kg.
- Drones must hover for at least 10 s and have soft propellers inside a full guard that keeps blades off armor at any impact angle. A remote emergency stop and a safety officer are required. Battery and voltage limits are undecided.
- The hangar holds up to 4 drones, stows within 300 x 300 x 200 mm, and is limited to 300 Wh and 30 V. It may launch drones with initial thrust, but only within a 15 degree cone angle about its vertical axis.
- The custom controller and custom client merge into one custom terminal that can replace the official client and remote. It gets video over UDP and match data over MQTT with ProtoBuf through a wired RJ45 port. Wireless devices are banned; the limit is 30 V.
- A tunnel on the highway replaces the ramp jump. Going over it gives 25% defense for 30 s; going through it gives 1.5x barrel heat cooling for 120 s. The same robot must read the field cards in order, within 3 s, with no other card in between.
- A new high ground in the base area is reached by three steps. The robot holding its own side's high ground gets 50% defense and can buy projectile allowance there without using remote exchange.
- The flight area and wireless charging area are gone. New hangar zones sit in the center of the field. Each operator desk is 120 x 75 cm with a PC, video link receiver and one 1GbE port.

## Where to look

| Pages | Topic |
|---|---|
| 6 | Summary of the main 2027 changes |
| 7 | Robot and operator lineup |
| 8-9 | Heavy robot attributes and 42 mm shooter unlock conditions |
| 9-11 | Heavy robot and modular 42 mm shooter build limits |
| 11-12 | Drone roles, safety requirements and size-weight formula |
| 12-13 | Hangar build limits |
| 13-14 | Custom terminal functions, protocols and limits |
| 15 | High ground drawing and buff |
| 15-16 | Tunnel drawing and buff triggers |
| 16-17 | Supply area and workbench |
| 18 | Hangar zones and operator room |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
