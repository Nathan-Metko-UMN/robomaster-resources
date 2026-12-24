# StationLinearPath: vision-guided ore exchange solver, South China Tiger engineer, 2023

<!-- source: https://github.com/Alen-Zeng/StationLinearPath -->
<!-- section: embedded/engineer-control -->
<!-- about: C++ solver that turns the exchange station pose from vision into joint targets with limit checks for South China Tiger's 2023 engineer arm. -->

A C++ class from South China University of Technology's South China Tiger team that converts the exchange station pose seen by vision into joint targets for their 2023 engineer robot's arm, with inverse kinematics and joint limit checks. It is one module, not full robot firmware.

[Repository](https://github.com/Alen-Zeng/StationLinearPath) · C++ · SouthChinaTiger (South China University of Technology) · 2023 · license: Custom: technical exchange only, no commercial use without the author's permission · last change 2023-09-09

## What you need

- C library `math.h`
- Standard header `stdint.h`
- A vision system that sends the exchange station pose as a quaternion plus x, y, z position
- An arm with lift, extend, translate, yaw, pitch and roll joints; default geometry is the team's 2023 engineer

## Build and run

1. Add `StationLinearPath.cpp` and `StationLinearPath.h` to your own embedded control project.
2. Set up the robot frame: origin on the ground below the gimbal, x along the suction cup direction, z up.
3. Fill the `SLPConstantStructdef` structure with your arm's constants and pass it in at initialization. The code comments explain each parameter.
4. In a loop, call `recVisionTarget` with the vision data, then `Calculate`.
5. Check the `Calculate` result: 0 = failed, 1 = path found, 2 = marginal exchange warning, 3 = only the arm attitude is usable.
6. Read targets with `getAttitudeTrac`, `getGoalxyzTrac` (point in front of the station) and `getStationxyzTrac` (station front face), then send them to your joint controllers.
7. For manual fine adjustment, use `getForWardIncxyzTrac` (approach point to station), `getUpIncxyzTrac` and `getRightIncxyzTrac` (joint change for 1 m of travel). Scale them down to small steps.

## Where things are

| Path | What is there |
|---|---|
| [`StationLinearPath.h`](https://github.com/Alen-Zeng/StationLinearPath/blob/master/StationLinearPath.h) | Header for the solver class `SLPClassdef` |
| [`StationLinearPath.cpp`](https://github.com/Alen-Zeng/StationLinearPath/blob/master/StationLinearPath.cpp) | Solver source: frame transforms, inverse kinematics, limit checks |
| [`readme.md`](https://github.com/Alen-Zeng/StationLinearPath/blob/master/readme.md) | Chinese explanation with matrices, code excerpts and an example of operator key handling; the authors suggest Typora to render the formulas |
| [`StationLinearPath(SLP).code-workspace`](https://github.com/Alen-Zeng/StationLinearPath/blob/master/StationLinearPath%28SLP%29.code-workspace) | VS Code workspace file |

## Good to know

- The team chose vision over a custom controller because manual exchange time depends on the operator, while automatic exchange depends only on hardware and algorithm stability.
- The approach point sits 20 cm (one ore length) in front of the station's front face. The distance is adjustable, and the authors suggest leaving extra margin.
- If the station point is out of joint range, the solver tests a warning point instead. The approach point must also be in range. Otherwise it offers attitude alignment only, if the angles are reachable, and the operator finishes the move.
- In the README example, key V moves the ore to the approach point (or only aligns attitude on result 3), then key C pushes it in. The last time points are 1.8 s and 3.0 s. This code relies on the team's own `ParamServer`, which is not in the file list.
- Collision between ore and mechanism is not checked in the final strategy. The authors judged it unnecessary for their mechanism and reachable chassis positions.
- Another arm needs new offsets, link lengths and joint limits. A different joint layout also needs new equations in `xyzTracGene` and `attitudeCal`.
- The vision detection code, build instructions, tests and measured exchange times or accuracy are not provided in the README or file list.
- A separate folder holds two Chinese derivation documents: one on the small three-axis arm kinematics, one on path planning.
- No license file is listed. The README allows technical exchange only, forbids commercial use without the author's permission, and reserves modification rights to the team.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
