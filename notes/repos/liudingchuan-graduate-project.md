# Graduate_Project: Webots simulation of a wheel-legged balancing robot with LQR (2023)

<!-- source: https://github.com/LiuDingchuan/Graduate_Project -->
<!-- section: embedded/balance-control -->
<!-- about: Webots 2020a simulation of a wheel-legged balancing robot with C++ LQR control, MATLAB gain scripts and SolidWorks 2022 models, from a 2023 undergraduate thesis. -->

Undergraduate thesis project that turns the balancing infantry control theory published by Harbin Engineering University's RoboMaster team into C++ code and tests it on a simplified wheel-legged robot in Webots. The author reports that the simulation confirmed the theory. It is simulation only.

[Repository](https://github.com/LiuDingchuan/Graduate_Project) · C++ · 2023 · license: not stated · last change 2024-07-25

## What you need

- Webots 2020a (the README says not to use any other version)
- Eigen 3.4.0 (C++ matrix library)
- MATLAB 2022a, plus toolboxes it asks for in error messages (offline LQR tuning)
- SolidWorks 2022 or newer (robot and terrain models)
- Visual Studio 2022 (optional, for debugging the controller)
- VSCode (optional, code editing)

## Build and run

1. Install Webots 2020a and download Eigen 3.4.0.
2. In the Webots install, open `resources/Makefile.include`, find "Linked libraries" and add `INCLUDE = -I"(your Eigen folder)/Eigen"`.
3. Download and unzip the main branch, then open a world from `worlds/`. Start with `test_world.wbt`, the flat ground test.
4. To use the Webots editor, set the robot's controller field to `dynamic_lqr` and compile in Webots. No compile errors means Eigen is set up correctly.
5. To debug in Visual Studio, set the controller field to `extern`, open the `.sln` in `controllers/Dynamics_LQR_onVS`, start the program first, then start the simulation.
6. Drive with the keyboard: up/down arrows move forward/back, left/right arrows turn counterclockwise/clockwise, W/S raise/lower the body, A/D lean left/right.
7. To retune, edit the Q and R matrices at the end of `model_LQR.m`, then run `count_coeff.m` in MATLAB.
8. Open `K_lib` in the MATLAB workspace and copy its 12 x 20 table into `K_coeff` in `MyRobot.cpp`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LiuDingchuan/Graduate_Project/blob/main/README.md) | Software versions, Eigen and editor setup, key bindings, tuning steps (Chinese) |
| [`worlds/`](https://github.com/LiuDingchuan/Graduate_Project/tree/main/worlds) | Webots worlds: `test_world.wbt` (flat), one with straight and curved slopes, one with wide slopes that both legs can cross |
| [`controllers/`](https://github.com/LiuDingchuan/Graduate_Project/tree/main/controllers) | C++ robot controllers, including the Visual Studio version |
| `controllers/Dynamics_LQR_onVS` | Visual Studio solution for running and debugging the controller outside Webots |

## Good to know

- Four top-level folders have Chinese in their names: the MATLAB offline LQR tuning folder (starts with `lqr_matlab`, holds `model_LQR.m` and `count_coeff.m`), the SolidWorks 2022 models (name ends in `SW2022`), the result images and the test videos.
- LQR gains are computed and fitted offline in MATLAB, then pasted into the C++ code by hand. Any change to Q or R means repeating that copy step.
- The README gives no measured results, robot dimensions, masses or motor data. Look in the result image and video folders for test outcomes.
- The README describes no real robot, main controller firmware or motor drivers, so running this on hardware would need separate embedded control work.
- The README does not explain how to adapt the model to another robot. Expect to update the robot model and the MATLAB dynamics, then recompute the gains.
- The theory comes from an article by the Harbin Engineering University team, linked in the README: https://zhuanlan.zhihu.com/p/563048952. Read it alongside the code.
- The VSCode include paths shown in the README are the author's own `E:` drive paths. Replace them in `c_cpp_properties.json` with your Webots and Eigen locations.
- No license is stated, so reuse terms are unclear. Ask the author before copying code or models.
- Last change was 2024-07-25. The README links a CSDN guide for Eigen setup that needs a CSDN membership, but it summarizes the steps itself. It also links a Zhihu guide for Visual Studio debugging.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
