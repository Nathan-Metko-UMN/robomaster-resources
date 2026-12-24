# Winter Camp 2018 (high school) technical report, Group 11, champion infantry robot

<!-- source: https://bbs.robomaster.com/article/5960 -->
<!-- section: mechanical/infantry -->
<!-- about: Short report from the champion group of the 2018 high school winter camp on a quickly built infantry robot, with candid notes on chassis, feeder and control mistakes. -->

A 9-page report by Group 11, champions of the RoboMaster 2018 high school winter camp, on the infantry robot they built in about a week. It is beginner level and old; it helps as a list of first-build mistakes, not as a current design or rules reference.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/151436mrqyeir313lq3d37.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-11%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5960) · 9 pages · Winter Camp Group 11 (high school) · 2018

## Key points

- Schedule: day 1 planning, day 2 chassis design and machining, day 3 chassis assembly, day 4 gimbal mounting (ran late), day 6 chassis remade, days 7-8 matches. The robot was only finished at 3 o'clock on match day, which they blame on slow early work.
- The first chassis plate was too small to fit the referee system and armor plates. They cut a larger one from fiberglass and reused the old plate as an upper deck on an aluminum frame to carry the gimbal.
- They dropped independent suspension because of material and detail problems. The fiberglass plate flexed more than carbon fiber and gave some shock absorption, a benefit they admit was accidental.
- Four aluminum cross beams stiffen the robot for steadier shooting. After an argument over central or outer placement they chose outer, and report stable handling and good accuracy.
- Two part errors were patched by hand: the magazine was too small, so they added cardboard and hot-glue walls and a lid; the pitch-axis side plates were too far apart, so aluminum profile filled the gap and stopped the gimbal wobble.
- Setting the feeder wheel too fast for more damage made it spin without picking up projectiles, and caused jams. Slowing it down made shooting more efficient. They report a 5-minute continuous firing test with no jam.
- Tactics: they set the friction wheel speed for long range within the allowed muzzle speed, so the robot could hit opponents in the enemy base area from the bridge on its own side.
- In a match, a bearing and screw fell off the feeder wheel and jammed it, and the magazine took a long time to remove. Afterwards they concluded that a small hard stop at the feed slot would keep projectiles from being carried past the hole.
- Two software traps: the gimbal got no signal until they handled the CAN-related part of the code, and the chassis ignored the sticks until they commented out a line that suspended the chassis task.
- Their advice on teamwork: let one person design the whole chassis instead of splitting upper and lower plates, which led to delays and blame shifting. They report an unbeaten record at the camp.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Schedule and main design decisions |
| 3-4 | Chassis, cross beams, magazine and pitch-axis fixes |
| 5 | Jam test, tactics and software diagram |
| 6 | Remote control layout |
| 7-8 | Gimbal and chassis control problems |
| 8-9 | Shooter tuning, feeder jam and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
