# Unofficial Python library for Tello EDU and RoboMaster TT drones

<!-- source: https://github.com/ErnGusMik/python-tello -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of ErnGusMik/python-tello. -->

Beginner-oriented Python 3.6+ library for flying the Tello EDU and RoboMaster Tello Talent, with SDK 3.0 support. Installs with pip as tello-sdk; function docs are in the GitHub wiki. Version 2.4.2, last push May 2023.

[Repository](https://github.com/ErnGusMik/python-tello) · Python · license: MIT · last change 2023-05-22

## Known problems and fixes

- **How to read the number of the detected mission pad; the library has no function for it** Send the command mid?, which the user found missing from the SDK doc. It worked for them through another Tello library; here the owner suggests tello.run('mid?'), untested. The Tello state also holds the pad ID but needs a UDP server on a separate port. ([issue 20](https://github.com/ErnGusMik/python-tello/issues/20))
- **Tello Talent or upgrade kit: LED panel mostly works, but takeoff fails with command timed out** Owner could not reproduce it with the kit. Advice: initialize SDK mode, check the battery, recalibrate in the Tello app, let a hot drone cool, and fly over a floor with visible pattern. Suggested, not confirmed. ([issue 18](https://github.com/ErnGusMik/python-tello/issues/18))
- **Does the library support video streaming?** No. In 2023 the owner said it would not be added in the near future and advised making a fork to add it. ([issue 19](https://github.com/ErnGusMik/python-tello/issues/19))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
