# Cartographer localization simulation for the AI Challenge

<!-- source: https://github.com/xuankuzcr/Cartographer_ICRA -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Known problems and fixes from the issue threads of xuankuzcr/Cartographer_ICRA. -->

ROS Kinetic setup that runs Google Cartographer on a simulated TurtleBot3, with step-by-step install commands and helper scripts. Includes a PDF walking through the Cartographer source code.

[Repository](https://github.com/xuankuzcr/Cartographer_ICRA) · C++ · 2020 · license: not stated · last change 2022-12-15

## Known problems and fixes

- **How do you build cartographer from an IDE when plain catkin_make does not work on the official version?** In the IDE's .json task file, change the build command from catkin_make to catkin_make_isolated. Suggested, not confirmed. ([issue 1](https://github.com/xuankuzcr/Cartographer_ICRA/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
