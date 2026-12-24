# Assess_Vision_27: C++ armor plate detection recruiting test, Deus (ZJUT), season 2027

<!-- source: https://github.com/ZJUT-Deus/Assess_Vision_27 -->
<!-- section: team-admin/recruiting -->
<!-- about: C++ template for the Deus 2027 vision recruiting test: recruits run their own ONNX armor plate detector and get automatic accuracy and speed scores. -->

Template repository for stage 2 of the DeusEXE (Zhejiang University of Technology) vision group recruiting test. Recruits fill in C++ code that runs their own ONNX armor plate model from stage 1 and outputs center coordinates. Logging and scoring modules are included; the detection code is left for the recruit to write.

[Repository](https://github.com/ZJUT-Deus/Assess_Vision_27) · C++ · DeusEXE (Zhejiang University of Technology) · 2027 · license: not stated · last change 2026-05-21

## What you need

- C++ toolchain with CMake
- An armor plate detection model exported to ONNX (made by the recruit in stage 1)
- Jetson Orin Nano 8GB, the computer used for speed timing according to the library index

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZJUT-Deus/Assess_Vision_27/blob/main/README.md) | Short overview of the test and the folder layout |
| `detect/README.md` | Full stage 2 task description and scoring criteria; read this first |
| `detect/CMakeLists.txt` | Build configuration |
| `detect/include/` | Header files |
| `detect/src/` | Source files that the recruit must complete |
| `detect/assets/` | Test material and ground truth used for scoring |
| `detect/results/` | Output of test runs |

## Good to know

- This is a recruiting exercise, not a finished detector: the README says the source files still need their implementation filled in.
- The built-in Judge module writes logs and the Evaluate module scores accuracy and speed automatically at acceptance.
- The library index gives the score weights as 70% accuracy and 30% speed, and says second-year students also build an EKF predictor. The top-level README does not state either point.
- No ONNX model is mentioned as included. The README expects the one each recruit trained and exported in stage 1.
- The top-level README gives no build commands, library versions, inference runtime or operating system. Check `detect/README.md` and `detect/CMakeLists.txt`, which were not read for this note.
- A team could reuse the structure for its own recruiting test by supplying its own test material and ground truth in `detect/assets/`.
- No license is stated. The repository was created 2026-05-13 and last changed 2026-05-21.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
