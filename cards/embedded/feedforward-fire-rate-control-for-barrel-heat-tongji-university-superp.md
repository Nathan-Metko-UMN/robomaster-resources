# Feedforward fire-rate control for barrel heat, Tongji University SuperPower, RM2024

<!-- source: https://bbs.robomaster.com/article/630409 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Short derivation of the maximum fire rate that avoids barrel overheating for a chosen burst time, with calculated 2024 values by level. -->

Three-page derivation from Tongji University's SuperPower team (RM2024) of the highest fire rate that never overheats the barrel over a chosen burst time. The example numbers use 2024 heat limits and cooling rates, so replace them with the current season's values.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5f3536f52b004b16aa5797e07347c5881743214044205/%E6%9E%AA%E5%8F%A3%E5%B0%84%E9%A2%91%E5%89%8D%E9%A6%88%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/630409) · 3 pages · SuperPower, Tongji University · 2024

## Key points

- Core idea: compute the fire rate in advance from the heat limit and cooling rate. You either pick a burst time and get the allowed rate, or pick a rate and get how long you can hold it.
- Timing assumption: the referee system settles heat every 100 ms and adds shot heat before it subtracts cooling. A burst of t seconds therefore only gets t - 0.1 s of cooling credit.
- Symbols: m = heat limit, a = cooling per second, c = rounds per second, d = heat per round (10 in the examples), n = number of 100 ms ticks, so t = n/10. Safe condition: d*c*t <= m + a*(t - 0.1).
- Maximum rate for a chosen burst: c <= (10m - a)/(d*n) + a/d. Maximum burst for a chosen rate: n <= (10m - a)/(c*d - a).
- Suggested firing plan: shoot at the computed high rate for the first t seconds, then drop to the rate where heating equals cooling (a/d rounds per second).
- 2 s burst, 2024 rules: the burst-priority setting allows 10.95 rounds/s at level 1 and 38.20 at level 10. The setting the document calls fire-rate priority allows 6.30 and 27.60.
- 5 s burst: the two settings nearly meet at level 1 (4.98 against 4.92 rounds/s), but burst priority still leads at level 10 (18.88 against 15.84).
- Unused heat at the end of a burst is 1 to 8 units in every case listed, less than one round's 10 units. That is 0.40% to 3.08% as the document counts it, so little is lost by using the formula.
- Our check: the text gives the never-overheats case as c <= a/10, which only holds for d = 10. Use a/d for other projectiles. The file shows calculated values only, with no robot test and no source code.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Assumptions, symbols and derivation; formula for maximum burst time |
| 2 | Formula for maximum fire rate, firing plan, results for 2 s and start of 4 s bursts |
| 3 | Rest of 4 s results, 5 s results, conclusion on unused heat |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
