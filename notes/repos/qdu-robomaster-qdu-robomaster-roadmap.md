# Public task board for Qingdao University's robot firmware

<!-- source: https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap -->
<!-- section: team-admin/project-management -->
<!-- about: Known problems and fixes from the issue threads of QDU-Robomaster/QDU-Robomaster-Roadmap. -->

59 GitHub issues from January to March 2026 on launcher, chassis, gimbal, referee and supercap code. One code review is split into small tasks with owners, source lines and acceptance checks. The code itself is in the team's other repos.

[Repository](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap) · WEILAI (Qingdao University) · 2026 · license: not stated · last change 2026-01-18

## Known problems and fixes

- **Control loops have a fixed 2 ms period, and SleepUntil runs catch-up cycles after scheduling jitter, which distorts dt.** Still open. Launcher dev swapped SleepUntil for Sleep(2), which the team calls a patch, not a fix. Gimbal, Wheelleg and AtomImuCan also have fixed 2 ms periods. Plan: make the period a constructor or config parameter and fix SleepUntil in LibXR. ([issue 56](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap/issues/56))
- **RMMotor sends nothing on a third CAN bus: PackAndSend returns at once when can_index_ >= 2.** The driver was written for two CAN buses only (RMMotor.hpp L318-L320). This was merged into issue 59, closed 2026-03-29 with the statement that the fixes are in the code. Check your RMMotor version before using a third bus. ([issue 68](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap/issues/68))
- **Which values in the shared modules were hard-coded for one specific robot?** Wheel and motor counts, steering zero points (Helm.hpp), torque and max speed limits, DR16 stick and mouse scales, and the two-CAN assumption. Closed 2026-03-29 as handled in code. On older versions, check these before reusing a module. ([issue 59](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap/issues/59))
- **Build failed after switching Launcher, Chassis, SuperPower and PowerControl to their dev branches (2026-03-24).** No longer occurs. On 2026-03-29 bsp-dev-c master, bsp-dev-c dev, and dev with those four modules on dev all generated and built with User/RobotConfig/sentry.yaml. Issue 59 blames fixed power macros in Helm/Omni, since removed. ([issue 52](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap/issues/52))
- **InfantryLauncher takes four friction wheels and four PID sets. Are all of them used?** No. At review time only the first two were used; pid_param_fric_2, pid_param_fric_3 and the rear wheel parameters had no effect. Merged into issue 59 (closed), which planned to make the wheel count a template parameter. ([issue 54](https://github.com/QDU-Robomaster/QDU-Robomaster-Roadmap/issues/54))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
