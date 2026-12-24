# C++ library to control RoboMaster robots over the internal CAN bus

<!-- source: https://github.com/proroklab/robomaster_sdk_can -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of proroklab/robomaster_sdk_can. -->

C++17 SocketCAN library reverse-engineered from S1 CAN traffic. Sends chassis wheel speeds and subscribes to IMU, attitude, encoder, battery and velocity data. Tested on Raspberry Pi with a CAN hat and on Jetson Orin NX.

[Repository](https://github.com/proroklab/robomaster_sdk_can) · C++ · Prorok Lab (University of Cambridge) · license: MIT · last change 2025-09-10

## Known problems and fixes

- **CMakeLists.txt has a read_ctrl target, but read_ctrl.cpp is missing from the repository.** The file was never meant to be in the repo, and the author removed the target from CMakeLists.txt. Pull the latest version, or delete the add_executable(read_ctrl ...) entry in an old copy. ([issue 1](https://github.com/proroklab/robomaster_sdk_can/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
