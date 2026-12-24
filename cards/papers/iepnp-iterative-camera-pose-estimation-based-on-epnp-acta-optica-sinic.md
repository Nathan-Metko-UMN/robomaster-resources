# IEPnP: iterative camera pose estimation based on EPnP (Acta Optica Sinica, April 2018)

<!-- source: https://github.com/pym96/MA_training -->
<!-- section: papers/vision -->
<!-- about: Chinese journal paper on IEPnP, an iterative version of EPnP that gives steadier camera pose estimates when image points are noisy. -->

A 7-page journal paper from Hebei University of Technology on solving camera pose from known 3D-2D point pairs (PnP). It is not a RoboMaster document; it sits in a vision group training repository as background reading. An English abstract and English figure captions are included.

[Chinese PDF](https://raw.githubusercontent.com/pym96/MA_training/main/OJ1804160000550GcIfL.pdf) · [Repo](https://github.com/pym96/MA_training) · 7 pages

## Key points

- Problem addressed: EPnP is fast, with cost growing linearly in the number of points, but its pose becomes unreliable when the pixel coordinates of the points are noisy. IEPnP keeps the EPnP idea of 4 virtual control points and adds iteration.
- Method: get a rough pose from a weak perspective model, place the 4 control points in the camera frame, refine 4 coefficients with Gauss-Newton so distances between control points stay constant, then recover R and t by absolute orientation.
- Simplification over EPnP: the null space dimension is always set to 4. The authors' eigenvalue test at focal lengths from 4 to 200 mm shows one near-zero eigenvalue at short focal length, rising to four at long focal length.
- Test setup is simulation only: 8 mm focal length, 1200 x 1600 pixel image, 12 um pixels, 5 control points within about 0.2 m of the origin. The rival is EPnP followed by Gauss-Newton refinement (EPnP+GN).
- With zero image noise, both methods give the same error statistics to every printed digit, so IEPnP brings no accuracy gain on clean points.
- With noise variance 4, mean relative rotation error is 0.00069 for IEPnP against 0.030 for EPnP+GN; mean relative translation error is 0.014 against 0.064.
- Median errors at that noise level are nearly equal (translation 0.0120 against 0.0122). The gain comes mostly from avoiding occasional unstable solutions, not from better typical accuracy.
- Run time is slightly lower than EPnP+GN in both tests. Plain EPnP without refinement was not timed, so the paper does not show IEPnP beating it on speed.
- Limit the authors admit: the result depends on the starting pose, and a start far from the truth gives a wrong answer. Reducing this dependence is left as future work.
- For armor plate use, note what is missing: no real camera images, no test with only 4 coplanar points, and no comparison with other PnP solvers such as POSIT or orthogonal iteration.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, introduction |
| 1-2 | Survey of analytical and iterative PnP methods |
| 2-3 | Camera model and EPnP control point equations |
| 3 | Null space dimension against focal length; cost function |
| 4 | Six-step algorithm summary; simulation setup |
| 4-5 | Results without image noise, Table 1 |
| 5-6 | Results at noise variance 4, Table 2 |
| 6 | Run time comparison (Fig. 8) |
| 6-7 | Conclusion and dependence on the initial pose |
| 7 | References, including the original EPnP paper |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
