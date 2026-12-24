# Target attack priority with a fuzzy wavelet neural network (Seafood-SIMIT, fwnn-matlab)

<!-- source: https://github.com/Seafood-SIMIT/fwnn-matlab -->
<!-- section: autonomy/decision -->
<!-- about: Short paper on scoring enemy targets by attack priority with a fuzzy wavelet neural network in Matlab, using five inputs; simulation only. -->

A 5-page course-style paper that goes with the fwnn-matlab repository. It trains a small neural network in Matlab to score which enemy target a RoboMaster robot should shoot first. Simulation only; no robot test is reported, and the season is not stated.

[Chinese PDF](https://raw.githubusercontent.com/Seafood-SIMIT/fwnn-matlab/master/RM-07%E5%9F%BA%E4%BA%8E%E5%B0%8F%E6%B3%A2%E6%A8%A1%E7%B3%8A%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E7%9A%84%E7%9B%AE%E6%A0%87%E6%94%BB%E5%87%BB%E4%BC%98%E5%85%88%E7%BA%A7%E8%AF%84%E4%BC%B0.pdf) · [Repo](https://github.com/Seafood-SIMIT/fwnn-matlab) · 5 pages

## Key points

- The network puts a wavelet network inside the output half of a fuzzy network. The fuzzy part is meant to handle uncertain match information; the wavelet part is meant to speed up learning and improve generalization.
- Five inputs describe each target: target type, attack ability, value, difficulty of hitting it, and armor plate area in the camera image. The single output is a priority score.
- Type scores fall from sentry 0.7, hero 0.6, infantry 0.5 and engineer 0.4 to outpost 0.3, base 0.2 and power rune 0.1. These are hand-set, so a team should replace them with its own match priorities.
- Attack ability runs from 0.0 to 0.9 in five levels, based on barrel count, projectile type and hit rate. Value runs from 0.1 to 0.9 in five levels. Hit difficulty runs from 0.6 (very easy) to 0.3 (hard) in four levels.
- Plate pixel area divided by the largest area stands in for both distance and heading angle. The paper treats a bigger plate in the image as a closer target that is easier to hit, so it scores higher.
- The layer layout is given as 5-5*5-5-5-1. It uses Gaussian membership functions, the first derivative of a Gaussian as the mother wavelet, and gradient descent to tune centers, widths, shifts and weights.
- After 2000 iterations the author reports a close fit to the training data and good predictions on unseen samples. This is shown only in plots, with no error figures and no comparison with a simpler method.
- Weak evidence: the paper prints only 7 sample rows (hero, sentry, infantry) and does not say how their priority labels were chosen. One row has a hit difficulty of 0.7, which is outside the paper's own scale. Treat it as a list of input ideas, not a proven targeting policy.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Goal and reasons for combining the two network types |
| 1-2 | Fuzzy network structure and formulas |
| 2-3 | Wavelet layer, output formulas and training method |
| 3-4 | The five input factors and their scores |
| 4 | Sample data table, network size and result plots |
| 5 | Simulation results and conclusion |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
