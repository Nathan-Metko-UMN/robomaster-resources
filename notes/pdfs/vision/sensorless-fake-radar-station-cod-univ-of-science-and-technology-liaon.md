# Sensorless "fake radar" station, COD (University of Science and Technology Liaoning), 2024

<!-- source: https://bbs.robomaster.com/wiki/4577/9649 -->
<!-- section: vision/radar -->
<!-- about: How a C board with no sensors can mark enemy robots by guessing positions and reading referee system feedback, under 2024 rules. -->

Short design note from the COD team, dated May 2024, for a RoboMaster 2024 radar station with no camera or LiDAR: a C board guesses enemy positions and checks the referee system's replies. It depends on the 2024 marking rules and message IDs, so check the current rules before copying it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202405/20/151018qv8az1d1ucd1ucv4.attach/RM_Radar%20%E6%80%9D%E8%B7%AF.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/9649) · 6 pages · COD, University of Science and Technology Liaoning · 2024

## Key points

- Core trick: send guessed enemy coordinates with referee command 0x0305 (10 Hz limit), then read marking progress from 0x020C (1 Hz). If progress rises, the guess was close, so the loop closes without any sensor.
- 2024 rules it uses: error under 0.8 m is accurate, 0.8 to 1.6 m is semi-accurate, 1.6 m or more is wrong. Progress runs from 0 to 120, and the authors treat a target above 100 as locked.
- V1 sends only fixed points where robots tend to stay: two cover the sentry's starting patrol area, two cover the main hero spots and one covers the engineer. They report it kept a sentry spinning in place marked the whole time.
- V2 shares out the 10 messages per second. A locked target needs only about 2 Hz, because a gap over 0.5 s counts as an error, so the remaining messages go to finding or building up other targets.
- V3 tried several guess points per target within one second, using +0.5 for semi-accurate and -0.8 for wrong. It was dropped: feedback is in whole numbers, so small gains do not show.
- V4 splits the map into search circles of 1.6 m radius and checks neighboring circles when a target disappears. The authors estimate 2 points per second, about 8 s for half the field and at most 10 s to find a target.
- V5 is a proposal to pair this with a real radar station: when vision loses a robot in a blind zone, search only the area it could have reached.
- Admitted weakness: the 1 Hz feedback lags badly for fast robots, so the method suits targets that stay in place for a while.
- The first version was written in one evening just before the team left for competition, and they say it worked in testing, but give no match data. They suggest it as a fallback for teams with no radar budget.
- Double-damage trigger: automatic on a countdown or sentry health, or manual by having the gimbal operator use the dart target switch command (0x020A) as a spare signal.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Marking rules and referee messages |
| 2 | V1 fixed points, V2 message sharing, start of V3 |
| 3 | V3 scoring math and why it fails, V4 map search |
| 4 | V5 fusion with a real radar, module breakdown, afterword |
| 5 | Field maps with grid, search circles and blind zones; manual double-damage trigger |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
