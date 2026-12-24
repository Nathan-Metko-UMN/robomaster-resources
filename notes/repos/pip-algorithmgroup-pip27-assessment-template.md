# PIP 2027 algorithm group skills test: problems and starter code

<!-- source: https://github.com/PIP-AlgorithmGroup/pip27-assessment-template -->
<!-- section: team-admin/recruiting -->
<!-- about: C++17 starter code and problem statements for PIP's 2027 algorithm group skills test: a worked demo plus four unsolved tasks, one using ROS 2 Humble. -->

Starter code and problem statements for the 2027 season skills test of the PIP algorithm group (Beijing University of Technology). It has one worked A+B demo (T0) and four tasks (T1 to T4) whose algorithms candidates must write themselves. It is a recruiting or training exercise, not robot code.

[Repository](https://github.com/PIP-AlgorithmGroup/pip27-assessment-template) · C++ · PIP (Beijing University of Technology) · 2027 · license: GPL-3.0 · last change 2026-10-09

## What you need

- CMake
- C++17 compiler
- ROS 2 Humble (T4 only)

## Build and run

1. Configure the T0 demo from the repository root: `cmake -S problems/T0_ab -B /tmp/pip27-t0-build -DCMAKE_BUILD_TYPE=Release`
2. Build it: `cmake --build /tmp/pip27-t0-build`
3. Run it: `/tmp/pip27-t0-build/t0_ab_demo`
4. Read `testing/T0_ab/README.md` for the sample grading flow: compiling the source, running test points one by one, and resource limits.
5. For T1 to T4, take the build commands from the README in each task folder.
6. For T0 to T3, put your `.cpp` files in the task's `src/` without a `main()`. For T4, `src/` must contain exactly one `main()`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PIP-AlgorithmGroup/pip27-assessment-template/blob/main/README.md) | Task list, bonus points, source layout rules and T0 build commands |
| `problems/T0_ab/README.md` | A+B demo that shows the full workflow, not scored |
| `problems/T1_bipartite_matching/README.md` | Maximum-weight non-empty matching on a weighted bipartite graph, 50 bonus points |
| `problems/T2_dynamic_kth/README.md` | k-th largest value in a range of a changing sequence, 60 bonus points |
| `problems/T3_signal_identification/README.md` | Signal parameter estimation, 50 bonus points; public data in the task's `examples/` |
| `problems/T4_realtime_estimation/README.md` | ROS 2 real-time denoising and rolling prediction, 90 bonus points; public data in the task's `examples/` |
| `testing/T0_ab/README.md` | Public example of the grading process, for T0 only |

## Good to know

- T1 to T4 are unsolved templates. A successful build only shows the project compiles; the algorithms and callbacks still have to be written.
- The official graders, test points and answers for T1 to T4 are in a separate repository. Only T3 and T4 come with public sample data, so another team would need its own tests, at least for T1 and T2.
- The basic part of each task is pass or fail. The bonus part runs only after every basic test of that task passes. Bonus points total 250 across T1 to T4.
- T0 to T3 have fixed interfaces in each task's `include/`: class names, function signatures and object layout must not change. T4 uses the message `msg/SignalPacket.msg`, and node internals are free.
- Official grading compiles every `.cpp` under the task's `src/` recursively and ignores the task's root `main.cpp` and the candidate's `CMakeLists.txt`.
- T3 and T4 include public inputs, true values and configurations with `SHA256SUMS` files. T4 also has preview images. These sets are for development and self-checking and do not count toward the score.
- This note is based on the main README and the top-level file list. Data ranges, scoring details, resource limits and T1 to T4 build commands are in the task READMEs, which were not read.
- The license is GPL-3.0. The repository was created 2026-09-29 and last changed 2026-10-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
