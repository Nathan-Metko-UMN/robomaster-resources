# Simple power rune detection and prediction tutorial (simulation exercise, August 2021)

<!-- source: https://github.com/0x504B0304/RoboMaster-simulation-exercise -->
<!-- section: vision/energy-rune -->
<!-- about: Beginner write-up of power rune blade detection with OpenCV and motion prediction by fitting a sinusoidal speed curve, including a failed first approach. -->

A 10-page write-up, dated 2021-08-07, of a C++ exercise using OpenCV and Eigen that finds the target blade of a simulated power rune and predicts its motion. The author calls it a learning simulation, not ready for real use. Check rune appearance and motion against current rules.

[Chinese PDF](https://raw.githubusercontent.com/0x504B0304/RoboMaster-simulation-exercise/main/%E5%8F%88%E8%87%AD%E5%8F%88%E9%95%BF%E7%9A%84%E7%AE%80%E5%8D%95%E6%95%99%E7%A8%8B.pdf) · [Repo](https://github.com/0x504B0304/RoboMaster-simulation-exercise) · 10 pages · not stated · 2021

## Key points

- Rotation center: convert to grayscale, threshold, find contours, fit minimum-area rectangles and take the smallest one, which is the R mark at the hub. This relies on a black background and red lights.
- Target blade: flood-fill the background from the top-left corner so that enclosed regions become isolated. Two of these regions have the same shape and sit a thin gap apart, so dilation is used to bridge the gap. Area or aspect ratio can then pick out the target.
- First attempt that failed: fitting the integrated angle worked in Python, with both gradient descent and Bayesian linear regression. It did not carry over to C++, because a camera only sees angles from 0 to 2π while the fit needs a continuously growing angle.
- Working approach: fit the phase of the sinusoidal speed curve to measured angular speed, taken as the angle difference between two frames over time. The other speed parameters (amplitude, frequency, offset) are passed in as known values, not estimated.
- Sampling interval is a trade-off. A very short one divides angle noise by a tiny time step and creates huge speed outliers; a long one is less noisy but a poorer estimate of instantaneous speed. No recommended value appears in the text.
- Huber loss replaces squared error so outliers do not wreck the fit. Each update runs 10 gradient-descent iterations over the stored samples; the Huber threshold and learning rate need tuning.
- Samples sit in a fixed-size queue that drops the oldest, which bounds memory and compute time. Fitting starts only after a minimum sample count, to lower the risk of settling in a poor local minimum.
- Angle wraparound must be handled twice: when differencing frames for speed, and when comparing predicted with measured angle. For the second, the author shifts the difference by 2π until it falls between -π and π.
- After the phase converges, a nearly constant angle offset remains between prediction and target. It is estimated from the newest frame and exponentially smoothed, which avoids averaging the full history.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task, program structure and class interface |
| 2-3 | Finding the rotation center and target blade |
| 4-5 | Angle-based fit and why it failed |
| 5-7 | Speed-based fit and sampling interval |
| 7 | Huber loss and sample queue |
| 7-8 | Angle convention, wraparound and phase fit |
| 9 | Initial angle estimate and smoothing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
