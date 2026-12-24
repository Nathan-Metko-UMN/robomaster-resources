# Inverse Ballistics and a Numerical Pitch Solver (RobopioneersVision, 2023)

<!-- source: https://github.com/RobopioneersVision/RobopioneersVision.github.io -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Derives gimbal pitch from target distance and height with a drag-free model and bisection; useful as background, but the math and C code contain errors. -->

12-page derivation, dated 2023-02-07 and hosted in the RobopioneersVision repository, of the gimbal pitch needed to hit a target at a known distance and height. It uses a gravity-only model with bisection. It assumes 15, 18 and 30 m/s muzzle speeds, so check the current limits. Its math and code have errors.

[Chinese PDF](https://raw.githubusercontent.com/RobopioneersVision/RobopioneersVision.github.io/source/source/_posts/Todo/%E5%BC%B9%E9%81%93%E5%8F%8D%E8%A7%A3%E5%8F%8A%E6%95%B0%E5%80%BC%E8%A7%A3%E6%B1%82%E8%A7%A3%E7%A8%8B%E5%BA%8F.pdf) · [Repo](https://github.com/RobopioneersVision/RobopioneersVision.github.io) · 12 pages

## Key points

- Accuracy goal: at most 6 cm vertical error for targets within 6 m, ignoring shooter error. This comes from the smallest armor plate, given as 12 cm high by 13 cm wide, and a normal fighting range of 2 to 6 m.
- Timing goal: solve within 3 ms, because target lock updates at 200 Hz (5 ms) and gimbal control runs at 500 Hz (2 ms). It must meet this on a Jetson TX2 and ideally on an STM32F4. No measured run times or shooting tests are given.
- Method: substitute x = cos²(pitch) into the drag-free trajectory equation, then find the root of f(x) = d·sqrt(x - x²) - h·x - g·d²/(2v²) on [0, 1] by bisection. Here d is horizontal distance, h is height and v is muzzle speed.
- Useful geometry: a target above the muzzle but below the peak height v²·sin²(pitch)/(2g) is crossed twice, once rising and once falling. A solver must choose which solution it wants.
- Speed idea: store sqrt(x - x²) in a lookup table, since it does not depend on the target. The authors estimate about 300,000 entries (2.4 MB) for 0.1° resolution, too much for an STM32 with 1 MB, so they suggest a smaller table plus live calculation.
- Our check, drag: the document dismisses air drag using Stokes' law, which does not hold at these speeds. With a typical sphere drag coefficient, drag on a 17 mm projectile at 30 m/s is about 0.06 N, more than its 0.04 N weight. Add a drag model before real use.
- Our check, closed form: the document says an exact solution is unlikely, but the same drag-free equation is a quadratic in tan(pitch) and can be solved directly. Bisection is not needed for this model.
- Our check, search intervals: the derivative on page 7 drops a factor of 2, so the split points on page 8 are wrong. The function also has only one turning point, not two. Do not reuse the three-interval procedure as written.
- Our check, code: the C loop on page 9 evaluates formula(middle_value, ...) where it should pass middle, so it will not bisect correctly. The MATLAB expression on page 8 divides by h, so it fails for a target level with the muzzle.
- The pitch range is limited to 0° to 90°, so shooting downward is not covered. Yaw is assumed to be already aligned, and target motion is not predicted.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Problem, accuracy and timing requirements |
| 4 | Why drag and Magnus force are ignored |
| 5-6 | Forward trajectory equations and the two-solution case |
| 6-7 | Inverse equation for pitch |
| 7-8 | Bisection intervals and procedure |
| 8-9 | MATLAB and C code, error sources |
| 10 | Lookup table and memory estimate |
| 11-12 | Table of sqrt(x - x²) in steps of 0.01 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
