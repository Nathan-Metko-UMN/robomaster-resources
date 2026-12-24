# Nonlinear Filters for Inertial Navigation Initial Alignment (Beijing IT PhD Thesis, 2011)

<!-- source: https://bbs.robomaster.com/article/1558 -->
<!-- section: embedded/state-estimation -->
<!-- about: 2011 PhD thesis comparing EKF, UKF, CKF, H-infinity and particle filters for inertial navigation alignment; useful as filter theory, not RoboMaster-specific. -->

A 2011 doctoral thesis from Beijing Institute of Technology on finding the starting attitude of a strapdown inertial navigation system on a swaying base. It is not a RoboMaster document; it came attached to a 2015 forum post on MPU6050 attitude estimation.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/04/205305h1ull9e11388vv8q.attach/%E5%9F%BA%E4%BA%8E%E9%9D%9E%E7%BA%BF%E6%80%A7%E6%BB%A4%E6%B3%A2%E7%9A%84%E5%88%9D%E5%A7%8B%E5%AF%B9%E5%87%86%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1558) · 187 pages · Not a RoboMaster team document (Beijing Institute of Technology thesis)

## Key points

- Relevance: the tests use a vehicle-mounted laser gyro unit with 0.01 deg/h constant drift, sampled at 100 Hz. Do not expect its accuracy figures to carry over to a hobby MEMS IMU; the filter math is the reusable part.
- Chapter 2 is a compact reference for strapdown basics: coordinate frames, the attitude matrix, quaternion, velocity and position updates, and a nonlinear error model that allows a large heading error.
- The EKF has two stated weaknesses: Jacobians are hard to derive, and first-order linearization can lose accuracy or diverge when the system is strongly nonlinear and the sample time is not short enough.
- Three sigma-point filters (DDF2, UKF, CKF) gave similar accuracy and convergence in simulation. DDF2 took the most compute time and CKF the least, so CKF is the cheap choice among them.
- A plain UKF struggled with heading: under white noise its heading error was still about 1368 arcsec after 360 s, while both level angles settled within about 20 s.
- Estimating the noise statistics online helps. An adaptive UKF, and a version that splits and merges several Gaussians, both converged faster in heading; the second ended near 52 arcsec in the white-noise case.
- The H-infinity UKF converges quickly in heading (about 150 s under Markov noise) but gives worse level angles. Blending it with a UKF kept level error near 30 arcsec under white noise and within 60 arcsec under Markov noise.
- Two improved Gaussian particle filters are proposed: one uses randomized Halton samples, the other a CKF to choose where to sample. Under white noise the first cut heading error to about 40 arcsec, against 184 for the basic version.
- Vehicle test: 30 data runs, nearly all disturbed (for example by people getting in and out or doors opening), each with 90 s coarse and 210 s fine alignment. Inertial-frame coarse heading stayed within about half a degree per group; three analytic methods did far worse, with errors of many degrees.
- In those runs the split-merge UKF and the CKF-based particle filter held the heading standard deviation under 0.02 deg, against under 0.03 deg for the UKF. The author leaves real-time FPGA or chip implementation of the particle filters as future work.

## Where to look

| Pages | Topic |
|---|---|
| 8-9 | English abstract |
| 10-14 | Table of contents |
| 19-25 | History of estimation theory and filter types |
| 27-38 | Strapdown basics: frames, attitude, velocity and position updates, error model |
| 38-46 | Coarse and fine alignment, simulation setup |
| 47-51 | Bayesian filtering and EKF |
| 51-65 | DDF2, UKF and CKF algorithms and comparison |
| 65-76 | Adaptive UKF with noise estimation |
| 76-83 | Split-merge Gaussian sum UKF |
| 84-99 | H-infinity UKF and smoothing |
| 99-104 | Blended UKF and H-infinity UKF |
| 105-119 | Gaussian particle filter with quasi-random sampling |
| 119-125 | CKF-based Gaussian particle filter |
| 126-143 | Vehicle test setup, tables and main results |
| 144-172 | Heading plots for the test runs and summary |
| 173-175 | Conclusions and future work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
