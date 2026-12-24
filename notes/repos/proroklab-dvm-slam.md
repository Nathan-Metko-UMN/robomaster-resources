# DVM-SLAM: decentralized monocular SLAM for multiple robots

<!-- source: https://github.com/proroklab/DVM-SLAM -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Known problems and fixes from the issue threads of proroklab/DVM-SLAM. -->

Robots with one camera each build a shared map and locate each other with no central server. Tested on two Cambridge RoboMaster robots: 7.4 cm RMS error over 50 m and no collisions in four trials. Includes a Jetson Dockerfile.

[Repository](https://github.com/proroklab/DVM-SLAM) · Jupyter Notebook · Prorok Lab (University of Cambridge) · 2025 · license: GPL-3.0 · last change 2025-03-07

## Known problems and fixes

- **ros_mono keeps printing 'attempting to find map scale' and the Pangolin windows stay blank** One user got it partly working by removing the simulator loop and feeding RealSense camera images to the ros_mono package; ORB features and some tracking then appeared. They suspect the simulator images. Pangolin display can be slow. No author reply. ([issue 1](https://github.com/proroklab/DVM-SLAM/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
