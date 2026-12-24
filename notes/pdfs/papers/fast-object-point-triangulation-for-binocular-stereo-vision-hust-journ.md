# Fast Object-Point Triangulation for Binocular Stereo Vision (HUST journal paper, 2009)

<!-- source: https://bbs.robomaster.com/article/353 -->
<!-- section: papers/vision -->
<!-- about: 2009 HUST paper giving an inversion-free formula for locating a 3D point from two camera views, with simulated comparisons against two least squares methods. -->

An 8-page 2009 paper from Huazhong University of Science and Technology in the journal Information and Control (vol. 38, no. 5), shared on a RoboMaster forum in 2015. It is general stereo vision theory, not RoboMaster work, so no season rules affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/18/151646p8nqqthl0i72n8i8.attach/%E5%8F%8C%E7%9B%AE%E7%AB%8B%E4%BD%93%E8%A7%86%E8%A7%89%E4%B8%AD%E7%89%A9%E7%82%B9%E5%AE%9A%E4%BD%8D%E7%9A%84%E4%B8%80%E7%A7%8D%E5%BF%AB%E9%80%9F%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/353) · 8 pages

## Key points

- Problem: calibration and pixel errors mean the two camera rays for one target usually do not meet, so the 3D point has to be estimated. The paper compares three ways to do that.
- Its method takes the midpoint of the shortest segment joining the two rays. The authors prove this is also the point with the smallest summed squared distance to both rays.
- Main contribution: a closed-form formula with no matrix inversion. It uses the eigenvalues 1-c, 1+c and 2, where c is the dot product of the two unit ray directions, with eigenvectors along N1+N2, N1-N2 and N1xN2.
- To implement it: get each ray direction from a cross product of two rows built from the projection matrix and pixel coordinates, use the two camera centers as the points on the rays, then apply equation 21. Parallel rays are treated as a point at infinity.
- Criticism of ordinary least squares: equations with larger coefficient rows pull harder on the answer. Normalizing the rows fixes that, but both versions still change if the same two rays are written as different plane equations.
- Test setup is simulation only: 81 points 400 mm from the left camera, focal length 1000 px, camera offsets of only 10 mm on two or three axes. Noise is 1 or 2 px on the right image only, plus 0.057 degree rotation noise in groups 2 and 3.
- The accuracy gain is tiny. In group 2 at 1 px noise, mean error was 13.304 for the midpoint method against 13.355 for least squares (units not printed, apparently mm). The practical benefit is simpler math.
- The authors say the midpoint method always had the lowest mean and standard deviation, but their tables show two exceptions: normalized least squares has a lower mean in group 1 at 2 px, and a marginally lower deviation in group 2 at 1 px.
- Gaps to know about: no run times are reported despite the word fast in the title, and there are no real camera images or tests at longer range.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Camera model and the four linear equations |
| 2-3 | Least squares and normalized least squares, and their weaknesses |
| 4-5 | Proofs that the midpoint minimizes distance to both rays |
| 5-6 | Inversion-free formula (equations 19-21) |
| 6 | Step-by-step algorithm |
| 6-7 | Simulation setup and noise model |
| 7-8 | Error tables for the three test groups |
| 8 | Conclusion and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
