# Hogwarts: web GUI for remote operation of a RoboMaster EP over ROS 2

<!-- source: https://github.com/frovaaa/hogwarts -->
<!-- section: s1-ep/projects -->
<!-- about: Known problems and fixes from the issue threads of frovaaa/hogwarts. -->

Next.js web interface plus ROS 2 nodes to operate a RoboMaster EP remotely: navigation, arm poses and a panic stop, with commands for gripper and sounds. Has CoppeliaSim and OptiTrack startup notes. The README is mostly a list of run commands.

[Repository](https://github.com/frovaaa/hogwarts) · Jupyter Notebook · Università della Svizzera italiana · 2026 · license: not stated · last change 2026-01-02

## Known problems and fixes

- **Is OptiTrack better than odometry alone for tracking the robot in long experiments?** Not for the owner: OptiTrack was hard to implement and gave no better precision than odometry alone, which they put down to their own likely bad implementation. ([issue 4](https://github.com/frovaaa/hogwarts/issues/4))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
