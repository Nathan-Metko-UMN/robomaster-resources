# NUAA ROS exercise for recruits: client registration and dynamic topic subscription

<!-- source: https://github.com/nuaa-rm/ros_learn -->
<!-- section: learning/robotics-courses -->
<!-- about: Known problems and fixes from the issue threads of nuaa-rm/ros_learn. -->

Short ROS task in C++. Clients publish the time every second and register through a service; the server subscribes to each client's topic, prints its messages and drops the subscriber when the client signs off.

[Repository](https://github.com/nuaa-rm/ros_learn) · C++ · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · license: not stated · last change 2023-09-05

## Known problems and fixes

- **Exercise server can only communicate with one client** From a review of one recruit's server code: keep the subscribers in an array, otherwise several clients cannot be served. Make them global and assign them inside the registration callback, and print the output in the callback too. ([issue 12](https://github.com/nuaa-rm/ros_learn/issues/12))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
