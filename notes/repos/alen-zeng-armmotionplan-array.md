# Joints' Motion Controller: engineer arm trajectory class, South China Tiger, RM2023

<!-- source: https://github.com/Alen-Zeng/ArmMotionPlan_array -->
<!-- section: embedded/engineer-control -->
<!-- about: C++ class for microcontrollers that drives a RoboMaster engineer arm through timed joint waypoints, with spline or linear interpolation, joint speed limits and abort. -->

A small C++ class that moves the joints of an engineer robot's arm through timed waypoints on a microcontroller. Written by the embedded control side of South China Tiger (South China University of Technology) for the 2023 season. It is a drop-in module, not full robot firmware.

[Repository](https://github.com/Alen-Zeng/ArmMotionPlan_array) · C++ · SouthChinaTiger (South China University of Technology) · 2023 · license: No license file; readme bars commercial use without the author's permission · last change 2023-09-09

## What you need

- FreeRTOS, another RTOS, or any environment that can run a periodic loop
- C library math.h
- A C++ compiler for your microcontroller
- Your own joint position control that follows the target array

## Build and run

1. Copy `MotionController.cpp` and `MotionController.h` from `MotionController/` into your project and add `#include "MotionController.h"`.
2. In the header, set `JointAmount` (example: 7) and `MaxPointAmount` (example: 100).
3. Create the object, e.g. `MotionControllerClassdef motionController(ParamServer.JointTarget, 10, true);`. Arguments: joint target pointer, task timing (the README calls it frequency), real-time switch.
4. Call `setJointSpeedLimit(...)` with one pointer to a maximum speed per joint.
5. Fill arrays for time, position `[JointAmount][MaxPointAmount]` and velocity, then load them, e.g. `motionController.receiveTracjectory(9,time,position,velocity,true);` (spelled this way; 9 is the waypoint count).
6. Call `interpolation` once to compute the curves. All steps up to here run once, before the control loop starts.
7. Call `bool runstatus = motionController.jointControl();` repeatedly in a task. It updates the joint targets step by step, and its return value reports execution status.
8. Call `abort` to stop a trajectory while it is running.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Alen-Zeng/ArmMotionPlan_array/blob/master/readme.md) | Feature list, usage snippets and a short explanation of the method (Chinese) |
| `MotionController/MotionController.h` | Header to include; joint count and maximum waypoint count are set here |
| `MotionController/MotionController.cpp` | Implementation of the controller class |
| [`Doc/`](https://github.com/Alen-Zeng/ArmMotionPlan_array/tree/master/Doc) | Documentation folder; its contents are not described in the README |
| [`ArmMotionPlan(array).code-workspace`](https://github.com/Alen-Zeng/ArmMotionPlan_array/blob/master/ArmMotionPlan%28array%29.code-workspace) | VS Code workspace file |

## Good to know

- Two curve types: cubic spline, which uses position and velocity at each waypoint, and linear interpolation for position-only waypoints. The README calls linear simpler and safer because it avoids spline oscillation between points.
- If a waypoint would exceed a joint speed limit, the whole motion is slowed together, so the arm keeps its planned poses and only the timing changes.
- To follow real time, the task period must be 10 ms and waypoints must be at least 0.1 s apart, with times in seconds. If either condition fails, it automatically stops following real time.
- Without real-time following, the trajectory runs at the maximum speed set inside the controller, so waypoint times no longer match the clock.
- It works on joint waypoints that you supply. The README does not mention inverse kinematics, collision checking or motor drivers.
- It outputs position targets only. Torque control and a better way to handle overspeed are listed as future work.
- The README states no units for joint position or speed, no tested microcontroller, no build instructions and no measured results. It also does not say what true or false from `jointControl` means.
- No standard license is given. The README says the work is for technical exchange only, bars commercial use without the author's permission, and reserves modification rights to the team.
- The last change was 2023-09-09, shortly after the repository was created on 2023-08-31.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
