# Matrix and Robotics on STM32: robot arm math library, SJTU Jiaoloong, season 2023

<!-- source: https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32 -->
<!-- section: embedded/engineer-control -->
<!-- about: C++ matrix and robot arm library for STM32 with kinematics, Jacobian and inverse dynamics, used by SJTU Jiaoloong for its 2023 engineer arm; includes a RoboMaster C board demo. -->

C++ library for robot arm math on STM32: matrix templates over arm_math, DH modeling, kinematics, Jacobian and inverse dynamics. Shanghai Jiao Tong University's Jiaoloong team built its 2023 engineer arm control on it. It is a math layer with a demo, not a full arm controller.

[Repository](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32) · C++ · Jiaoloong (Shanghai Jiao Tong University) · 2023 · license: MIT · last change 2023-09-10 · **[Code tour](../code-tours/sjtu-robomaster-team-matrix-and-robotics-on-stm32.md)**

## What you need

- RoboMaster C board (STM32F407) for the demo
- ARM arm_math library (headers are in `demo/lib/Inc`)
- Keil MDK-ARM, implied by `demo/MDK-ARM/robotics.uvprojx`; version not stated
- STM32CubeMX, only to edit `demo/robotics.ioc`
- MATLAB, only for the comparison scripts in `demo/matlab`

## Build and run

1. The README gives no build steps. From the file list, the demo project to open in Keil is `demo/MDK-ARM/robotics.uvprojx`, for the RoboMaster C board.
2. Read `demo/Src/main.cpp`, which shows modeling, kinematics, dynamics and Jacobian calls for PUMA560, UR and SCARA arms.
3. Compare against the matching MATLAB scripts: `puma560.m`, `ur.m` and `scara.m` in `demo/matlab`.
4. For your own firmware, take the six files in `src/` and provide arm_math in your project.
5. Describe each joint as a `Link` (DH parameters, joint offset and limits, joint type, mass, center of mass, inertia), then combine them in `Serial_Link<_n>`.
6. Call `fkine(q)` for forward kinematics, `jacob(q)` for the Jacobian, `ikine(T, q, tol, max_iter)` for iterative inverse kinematics and `rne(q,qv,qa,he)` for joint torques.

## Where things are

| Path | What is there |
|---|---|
| [`demo/Src/main.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/demo/Src/main.cpp) | Worked examples for PUMA560, UR and SCARA arms |
| [`src/robotics.h`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/src/robotics.h) | Robotics library header; the library covers pose conversions, `DH_t`, `Link` and `Serial_Link<_n>` |
| [`src/robotics.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/src/robotics.cpp) | Robotics library source |
| [`src/matrix.h`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/src/matrix.h) | Matrix library header; templates over arm_math with overloaded operators |
| [`src/matrix.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/src/matrix.cpp) | Matrix library source |
| [`src/utils.h`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/src/utils.h) | Basic math functions used by both libraries |
| [`demo/toolbox/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/main/demo/toolbox) | Copy of the library files used by the demo |
| [`demo/matlab/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/main/demo/matlab) | MATLAB scripts for the same three arms |
| [`demo/MDK-ARM/robotics.uvprojx`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/demo/MDK-ARM/robotics.uvprojx) | Keil project for the demo |
| [`demo/robotics.ioc`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/main/demo/robotics.ioc) | STM32CubeMX pin and clock configuration |

## Good to know

- Reported times for a 6-axis arm: forward kinematics 0.14 ms, Jacobian 0.59 ms, iterative inverse kinematics 3 to 20 ms. The README does not name the chip or clock used.
- The built-in inverse kinematics uses Newton iteration. The authors call it numerically unstable and slow, and advise a closed-form solution. `ikine_analytic(T)` is an empty interface you must fill in for your arm.
- Not included: singularity handling, pose interpolation and trajectory planning. The authors warn that a motor may suddenly spin fast near a singularity.
- The authors stress safety: before moving a real arm, make sure every motor can have its power cut by software or hardware if something goes wrong.
- Matrix multiplication is reported to take about 1.6 times as long as plain array code and about 1/40 as long as Eigen. The authors rejected Eigen on STM32 for its speed and large binary size.
- The interface follows Peter Corke's MATLAB Robotics Toolbox, so its English documentation is a rough usage guide.
- For another arm, replace the DH parameters, joint offsets and limits, masses, centers of mass and inertia tensors.
- The file list has no motor driver, CAN protocol or operator control modules, and no arm CAD. The arm_math binary or source is not listed either, only headers, so you may need to add it before the demo links.
- MIT license. Last change was 2023-09-10, and the authors say they are not trained software engineers and that the code may have rough spots.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
