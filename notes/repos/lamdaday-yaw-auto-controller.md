# YAW_Auto_Controller: LQR + ESO gimbal yaw controller for Tongji auto-aim (2026)

<!-- source: https://github.com/LamdaDay/YAW_Auto_Controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C torque controller for the gimbal yaw axis using LQR, feedforward and an ESO, for use with Tongji auto-aim, with a MATLAB tuning script; used on a 2026 infantry. -->

C torque controller for the gimbal yaw axis, meant to be paired with Tongji University's auto-aim. It combines LQR feedback, feedforward and an extended state observer (ESO). The author, a final-year student whose team is not named, ran it on an infantry in 2026 matches. It is one controller module, not full robot firmware.

[Repository](https://github.com/LamdaDay/YAW_Auto_Controller) · C · 2026 · license: not stated · last change 2026-07-06 · **[Code tour](../code-tours/lamdaday-yaw-auto-controller.md)**

## What you need

- Tongji University auto-aim, the vision system this controller is designed to work with
- A yaw motor that accepts torque commands
- MATLAB, for the tuning script `yaw_auto_lqr_tune.m`
- Your own embedded control project to host the C module

## Build and run

1. Identify the yaw axis model (inertia J, viscous damping B) from the commanded torque. The author says delay can then be ignored, and that the resulting values are not the true physical ones.
2. Use the MATLAB script `yaw_auto_lqr_tune.m` for LQR tuning with the identified model.
3. Add `yaw_auto_lqr_eso_controller.c` and `yaw_auto_lqr_eso_controller.h` to your embedded project.
4. Follow `yaw_auto_lqr_eso_controller_usage.md` to connect and configure the controller.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/main/README.md) | Match background, ideas for further work and a note on model identification (Chinese) |
| [`yaw_auto_lqr_eso_controller_usage.md`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/main/yaw_auto_lqr_eso_controller_usage.md) | Usage guide for the controller |
| [`yaw_auto_lqr_eso_controller.h`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/main/yaw_auto_lqr_eso_controller.h) | Controller header |
| [`yaw_auto_lqr_eso_controller.c`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/main/yaw_auto_lqr_eso_controller.c) | Controller source |
| [`yaw_auto_lqr_tune.m`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/main/yaw_auto_lqr_tune.m) | MATLAB tuning script |
| PDF in the top folder (Chinese file name) | Design document on an optimal controller for a single-axis gimbal |
| Results folder (Chinese name) | Result images, judging by the folder name; contents not listed |

## Good to know

- The README gives no tracking error, bandwidth or hit rate. The author reports good results in matches where the robot was working properly, including an MVP in the third game after being 0-2 down, right after a repair.
- The author says the controller did not reach its full expected effect in competition: the infantry had under 20 days of preparation, shared with hardware and mechanical repairs.
- The test gimbal had very high inertia, which the author says exceeds that of many teams' hero gimbals. Identify J and B again and retune for your robot.
- The controller mainly targets yaw. The author expects the method to extend to pitch once good gravity compensation exists, by a locally linearized model or a neural network. Neither is described as done.
- The author suggests adding a gravity term to the yaw model if the yaw motor is not mounted level or the robot must aim on a slope. This is listed as future work.
- J and B change with pitch angle. The author proposes a parameter table interpolated or switched by pitch, but notes it may matter little with a light gimbal or good ESO compensation.
- The README does not state the main controller, yaw motor model, control rate, toolchain or build steps. Check the usage guide and source for these.
- No license is stated, so ask the author before reusing the code. The README gives a QQ contact for technical questions.
- The author has left school and says some optimization work is unfinished. The last change was on 2026-07-06.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
