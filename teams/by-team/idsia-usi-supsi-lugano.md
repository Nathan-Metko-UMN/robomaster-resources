<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# IDSIA (USI-SUPSI, Lugano)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 5 links · Switzerland

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Hazards&Robots: 324,000 S1 camera frames for spotting unusual scenes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10294035/) `EN` | dataset | 324,408 labeled RGB frames and feature vectors from an S1 driven through university corridors, with 20 types of anomaly such as people and objects on the floor. Related papers give autoencoder and Real-NVP detection baselines. | IDSIA (USI-SUPSI, Lugano) · 2023 · CC BY 4.0 (article) | [Dataset download (Zenodo)](https://zenodo.org/record/7859211) · [Code and links to all dataset versions](https://github.com/idsia-robotics/hazard-detection) · [Publisher page (DOI)](https://doi.org/10.1016/j.dib.2023.109264) · [First dataset and benchmark paper](https://arxiv.org/abs/2110.14706) · [Outlier exposure paper](https://arxiv.org/abs/2209.09786) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Collaborative Monte Carlo localization for teams of robots (IROS 2024)](https://github.com/idsia-robotics/Collaborative-Monte-Carlo-Localization) `EN` | code | C++ and ROS 2 code where robots that see each other share compressed particle sets to fix their position on a map with less bandwidth. Tested in simulation and on RoboMaster robots with a 2D LiDAR; baseline methods are included. | IDSIA (USI-SUPSI, Lugano) · 2024 · MIT | [Repo notes: robomaster_ros](../../notes/repos/jeguzzi-robomaster-ros.md) · [Repo notes: robomaster_sim](../../notes/repos/jeguzzi-robomaster-sim.md) · [Code tour: robomaster_ros](../../notes/code-tours/jeguzzi-robomaster-ros.md) · [Code tour: robomaster_sim](../../notes/code-tours/jeguzzi-robomaster-sim.md) · [Paper](https://arxiv.org/abs/2404.02010) · [Demo video](https://www.youtube.com/watch?v=dgssNAHPvvM) · [RoboMaster ROS driver used](https://github.com/jeguzzi/robomaster_ros) · [RoboMaster simulator used](https://github.com/jeguzzi/robomaster_sim) |

## Research papers

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Learning a robot's pose in camera images from its LED states (IROS 2024)](https://arxiv.org/abs/2407.10661) `EN` | paper | Two wheeled robots drive at random, toggle their LEDs and share the states by radio. Predicting LED states teaches a network to find the other robot in the image; a few pose labels then improve 6D pose estimates. IROS 2024. | IDSIA (USI-SUPSI, Lugano) · 2024 | [Code](https://github.com/idsia-robotics/ssl-pretext-multi-led) · [Heading estimation paper](https://arxiv.org/abs/2410.04536) · [Label-free pose paper (2025)](https://arxiv.org/abs/2509.10405) · [Training dataset](https://drive.switch.ch/index.php/s/Ck05KNJcblCUaXd) · [Validation dataset](https://drive.switch.ch/index.php/s/i7fUIk1mhIIHpbs) · [Testing dataset](https://drive.switch.ch/index.php/s/wSUQrmhJZWoJC4F) |

## RoboMaster S1 and EP

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Passive, reactive or proactive robot helper: 18-person study with RoboMaster EP](https://arxiv.org/abs/2605.13380) `EN` | paper | 18 people build a seven-layer block tower from memory while an EP Core stays out, helps on request, or offers bricks and flags errors. The robot made the task slower, yet 67% preferred the proactive mode and 78% found it the most useful. | IDSIA (USI-SUPSI, Lugano) · 2026 · CC BY-NC-ND | [Paper PDF](https://arxiv.org/pdf/2605.13380) |
| [Sound cues that tell people what a robot is thinking (RoboMaster EP)](https://arxiv.org/abs/2411.09299) `EN` | paper | Turns a RoboMaster EP's belief about nearby people into sound from an added speaker. Tested with 26 people online and 10 in person: the cues helped people understand the robot, but the sounds were found unpleasant. | IDSIA (USI-SUPSI, Lugano) · 2024 | [Paper PDF](https://arxiv.org/pdf/2411.09299) |
