# PhD thesis: moving-target tracking from a drone and vision-aided drone landing (NUDT, 2008)

<!-- source: https://bbs.robomaster.com/article/5038 -->
<!-- section: papers/vision -->
<!-- about: 2008 Chinese PhD thesis on tracking moving targets from a drone, removing camera motion, detecting small lights and guiding landing with two ground cameras. -->

A 2008 doctoral thesis from China's National University of Defense Technology, shared on the RoboMaster forum in 2018. It is general computer vision research, not a RoboMaster robot report, and predates deep-learning detectors. Its page text is a rough scan.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/16/193848ablmf5h2ql32hsch.attach/%E6%97%A0%E4%BA%BA%E6%9C%BA%E5%B9%B3%E5%8F%B0%E8%BF%90%E5%8A%A8%E7%9B%AE%E6%A0%87%E6%A3%80%E6%B5%8B%E4%B8%8E%E8%B7%9F%E8%B8%AA%E5%8F%8A%E5%85%B6%E8%A7%86%E8%A7%89%E8%BE%85%E5%8A%A9%E7%9D%80%E9%99%86%E7%B3%BB%E7%BB%9F%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/5038) · 178 pages · National University of Defense Technology (author's school; no RoboMaster team stated)

## Key points

- Camera ego-motion removal: match interest points between two frames, fit an affine model with RANSAC, warp one frame and subtract. Each point gets a 16-value Gabor descriptor tied to its own scale and direction. Less background clutter remained than with SIFT on airfield, jungle, mountain and island images.
- The affine model is an approximation: points at different depths do not share one exact transform. Keep this in mind before using frame subtraction from a moving gimbal over a scene with strong depth changes.
- Gabor-based gradients resist noise better than Sobel or Prewitt. On a 10 degree edge (true slope value 0.177) with noise level 50, the Gabor result was 0.189, against 0.291 for Sobel and 0.278 for Prewitt.
- Tracking in clutter: colors inside the target box are compared with a ring just outside it, and pixels that look like background get low weight. Adding these weights to least-squares matching or Mean Shift kept lock on aircraft where the plain versions and a particle filter failed.
- Average time on a 2.4 GHz Celeron with 512 MB RAM, two sequences: Mean Shift 16.5 and 17.5 ms, weighted least-squares 30.8 and 56.0 ms, plain least-squares 47.8 and 49.2 ms, 30-particle filter 150.7 and 200.4 ms. Mean Shift was fastest but lost the target easily.
- A scale and rotation adaptive Mean Shift tracker fits an ellipse to the target and updates position, size and angle in turn. The author admits it is too slow for real time and weak on faint targets in cluttered scenes.
- Small bright spots: a normalized LOG-type filter responds most when its scale matches the spot size, so it gives both center and size as a light grows from a dot to a blob. This idea could carry over to finding a dart guide light or another small lamp.
- Landing aid: one camera on each side of the runway tracks a lamp on the drone, and a main computer triangulates its 3D position. Compared with onboard GPS, error was 15 cm in X, 30 cm in Y and 80 cm in Z.
- Calibration used marker poles at about 245 m and 346 m, surveyed with differential GPS. The pass limit was 15 cm in Y and 5 cm in X and Z, yet some listed Z errors were 10 to 11.5 cm. Changing the aperture can nudge the focus ring and spoil the calibration.
- Sunlight could hide the lamp. The proposed fixes were a better lamp position, infrared LEDs with an 850 nm band-pass filter, and a wide dynamic range camera.
- Saving each frame as its own file dropped frames because of disk seek time. Writing everything to one large file and splitting it later recorded 25 minutes (15.8 GB) with no loss. Buffering in RAM was the faster option for short runs.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | English abstract |
| 11-34 | Background, survey of tracking and small-target methods, thesis layout |
| 35-48 | Theory: scale space, Gabor wavelets, Mean Shift |
| 49-67 | Corner detection with Gabor gradients and comparisons |
| 68-79 | Camera models, affine approximation, descriptor design |
| 80-90 | Ego-motion removal steps and results against SIFT |
| 91-104 | Background-aware weights and weighted least-squares tracking |
| 105-114 | Timing table and weighted Mean Shift tracking |
| 115-129 | Scale and rotation adaptive Mean Shift |
| 130-137 | Two-camera landing system, layout and calibration |
| 138-143 | Small bright target detection and tracking |
| 144-146 | Recording images without dropped frames |
| 147-150 | Sunlight, fog, filters and camera choice |
| 151-153 | Detection tests and comparison with GPS |
| 154-156 | Conclusions and known limits |
| 172-175 | Appendices: calibration math and filter proof |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
