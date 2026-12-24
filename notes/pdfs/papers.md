<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Research papers: notes on documents

[Home](../../README.md) › [English notes on Chinese documents](README.md)

## Control and dynamics

- [Brushless DC motor speed control with an AT89C51 and variable-integral PID (Hebei UT, 2007)](papers/brushless-dc-motor-speed-control-with-an-at89c51-and-variable-integral.md): Four-page 2007 paper on brushless motor speed control with an 8051-type chip, useful mainly for its simple variable-integral PID method against windup.
- [Double-loop PID control for a quadcopter (Guangxi Univ. of Science and Technology, 2014)](papers/double-loop-pid-control-for-a-quadcopter-guangxi-univ-of-science-and-t.md): Short 2014 paper on angle/rate and height/acceleration cascaded PID for a quadcopter, with attitude estimation, throttle correction and a roll test.
- [Four-Mecanum-Wheel Chassis: Motion Analysis and Best Wheel Layout (journal paper, 2009)](papers/four-mecanum-wheel-chassis-motion-analysis-and-best-wheel-layout-journ.md): 2009 journal paper that derives four-mecanum-wheel kinematics and shows which of six wheel layouts gives full omnidirectional motion.
- [Fuzzy PID control of a mecanum electric chassis (journal paper, 2014)](papers/fuzzy-pid-control-of-a-mecanum-electric-chassis-journal-paper-2014.md): Journal paper that adds a chassis-level fuzzy PID loop to a mecanum vehicle to stop drift, with test numbers against wheel-only PI control.
- [General kinematics model for mecanum wheel systems on uneven floors (2009 journal paper)](papers/general-kinematics-model-for-mecanum-wheel-systems-on-uneven-floors-20.md): 2009 theory paper that extends mecanum wheel kinematics from flat floors to steps, bumps and ramp edges with a six-dimensional model.
- [Kinematics Analysis of a Mecanum Four-Wheel Mobile System (Hangzhou Normal University)](papers/kinematics-analysis-of-a-mecanum-four-wheel-mobile-system-hangzhou-nor.md): Short paper deriving forward and inverse kinematics equations for a four-wheel mecanum chassis with 45-degree rollers.
- [Square Root Cubature Kalman Filter (Harbin Engineering University journal paper, 2012)](papers/square-root-cubature-kalman-filter-harbin-engineering-university-journ.md): 2012 paper giving a 13-step square-root cubature Kalman filter, with simulated accuracy and run time compared with EKF and CKF.
- [Vision-Based Fuzzy PID Control for a Line-Following Smart Car (2008 journal paper)](papers/vision-based-fuzzy-pid-control-for-a-line-following-smart-car-2008-jou.md): Short 2008 paper on using fuzzy rules to retune PID gains online for a camera-guided line-following car, with gains, rule table and speed test results.
- [Vision-Based Fuzzy PID Control for a Line-Following Smart Car (journal paper, 2008)](papers/vision-based-fuzzy-pid-control-for-a-line-following-smart-car-journal.md): Short 2008 paper on retuning PID gains online with fuzzy rules for a camera-guided car, with gains, rule design and speed test results.

## Mechanical and electrical

- [Motion Analysis and Simulation of a Mecanum Omnidirectional Platform (2013 journal paper)](papers/motion-analysis-and-simulation-of-a-mecanum-omnidirectional-platform-2.md): Short 2013 paper deriving mecanum wheel speed equations and roller dimensions, with an ADAMS check of strafing bounce and spin-in-place drift.

## Navigation and planning

- [Low-Cost MEMS IMU Dead Reckoning for Cars, Tsinghua University journal paper (Dec 2014)](papers/low-cost-mems-imu-dead-reckoning-for-cars-tsinghua-university-journal.md): Tsinghua paper on a Kalman filter that cuts MPU6050 dead-reckoning error on a car from 75.27% to 3.86% over 200 s without GPS.

## Vision and aiming

- [Distance Measurement with Binocular Stereo Vision (Changchun Univ. of Sci. and Tech. thesis)](papers/distance-measurement-with-binocular-stereo-vision-changchun-univ-of-sc.md): Master's thesis on two-camera distance measurement: disparity formula, edge detection, a two-stage stereo matcher and error sources. Mostly theory, with sample images but no ranging accuracy results.
- [Fast Object-Point Triangulation for Binocular Stereo Vision (HUST journal paper, 2009)](papers/fast-object-point-triangulation-for-binocular-stereo-vision-hust-journ.md): 2009 HUST paper giving an inversion-free formula for locating a 3D point from two camera views, with simulated comparisons against two least squares methods.
- [IEPnP: iterative camera pose estimation based on EPnP (Acta Optica Sinica, April 2018)](papers/iepnp-iterative-camera-pose-estimation-based-on-epnp-acta-optica-sinic.md): Chinese journal paper on IEPnP, an iterative version of EPnP that gives steadier camera pose estimates when image points are noisy.
- [Journal paper: EKF tracking with a Singer maneuver model in mixed coordinates (2017)](papers/journal-paper-ekf-tracking-with-a-singer-maneuver-model-in-mixed-coord.md): 2017 aerospace paper on EKF tracking with a Singer maneuver model; background reading for auto-aim target tracking, not RoboMaster-specific.
- [Moving Object Tracking with OpenCV (CAMSHIFT), 2008 journal paper from a RoboMaster vision pack](papers/moving-object-tracking-with-opencv-camshift-2008-journal-paper-from-a.md): Short 2008 paper explaining CAMSHIFT color-histogram tracking and its OpenCV call; useful as background theory, with outdated code and no measured results.
- [PhD thesis: moving-target tracking from a drone and vision-aided drone landing (NUDT, 2008)](papers/phd-thesis-moving-target-tracking-from-a-drone-and-vision-aided-drone.md): 2008 Chinese PhD thesis on tracking moving targets from a drone, removing camera motion, detecting small lights and guiding landing with two ground cameras.
- [Vehicle Shadow Detection in Video Images: Master's Thesis, Ocean University of China, 2007](papers/vehicle-shadow-detection-in-video-images-master-s-thesis-ocean-univers.md): 2007 Chinese master's thesis on removing vehicle shadows from fixed-camera video with background subtraction and an HSV brightness test; general vision reading, not RoboMaster-specific.
