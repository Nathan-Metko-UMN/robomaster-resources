# Barrel heat limiting and firing strategy (forum post, 2018 season)

<!-- source: https://bbs.robomaster.com/article/4462 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Forum post on limiting barrel heat despite the 100 ms referee system delay by budgeting and counting shots, with 2018 firing strategy advice. -->

A 3-page forum post from April 2018 by an unnamed author on keeping an infantry robot under its barrel heat limit in firmware, plus advice on fire modes and muzzle speed. The heat, level and field buff numbers are from the 2018 rules and later seasons changed them; the counting method is the useful part.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201804/11/182321kc3eje6099n33y9k.attach/%E6%9E%AA%E5%8F%A3%E7%83%AD%E9%87%8F%E9%99%90%E5%88%B6%E5%92%8C%E5%B0%84%E5%87%BB%E7%AD%96%E7%95%A5.pdf) · [Forum post](https://bbs.robomaster.com/article/4462) · 3 pages · 2018

## Key points

- Core problem: the referee system's heat value updates about 100 ms after its muzzle speed value. Code that only checks heat thinks one more shot is allowed and overheats.
- Below 10 rounds/s the delay can be ignored: stop the feeder wheel when heat nears a threshold. Above 10 rounds/s, that only works with a threshold so low that fire rate suffers.
- Fix: budget shots in advance. Allowed shots = (heat limit - current heat) / assumed top muzzle speed, rounded down. Example: limit 90, heat 0, real speed 18-19 m/s, assumed 20 m/s, gives 4 shots.
- Count fired shots by watching for new muzzle speed readings from the referee system, and stop the feeder motor when the count reaches the budget.
- Do not clear the shot count just because the feeder stopped, since the old heat value would allow 1-2 extra shots. Also wait 100 ms after a shot and check that heat rose by about one shot's muzzle speed, allowing for cooling.
- A speed-loop feeder can overrun by 1-2 rounds at high speed. Remedies: tune the PID for faster response, cap output at what still moves a full magazine, and stop 1-2 rounds early. The author says this holds even at 20 rounds/s.
- Position-loop feeder control uses the same budget but is easier to control: 4 allowed shots means turning 4 slots, without the overshoot.
- Fire modes: hold-to-fire suits low hit odds, such as infantry brawls. A fixed n-round burst suits likely hits, such as the base or the large armor plates on hero and sentry. Single fire was judged unnecessary with 1,100 rounds supplied per match.
- Low muzzle speed with a high fire rate gives more damage within the heat limit, but the trajectory is so poor that mid-range, long-range and high targets are out of reach.
- Suggested muzzle speed by level: low at level 1 to keep a usable fire rate, higher from level 2 to attack hero and sentry, and higher again at level 3 for long lob shots.
- In 2018, the bridgehead, pass and bunker positions gave 5x cooling, and the bunker also gave 50% defense. The author suggests reading this status from the referee system and raising muzzle speed automatically.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Heat update delay, shot budget formula and shot counting |
| 1-2 | When to reset the shot count, with waveforms |
| 2 | Speed-loop and position-loop feeder control, logic diagram |
| 3 | Fire modes, muzzle speed by level, field buff positions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
