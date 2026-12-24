# Xi'an Jiaotong University Duxing team: RMUA 2021 AI Challenge technical proposal

<!-- source: https://github.com/DoongLi/Robomaster-skyteam -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Xi'an Jiaotong University's RMUA 2021 proposal covering detection, localization, path planning, decision making, gimbal control and sensor choices. -->

Technical proposal by the Duxing team of Xi'an Jiaotong University for the RMUA 2021 AI Challenge, dated December 2020. It covers the full autonomy stack for two robots and two fixed sentry-post cameras. It is a plan and reports no measured results; page 1 links a video of the sensor layout and some detection results.

[Chinese PDF](https://raw.githubusercontent.com/DoongLi/Robomaster-skyteam/main/ICRA/ICAR%E5%85%B6%E4%BB%96%E5%AD%A6%E6%A0%A1%E8%B5%84%E6%96%99/%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6%20%E7%AC%83%E8%A1%8C%E6%88%98%E9%98%9F%20%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9B%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Repo](https://github.com/DoongLi/Robomaster-skyteam) · 11 pages · Duxing, Xi'an Jiaotong University · 2021

## Key points

- Detection: the sentry-post cameras run YOLOv5-l with 6 classes. The robots run a pruned YOLOv5-m (Taylor-expansion filter ranking) with 34 classes, which encode 8 viewing angles per robot so the shooter can choose the armor plate that takes the most damage.
- Dataset: they mixed in robots from many teams and some real match lighting, so the detector does not overfit to their own robot's look.
- Sentry-post localization: camera pose comes from the arena's visual tags with EPnP, then reprojection-error refinement. A target is placed by intersecting the camera ray with the known armor plate height.
- Two-camera fusion: near either post they trust the closer camera. In mid-field they blend both position estimates with distance-based weights.
- Tracking: KCF with HOG features is paired with a Kalman filter. An LSTM reads the relative positions of robot and armor boxes to label motion as normal driving, spinning in place or swaying in place.
- Robot localization: a modified AMCL updates each particle with the lidar and tag measurements before computing weights, an idea taken from FastSLAM 2. Onboard camera sightings of obstacle tags correct the lidar pose.
- Planning: a layered costmap includes a prediction layer for moving robots. Lazy Theta* finds the global path, GRIPS smooths it, and TEB (solved with g2o) sends velocity commands to the STM32.
- Decisions: a behavior tree picks among patrol, attack, defense and support. At some branches a DQN takes over, with its action choice biased by prior rules to cut random exploration. Chase and evade are trained against each other in simulation with TD3.
- Gimbal: PID with a first-order lag on the derivative term. Pitch compensation iterates a trajectory model with gravity and horizontal air drag, starting from the drag-free solution, until the height error is within tolerance.
- Hardware: RPLIDAR A2 (16 m) mounted upside down under the chassis so the gimbal does not block it, Livox Mid-70 (90 m), Daheng MER-239-168U3C camera (1920x1200, 168 fps), RealSense D435i for targets within 3 m, and DJI Manifold 2-G.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Embedded structure and sensor time synchronization |
| 2-3 | Detection networks, classes and dataset |
| 3-5 | Sentry-post camera calibration, target localization, tracking and motion-state analysis |
| 5-6 | Improved AMCL, tag fusion and nonlinear filter equations |
| 6-7 | Costmap layers, Lazy Theta*, GRIPS and TEB planning |
| 8-9 | Behavior tree, DQN with prior knowledge, TD3 chase and evade training |
| 9-10 | Gimbal PID, trajectory model and pitch compensation |
| 10-11 | Wi-Fi link between sentry posts and robots |
| 11 | Lidar-camera target extension and equipment table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
