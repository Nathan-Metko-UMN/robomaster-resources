# Practice sheet: how a robot dog stands level (leg geometry, feedback gain and delay)

<!-- source: https://github.com/NONONODOUBT/shoutui-daogoupao -->
<!-- section: learning/robotics-courses -->
<!-- about: One-page exercise sheet on quadruped leg geometry, body leveling, feedback gain and why delay causes overshoot; no answers included. -->

One-page problem set dated November 2026 from the GitHub repo NONONODOUBT/shoutui-daogoupao, a video course with notebooks on legged robots. It covers the Lite3 quadruped in MuJoCo simulation, not a RoboMaster robot, but the leveling math also applies to legged chassis.

[Chinese PDF](https://raw.githubusercontent.com/NONONODOUBT/shoutui-daogoupao/main/%E5%9B%9B%E8%B6%B3/%E4%B8%80%E5%8F%AA%E7%8B%97%E6%80%8E%E4%B9%88%E7%AB%99%E8%B5%B7%E6%9D%A5/%E7%BB%83%E4%B9%A0%E5%8D%95.pdf) · [Repo](https://github.com/NONONODOUBT/shoutui-daogoupao) · 1 page · not stated

## Key points

- Leg geometry: thigh and shank have equal length L, with the foot directly under the hip. Leg length is h = 2L cos(theta) and the knee bends by 2 theta. For L = 0.205 m and h = 0.286 m, we calculate theta of about 45.8 degrees and a knee angle of about 91.5 degrees. Shortening the leg by 2 cm raises theta by about 3.8 degrees.
- Body roll on a tilted board: roll is about the board angle plus arctan(left leg length minus right leg length, divided by foot spacing W). The IMU gives body roll and the leg difference is commanded, so the board angle can be calculated without a separate sensor.
- Worked case: W = 0.318 m and a 10 degree board roll. By our calculation, leveling the body needs a leg length difference of about 5.6 cm, with the right leg longer under the sheet's sign convention.
- The leveling loop runs every 20 ms and moves the leg difference a fraction alpha of the way to its target. For small angles this equals a roll feedback gain w = -alpha W / 0.02. By our calculation, alpha = 0.1 gives w of about -1.6 per second.
- A policy trained in ideal simulation learned a roll gain of -9.2. We calculate that this equals alpha of about 0.58, far more aggressive than 0.1. The sheet asks what happens to that gain once 20 ms of delay is added.
- Delay exercise: each correction uses the error from two steps earlier. By our calculation, gain 0.15 brings an error of 1 down to about 0.24 by step 8, while gain 0.75 overshoots to about -1.44 at step 6 and is unstable. Lesson: the harder you correct, the less delay you can tolerate.
- The sheet tells readers to check the answers at the end, but this one-page PDF has none. It also relies on a gain trade-off table shown only in the video. The author says the parameters are teaching settings.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Problem 1: leg length and joint angles |
| 1 | Problems 2-3: body roll, board angle and leg length difference |
| 1 | Problem 4: converting the learned gain to alpha |
| 1 | Problem 5: hand calculation of delay and overshoot |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
