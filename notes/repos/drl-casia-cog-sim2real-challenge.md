# 2022 IEEE CoG RoboMaster Sim2Real Challenge: simulator API and rules

<!-- source: https://github.com/DRL-CASIA/COG-sim2real-challenge -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Known problems and fixes from the issue threads of DRL-CASIA/COG-sim2real-challenge. -->

Contest kit from the CASIA DRL team: Python environment API, agent template, submission test and conda files for Windows and Linux. Simulator builds are under the repo tags. The English rulebook (v1.4) is older than the Chinese one (v2.0).

[Repository](https://github.com/DRL-CASIA/COG-sim2real-challenge) · Python · DRL (Institute of Automation, Chinese Academy of Sciences) · 2022 · license: not stated · last change 2022-07-14

## Known problems and fixes

- **api_test.py fails with an index out of range in reset() on CogEnvDecoder 0.1.29, while 0.1.0 works** The old RealGame.exe does not match the newer decoder: reset() returns a list of length 1, so reading the robot position fails. Downloading the new RealGame.exe fixed it. ([issue 2](https://github.com/DRL-CASIA/COG-sim2real-challenge/issues/2))
- **pip conflict: gym-unity 0.28.0 requires gym==0.20.0, but you have gym 0.23.1** Authors updated the package and advise uninstalling gym, then reinstalling. Another reply uses a requirements.txt with gym, gym-unity and pettingzoo unpinned, mlagents-envs==0.28.0, numpy==1.21.2, protobuf==3.20.0, cogenvdecoder==0.1.0. Suggested, not confirmed. ([issue 1](https://github.com/DRL-CASIA/COG-sim2real-challenge/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
