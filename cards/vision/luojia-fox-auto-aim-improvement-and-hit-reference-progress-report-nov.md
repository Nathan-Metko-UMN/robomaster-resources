# Luojia Fox: auto-aim improvement and hit-reference progress report (Nov 2026)

<!-- source: https://github.com/CHEOUS128/luojiafox -->
<!-- section: vision/auto-aim -->
<!-- about: Simulation report on two auto-aim fixes for fast-reversing targets (30.9% to 40.8% hits) and an aim-quality score for the operator display. -->

Progress report dated 29 Nov 2026 from the Luojia Fox auto-aim project. It tests the team's competition auto-aim code inside a home-built shooting game and adds an aim-quality readout for the operator. All hit rates come from simulation, not from a real robot.

[Chinese PDF](https://raw.githubusercontent.com/CHEOUS128/luojiafox/main/Custom%20Terminal/whugamaster/%E5%BC%80%E5%8F%91%E8%AE%B0%E5%BD%95/20261129_%E8%87%AA%E7%9E%84%E6%8F%90%E5%8D%87%E4%B8%8E%E5%91%BD%E4%B8%AD%E5%8F%82%E8%80%83%E9%98%B6%E6%AE%B5%E6%B1%87%E6%8A%A5.pdf) · [Repo](https://github.com/CHEOUS128/luojiafox) · 7 pages · Luojiahu (Luojia Fox)

## Key points

- Two fixes for targets reversing at high speed: the position gate that matches detections to a track now widens, within a bound, with estimated translation and spin speed; and the simulated gimbal compares reference and actual angle at each substep's midpoint, not at the end-of-frame time.
- Together the fixes raised hits from 309/1000 to 408/1000 on a target moving side to side at about 2.67 m/s, 5 m away, at 2 shots/s. The 95% interval for the gain is 5.7 to 14.4 percentage points over 10 paired seeds. This test predates the input and physics changes described below.
- A smaller 400-shot ablation gave 142 hits with neither fix, 169 with midpoint timing only and 205 with both. The authors warn that it used different seeds, so it cannot be used to split the 1000-shot gain between the fixes.
- The game had been feeding the auto-aim its own true position, which a real robot would not know. They removed it, so the filter now estimates only apparent relative motion, and its speed output must not be read as the target's true speed.
- Letting projectiles inherit the shooter's body velocity (22 m/s relative to the muzzle) moved the 10-case total from 55.92% to 68.19%. The report credits this to game physics, not to better auto-aim.
- That physics change was uneven: diagonal shooter motion went from 0 to 755 hits per 1000 and sideways motion from 30 to 320, but forward-backward motion fell from 970 to 800.
- Weak cases remain under the final rules: a target reversing at full speed is hit 42.9% of the time at 5 m and 24.3% at 8 m, and 38.7% when both robots move. A spinning target at 5 m is hit 88.5% of the time.
- The operator display shows a 0-100 aim score built from three terms: aim error scaled by armor plate size, target travel during projectile flight, and predicted rotation. It is explicitly not a calibrated hit probability; the team's probability model failed validation.
- Display rules worth copying: show "--" rather than 0% or an old value when the track is lost or stale, smooth only in the display layer (200 ms rising, 80 ms falling), and never feed the score back into tracking or firing.
- Still open at the time of writing: operator playtesting, play across several computers, long matches and the official UA interface. A later gimbal candidate that mixed in angular velocity gave no gain and was not enabled.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Tracking gate and gimbal timing fixes, 1000-shot test, input limits |
| 2 | Projectile velocity rule and 10-case hit table |
| 2-3 | Aim score formula and display rules |
| 3 | Aim score compared with measured hit rate per case |
| 4 | Interface checks, data records, open items |
| 5 | Chart: aim score and hit rate for all cases |
| 6-7 | Shot-by-shot curves for the first seed of each case |
| 7 | Where the raw data and logs are kept |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
