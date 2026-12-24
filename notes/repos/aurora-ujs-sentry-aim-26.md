# Aurora RM2026 sentry armor detection code in C++20

<!-- source: https://github.com/Aurora-UJS/sentry_aim_26 -->
<!-- section: vision/armor-detection -->
<!-- about: Known problems and fixes from the issue threads of Aurora-UJS/sentry_aim_26. -->

Early C++20 code with an armor detector, models, ONNX Runtime and tests. The README also plans PnP, tracker and serial modules, which are not in the source folders yet. Built with clang 19, CMake, Ninja and vcpkg.

[Repository](https://github.com/Aurora-UJS/sentry_aim_26) · C++ · AURORA (Jiangsu University) · 2026 · license: not stated · last change 2026-04-14

## Known problems and fixes

- **Can the detector run on TensorRT or NCNN?** Not yet, according to the thread. The solver branch has only skeleton detectors, a factory that selects the backend, and the CMake options USE_TENSORRT and USE_NCNN. Real inference for both was listed as the next step. ([issue 4](https://github.com/Aurora-UJS/sentry_aim_26/issues/4))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
