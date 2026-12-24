# WolfVision: WildWolf RM2021 vision code framework

<!-- source: https://github.com/wildwolf-team/WolfVision -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of wildwolf-team/WolfVision. -->

C++ and CMake vision codebase with separate modules for armor, power rune (buff), angle solving, filtering, ROI, machine learning and recording. Targets Ubuntu 21.04, OpenCV 4.5.3 and MindVision cameras; a setup script is included.

[Repository](https://github.com/wildwolf-team/WolfVision) · C++ · wild wolf (Guangzhou City University of Technology) · 2021 · license: MIT · last change 2021-12-04

## Known problems and fixes

- **MindVision industrial camera only opens with sudo, status value -16** Suggested, not confirmed: the udev rule symlink is broken (shows red in ll /etc/udev/rules.d). Delete 88-mvusb.rules there and rerun the ln -sf line from autoconfig.sh, or copy the file: cp 88-mvusb.rules /etc/udev/rules.d/ ([issue 49](https://github.com/wildwolf-team/WolfVision/issues/49))
- **CMake: target_compile_features The compiler feature "cxx_std_20" is not known to CXX compiler (GNU 7.5.0)** gcc 7.5 lacks C++20 support. Either set CMAKE_CXX_STANDARD 14 and target_compile_features(WolfVision PUBLIC cxx_std_14) in the root CMakeLists.txt, or upgrade gcc to 10 or newer. Suggested, not confirmed. ([issue 4](https://github.com/wildwolf-team/WolfVision/issues/4))
- **CMake 3.20 on Ubuntu 18.04: Could NOT find Threads (missing: Threads_FOUND)** Run sudo apt-get install libpthread-stubs0-dev if it is missing, then add set(CMAKE_THREAD_LIBS_INIT "-lpthread") to CMakeLists.txt. A repository fix for this was later reverted, so you may need to add the line yourself. ([issue 3](https://github.com/wildwolf-team/WolfVision/issues/3))
- **scripts/autoconfig.sh stops: apt-get says a package needs to be reinstalled but its archive cannot be found** Remove the broken package with sudo dpkg --remove --force-remove-reinstreq <package named in the error>. Changing network or downloading again did not help. ([issue 37](https://github.com/wildwolf-team/WolfVision/issues/37))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
