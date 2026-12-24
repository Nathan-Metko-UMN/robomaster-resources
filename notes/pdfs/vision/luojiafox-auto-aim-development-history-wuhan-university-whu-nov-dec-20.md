# Luojiafox auto-aim development history, Wuhan University (WHU), Nov-Dec 2026

<!-- source: https://github.com/CHEOUS128/luojiafox -->
<!-- section: vision/auto-aim -->
<!-- about: WHU log of auto-aim debugging in a simulated match game: timing bugs, per-shot hit tests, failed candidates and porting notes. -->

A dated log of 38 entries on debugging a WHU auto-aim stack inside a home-built 1v1 match game (whugamaster), then porting fixes to a 2027 wheel-legged infantry code base. Code and tests were partly AI-assisted. Nearly all results come from simulation with ideal armor corners, not real robots.

[Chinese PDF](https://raw.githubusercontent.com/CHEOUS128/luojiafox/main/Custom%20Terminal/whugamaster/%E5%BC%80%E5%8F%91%E8%AE%B0%E5%BD%95/%E8%87%AA%E7%9E%84%E5%BC%80%E5%8F%91%E5%8E%86%E5%8F%B2.pdf) · [Repo](https://github.com/CHEOUS128/luojiafox) · 24 pages · Luojiafox project, Wuhan University (WHU) · 2027

## Key points

- A key bug: the tracker assumed a fixed 12 ms step while the game sent observations about every 60 ms, so a 1 m/s target was estimated at about 5 m/s and the view swung away. The fix uses the real time between successful observations.
- The old code also overwrote the vehicle-center velocity with the speed of a single armor plate, which mixes in rotation. They removed that and reset the helper filter on plate switches, phase jumps or gaps over 0.1 s. Of 1009 numeric checks, 29 failed before the fix and none after.
- Bind each detection to its own image, capture time and gimbal attitude. The original double buffer could pair the previous frame's result with the current frame's metadata. A seven-file patch addresses this but has not been tested in the full CUDA build. Delay must be compensated only once.
- Per-shot scoring replaced plate-center distance. At 5 m, with the target reversing at about 2.67 m/s, hits rose from 309/1000 to 408/1000 using a motion-aware association gate plus midpoint timing in the game's view control. That setup still used in-game self position, later removed.
- Letting projectiles inherit the shooter's velocity raised hits from 5592 to 6819 per 10000. The log credits this to a game physics change, not the algorithm. Shooting while moving forward and back got worse, from 970 to 800 per 1000.
- Hit probability is hard to calibrate. An early model passed on average (about 1.3 points of error) but showed 100% while the shooter moved and missed. Later models failed per-condition checks, so the game shows a reference score and does not call it a probability.
- The December study listed 36 routes, including SQPnP, IMM, UV measurements, Huber, CA/Singer and direct planning, though not all were built. The last round fired 65,739 simulated shots. No candidate passed every check, so the baseline stayed.
- A typical trade-off: constraining the radius with continuous position raised five weak cases from 818 to 1112 hits per 3000, but diagonal self-motion fell from 423 to 387 per 600. Also matching velocity did not recover the loss.
- More accepted observations can mislead. Under 0.5 px noise, switching to Mahalanobis association raised valid output from about 11% to 86%, yet 5 m hits fell from 6/80 to 3/80 and 95th-percentile view speed rose from about 41 to 159 deg/s.
- Still open as of 19 December 2026: real camera images, the full CUDA/TensorRT build, linked ARM firmware, official interface tests and cross-computer 1v1 play. Accuracy on sudden reversals also failed its target in the closed-loop tests.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Table of contents for entries 1-35 |
| 3-4 | First integration, view swinging, and diagnosis of the timing bug |
| 4-6 | Fix design, closed-loop results and page timing |
| 6 | Timing and velocity fix in the original competition code |
| 6-9 | Game armor size, spinning and collision changes |
| 9-11 | Frame sync rules, per-shot scoring, 309 to 408 result |
| 11-13 | Hit probability calibration and release checks |
| 13-15 | Self-motion gap, original inputs restored, projectile rule change, rejected models |
| 16-18 | Review of gains and the reference score formula |
| 18-19 | Real compute-time tests and first candidate algorithms |
| 19-20 | Wide candidate comparison, ablations and regressions |
| 21 | Research archive and shot-count accounting |
| 22 | Notes for moving fixes back to the robot code |
| 23 | 2027 wheel-legged code base and video-link sync |
| 24 | Version 1.0.0 release, builds and remaining gaps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
