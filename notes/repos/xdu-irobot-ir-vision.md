# ir_vision: C++20 auto-aim rewrite, IRobot (Xidian University), season 2027

<!-- source: https://github.com/XDU-IRobot/ir_vision -->
<!-- section: vision/auto-aim -->
<!-- about: Early C++20 rewrite of IRobot's 2026 vision code for auto-aim and power rune in 2027; the README is a work plan with no build instructions. -->

Early-stage C++20 rewrite by IRobot (Xidian University) of its 2026 vision code, called evolution, meant as the base for 2027 auto-aim and power rune work. The README is a work plan, not documentation, and does not say which robots it targets or which parts already run.

[Repository](https://github.com/XDU-IRobot/ir_vision) · C · IRobot (Xidian University) · 2027 · license: not stated · last change 2026-10-21

## What you need

- C++20 compiler
- CMake, with presets
- GTSAM (chosen for the planned state optimization; README does not say if it is already used)
- Two-axis (pitch-yaw) gimbal, assumed by the planned calibration method

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/ir_vision/blob/main/README.md) | Six-item work plan in Chinese; the only documentation listed at top level |
| [`CMakeLists.txt`](https://github.com/XDU-IRobot/ir_vision/blob/main/CMakeLists.txt) | Top-level build file; check it first for the real dependencies |
| [`CMakePresets.json`](https://github.com/XDU-IRobot/ir_vision/blob/main/CMakePresets.json) | CMake preset definitions |
| [`app/`](https://github.com/XDU-IRobot/ir_vision/tree/main/app) | Probably the application entry points (judged by name only) |
| [`config/`](https://github.com/XDU-IRobot/ir_vision/tree/main/config) | Probably configuration files (judged by name only) |
| [`io/`](https://github.com/XDU-IRobot/ir_vision/tree/main/io) | Probably camera and serial input/output (judged by name only) |
| [`measurement/`](https://github.com/XDU-IRobot/ir_vision/tree/main/measurement) | Probably observation or measurement code (judged by name only) |
| [`test/`](https://github.com/XDU-IRobot/ir_vision/tree/main/test) | Probably test programs (judged by name only) |
| [`utils/`](https://github.com/XDU-IRobot/ir_vision/tree/main/utils) | Probably shared helper code (judged by name only) |

## Good to know

- No build steps, dependency list, supported cameras, hardware or measured results are given. Read `CMakeLists.txt` and `CMakePresets.json` to find out how to build it.
- The rewrite was started because disorganized late-season development left redundant code, and to make new approaches easier to try.
- State estimation plan: last season used image-coordinate (uv) observations of four points or several light bars. The new direction optimizes the whole robot's state from more observations with GTSAM. Similar uv-observation work is planned for the power rune.
- Auto-aim trajectory planning was already deployed last season. The remaining work is to make its parameters easier to observe and to define a repeatable procedure to measure and reach the gimbal's maximum performance.
- Power rune planning: older members tried MPC before last season's regional. The goal is an accelerate-then-decelerate path that reaches the firing point as fast as possible with zero speed there. Refactoring and porting the rune code is still a to-do item.
- Calibration: last season's camera extrinsics came mainly from mechanical measurement and hand tuning, with unstable accuracy. The author thinks generic eye-in-hand solving is poorly constrained on two axes, so a method using the two-axis geometry is planned.
- Neural detection of light bars and armor plates is not early work because this season's armor plate appearance is not settled. A yolo26-pose depth approach was tried last season; next steps would be faster inference and a light-bar model.
- No license is stated, so reuse terms are unknown; ask the team before copying code.
- The repository was created and last changed on 2026-10-21, so this note may describe only its first day of public code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
