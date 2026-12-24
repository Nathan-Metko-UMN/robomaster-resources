# jRMCS: JGROBO's fork of the RMCS ROS 2 robot control system

<!-- source: https://github.com/JinGangRobo/jRMCS -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of JinGangRobo/jRMCS. -->

Team fork of Alliance-Algorithm's RMCS, a ROS 2 control system in C++. Roughly tracks upstream but is not fully compatible. Has its own Docker images and docs for cross-compiling and remote deployment. Default branch is main-jrmcs.

[Repository](https://github.com/JinGangRobo/jRMCS) · C++ · JGROBO · license: not stated · last change 2026-12-22

## Known problems and fixes

- **How does the jRMCS coordinate frame tree (fast_tf) differ from the standard ROS TF?** From the posted guide: each frame is a C++ type (Link) and each parent-child relation a Joint<Child> specialization. Misspelled frames, missing paths or loops fail at compile time, with no string lookups at runtime. Strings appear only when broadcasting to /tf. Read values with lookup_transform or cast. ([issue 1](https://github.com/JinGangRobo/jRMCS/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
