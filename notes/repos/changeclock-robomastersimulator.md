# RobomasterSimulator: open-source Unity match simulator for RMUC

<!-- source: https://github.com/ChangeClock/RobomasterSimulator -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of ChangeClock/RobomasterSimulator. -->

Multiplayer match simulator with ore exchange, buffs, power use, mecanum, omni and steering wheels, and a camera stream for ROS. README lists RMUC 2023 rules at 95%, 2024 at 80% and 2025 in progress. Needs Unity 6000.0.26f1.

[Repository](https://github.com/ChangeClock/RobomasterSimulator) · C# · ARTINX (Southern University of Science and Technology) · 2023 · license: MIT · last change 2024-11-27

## Known problems and fixes

- **Crashing into a wall or landing after flying causes huge HP loss (armor too sensitive).** Fixed in PR #41. ([issue 11](https://github.com/ChangeClock/RobomasterSimulator/issues/11))
- **Available ammo count is randomly wrong when a game starts; sentry initial ammo is unset.** Partly fixed in PR #40. A suspected memory leak was still being investigated, so the random ammo error may persist. ([issue 24](https://github.com/ChangeClock/RobomasterSimulator/issues/24))
- **Robot armor model displaces or separates from the chassis on impact (ammo hit, wall crash).** Known limitation: armor is attached by a fixed joint, which the physics engine does not hold perfectly rigid. Merging armor into the chassis would fix it but breaks the design where armor handles its own collision. No fix yet. ([issue 32](https://github.com/ChangeClock/RobomasterSimulator/issues/32))
- **HP remote exchange does not cost any coins.** Working as designed: before the game starts the cost is calculated as 0. Also noted the 2024 season rule allows unlimited HP remote exchanges. ([issue 17](https://github.com/ChangeClock/RobomasterSimulator/issues/17))
- **Sentry and other robots randomly flip upside down and cannot right themselves, even after Ready.** Owner suspects the auto-aim rotating the gimbal too heavily is flipping the robot. Suggested, not confirmed. ([issue 20](https://github.com/ChangeClock/RobomasterSimulator/issues/20))
- **R2 elevated ground is missing its side protection and the terrain is wrong.** Owner tried a fixed model but the floor still had large distance error. Waiting on the official model release. Not resolved. ([issue 28](https://github.com/ChangeClock/RobomasterSimulator/issues/28))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
