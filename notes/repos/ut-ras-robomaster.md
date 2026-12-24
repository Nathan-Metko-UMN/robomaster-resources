# UT Austin Stampede robot firmware built on Taproot

<!-- source: https://github.com/ut-ras/robomaster -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of ut-ras/robomaster. -->

C++ STM32 firmware using Taproot and modm, with a dev container setup. The wiki has pages on building and flashing, code structure, a custom HUD, new members and an onboarding project.

[Repository](https://github.com/ut-ras/robomaster) · C++ · Stampede (University of Texas at Austin) · license: GPL-3.0 · last change 2026-11-16

## Known problems and fixes

- **Robot cannot fire at level one because the barrel heat buffer is too high** Suggested, not confirmed (issue open): lower the buffer, or disable it at low levels and show a HUD warning so drivers watch heat. A lower buffer is safe only if the firing mechanism stops exactly when told. ([issue 135](https://github.com/ut-ras/robomaster/issues/135))
- **Firmware sometimes hangs on AS5600 I2C after flashing the Dev Board, until the robot is restarted** Suggested, not confirmed (issue open): add stricter checks on AS5600 driver setup and timing. A reply says RHIT had similar I2C trouble in 2025 and points to the modm I2c docs: docs.modm.io/develop/api/stm32f469zit6/structmodm_1_1I2c.html ([issue 155](https://github.com/ut-ras/robomaster/issues/155))
- **Default ARUW Dockerfile from the Taproot template almost works as a dev container but gives compile errors** Its GCC is too old; the reply says it should be 10.3. Code files were also owned by root (maybe a VS Code quirk). Cloning directly from GitHub gave trouble, so they cloned by hand, then opened the repo in the container. They advised making your own Dockerfile. ([issue 90](https://github.com/ut-ras/robomaster/issues/90))
- **Build files in ut-robomaster/build are tracked by git despite .gitignore** The ignore entry lacked a slash after the folder name. Correct it, run `git rm -r --cached . && git add .`, then commit. Do not ignore .vscode, which holds tasks and build targets. Do this before `lbuild build`. Fixed by #34. ([issue 33](https://github.com/ut-ras/robomaster/issues/33))
- **Is a modified Taproot still needed for GM6020 current control?** No. Taproot added GM6020 current control itself, so the team planned to drop its modified copy. A reply says this was fixed during competition. ([issue 162](https://github.com/ut-ras/robomaster/issues/162))
- **How to get an absolute yaw angle when the yaw motor is an M3508?** Set the starting yaw from the AS5600 encoder, then track changes with the M3508 encoder. Reported as done but still needing test and merge at the time. ([issue 140](https://github.com/ut-ras/robomaster/issues/140))
- **How to start and stop a Sentry that has no controller?** Use a firmware kill switch that stops the robot whenever the Ref System game state says no match is in progress. Reply says it was implemented "(maybe)" in #146, so check it before relying on it. ([issue 105](https://github.com/ut-ras/robomaster/issues/105))
- **How to set up unit tests for Taproot-based robot firmware?** Advice in a reply (issue open): use dependency injection instead of making test classes a "friend class"; it also makes motor swaps easier. Examples: the test folder of taproot-template-project, and fang-mcb-project/test in github.com/Fang-Robotics-ACC/fang-robotics-mcb. ([issue 94](https://github.com/ut-ras/robomaster/issues/94))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
