# Journal paper: EKF tracking with a Singer maneuver model in mixed coordinates (2017)

<!-- source: https://github.com/pym96/MA_training -->
<!-- section: papers/vision -->
<!-- about: 2017 aerospace paper on EKF tracking with a Singer maneuver model; background reading for auto-aim target tracking, not RoboMaster-specific. -->

A 2017 aerospace paper from the journal Computer Simulation (vol. 34, no. 7) on radar tracking of ballistic missiles, kept in the MA vision group's training repository. It is not about RoboMaster; its use here is as background on Kalman filter tracking of a target that maneuvers.

[Chinese PDF](https://raw.githubusercontent.com/pym96/MA_training/main/%E6%B7%B7%E5%90%88%E5%9D%90%E6%A0%87%E7%B3%BB%E4%B8%8B%E8%B7%9F%E8%B8%AA%E8%87%AA%E7%94%B1%E6%AE%B5%E5%BC%B9%E9%81%93%E5%AF%BC%E5%BC%B9%E7%9A%84%E4%BC%98%E5%8C%96%E7%A0%94%E7%A9%B6.pdf) · [Repo](https://github.com/pym96/MA_training) · 6 pages

## Key points

- Useful idea for auto-aim: keep the target state (position, velocity, acceleration) in Cartesian axes, but do the measurement update in the sensor's own terms: range, azimuth and elevation. This keeps the motion equations simple.
- The price is a nonlinear measurement function, so the paper uses a first-order extended Kalman filter (EKF) with a Jacobian. The authors chose it mainly for its low computing load.
- The Singer model treats unknown target acceleration as zero-mean noise that is correlated in time, not as white noise. It has two main settings: a maneuver frequency (inverse of the correlation time) and an acceleration variance.
- The variance setting comes from the largest expected acceleration, the probability of that maximum, and the probability of no maneuver. The same recipe can give a first guess for process noise on other targets.
- Simulation only: 200 Monte Carlo runs with 1 Hz measurements and 15 m range noise. There is no real sensor data.
- Adding the Singer model cut steady RMS error from about 320 to 255 m in position, 68 to 48 m/s in velocity, and 21 to 18 m/s² in acceleration, compared with a gravity-only model.
- Limits for RoboMaster: the gravity and Earth-rotation terms do not matter at arena scale, and the time constants and noise values do not carry over. The paper does not cover spinning targets, armor plate switching or camera delay.
- The scan is poor and many equations are garbled in the text layer, so read formulas from the page images. A standard English text on Kalman filtering or maneuvering-target tracking will be easier to learn from.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, introduction and the mixed-coordinate idea |
| 2 | Coordinate transforms and gravity-only motion model |
| 2-3 | Singer maneuver model and combined state equation |
| 3-4 | Range/azimuth/elevation measurement model and its Jacobian |
| 4 | EKF equations, simulation setup, results and conclusion |
| 5 | Error plots with and without the Singer model; references |
| 6 | End of an unrelated network paper, then the last references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
