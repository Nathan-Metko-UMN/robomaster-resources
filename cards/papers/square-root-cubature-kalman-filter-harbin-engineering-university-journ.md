# Square Root Cubature Kalman Filter (Harbin Engineering University journal paper, 2012)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: papers/control -->
<!-- about: 2012 paper giving a 13-step square-root cubature Kalman filter, with simulated accuracy and run time compared with EKF and CKF. -->

A 4-page academic paper from Harbin Engineering University (Journal of Projectiles, Rockets, Missiles and Guidance, April 2012) on a square-root version of the cubature Kalman filter (CKF). It is not a RoboMaster document; it was attached to a forum post on an algorithm.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112932mgqjexj2h23kj8hx.attach/%E5%B9%B3%E6%96%B9%E6%A0%B9%E5%AE%B9%E7%A7%AF%E5%8D%A1%E5%B0%94%E6%9B%BC%E6%BB%A4%E6%B3%A2%E5%99%A8_%E9%83%9D%E7%87%95%E7%8E%B2.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 4 pages · Harbin Engineering University (paper authors, not a RoboMaster team)

## Key points

- Idea: the filter (SRCKF) carries the square root of the covariance matrix from step to step instead of the full matrix. This avoids divergence from rounding error and keeps the covariance from going negative.
- Like the CKF, it uses 2n equally weighted sample points for n states, placed at plus and minus sqrt(n) along each axis. The points go through the nonlinear model directly, which avoids the linearization error of an extended Kalman filter (EKF).
- The recipe has 13 steps: Cholesky factor of the starting covariance, QR decomposition for the predicted and innovation square roots, two matrix divisions by the innovation square root for the gain, and a Cholesky downdate to finish.
- 1D test (50 steps, 50 Monte Carlo runs), mean RMS error: EKF 2.221, CKF 2.112, SRCKF 1.935. The authors claim about 10% better accuracy than the CKF; the table works out to about 8%.
- Run time in the same test: EKF 0.0057 s, CKF 0.0153 s, SRCKF 0.0102 s. SRCKF takes about a third less time than the CKF but still nearly twice as long as the EKF.
- 3-state falling-body tracking test, 50 runs: SRCKF had lower altitude and speed errors than both others and converged faster. These results are shown only as plots, without a table.
- Authors' advice: with few states the gain over an EKF is limited; the filter pays off as the state count grows.
- Admitted limit: accuracy when noise statistics are wrong or the filter is sensitive to its starting value still needs robustness work. All results are simulation, with no hardware test.
- Check the equations before coding. In the extracted text, the scale factor in eq. 37 (1/2n) does not match the 1/sqrt(2n) form expected from eqs. 32 and 39. Compare with the 2009 Arasaratnam and Haykin CKF paper it cites.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, motivation, and the integral behind the filter |
| 2 | Cubature point rule and standard CKF equations (eqs. 3-27) |
| 2-3 | SRCKF advantages and the 13-step algorithm (eqs. 28-44) |
| 3 | 1D simulation, error plots, accuracy and run-time table |
| 3-4 | Falling-body tracking model, parameters and error plots |
| 4 | Conclusions, limits and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
