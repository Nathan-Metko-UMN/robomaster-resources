# sp_vision_advance: auto-aim with predicted ROI, reworked from Tongji sp_vision_25

<!-- source: https://github.com/Muel-Cassini/sp_vision_advance -->
<!-- section: vision/auto-aim -->
<!-- about: C++ rework of Tongji's sp_vision_25 auto-aim with predicted ROI, time alignment and full-frame fallback; software tests pass, but on-robot gains are unverified. -->

C++ auto-aim, wired mainly into the sentry program, based on Tongji's sp_vision_25. It predicts where the armor plate will be at image time and runs detection on that crop, falling back to the full frame. Software tests pass; accuracy, hit rate and on-robot speed are unverified. The author's team is not named.

[Repository](https://github.com/Muel-Cassini/sp_vision_advance) · C++ · license: MIT · last change 2026-12-10

## What you need

- macOS on Apple Silicon for the locked dependency set and the quick test commands
- Linux: separate build entry and dependency differences, described in `docs/BUILD_AND_TEST.md`
- Python 3, CMake, Ninja, CTest
- First deployment plan names an i7-13620H computer
- YOLO armor detection model; the first-round plan uses old-armor weights at 640 input
- Camera and IMU data with time stamps; models not stated in the README

## Build and run

1. Test build on Apple Silicon macOS, step 1: `python3 dev/dependencies/install_macos.py`
2. Restore the frozen comparison baseline: `python3 dev/predictive_roi/prepare_frozen_baseline.py`
3. Configure: `python3 dev/dependencies/run.py cmake -S tests/predictive_roi -B build/roi -G Ninja`
4. Build: `python3 dev/dependencies/run.py cmake --build build/roi --parallel 4`
5. Test: `python3 dev/dependencies/run.py ctest --test-dir build/roi --output-on-failure -j 4`
6. For Linux and full-robot builds, follow `docs/BUILD_AND_TEST.md`. The README gives no commands for these.
7. For robot use, follow `docs/RUNTIME.md` for U/C/R modes, start and fallback. Asynchronous inference is switched by `async_inference` in `configs/sentry.yaml`.

## Where things are

| Path | What is there |
|---|---|
| `docs/HANDOFF.md` | Start here: current state, entry points, module boundaries |
| `docs/BUILD_AND_TEST.md` | Dependencies, clean build, tests, Linux differences and limits |
| `docs/RUNTIME.md` | U/C/R modes, configuration conditions, start and fallback |
| `docs/ARCHITECTURE.md` | Processing chain, interfaces, rules for time, geometry and state commits |
| `src/sentry.cpp` | Main program where the changes are connected |
| `configs/sentry.yaml` | Sentry configuration, including `async_inference` |
| `tests/predictive_roi` | CMake project for the ROI tests |
| `docs/validation/2026-12-10.md` | Latest validation record and list of unverified items |
| `docs/deployment/ROUND1_LEGACY_GESTALT.md` | First deployment plan: old armor, i7-13620H, Steam simulator |
| `docs/NEXT_STEPS.md` | Highest-value remaining work |
| [`README.upstream.md`](https://github.com/Muel-Cassini/sp_vision_advance/blob/main/README.upstream.md) | Original Tongji README; its performance results belong to upstream |
| [`NOTICE.md`](https://github.com/Muel-Cassini/sp_vision_advance/blob/main/NOTICE.md) | Sources and third-party asset notes |

## Good to know

- Keeps Tongji's main chain: PnP, whole-robot EKF, Aimer and Shooter. The rework starts from upstream commit `bd9f5e798fa3c6dd3b483ae6627796afb41c608d`.
- Three modes: U is the upstream reference path, C is the corrected chain on full frames, R is the corrected chain with ROI on. Turning ROI off does not turn off the time, matching and commit fixes.
- The ROI comes from the tracked state predicted to image time and reprojected with a 2, 3 or 4 plate model. Lost tracking, stale data, an invalid ROI or a periodic search triggers a full-frame pass. Each frame runs at most one main detection.
- Fixes upstream faults in Armor initialization and the Aimer angular-speed check. Also adds IMU history lookup, data age limits, checked PnP with IPPE solution filtering, and one-to-one observation matching.
- Asynchronous YOLO inference works only in mode U and is on by default in `configs/sentry.yaml`. A full queue drops old frames, and results older than `max_frame_age_ms` are discarded. C and R, including the ROI mode, are still synchronous.
- Reported tests: 132 registered, 131 passed, 1 skipped, 0 failed. The skipped one is the U/C regression on a full recorded match. A separate regression build passed 176 assertions. Root CI checks only handover documents and test fixtures.
- Not ready: the simulator bridge and the C/R asynchronous executor are not implemented. Size, keypoints and mounting geometry of the new dot-matrix armor are unconfirmed; unknown geometry is only detected and sampled.
- Example calibration, models and configs are for compatibility checks only. Another robot needs its own. Full compensation for the robot's own translation is not claimed. The G4 extensions and sample collection are off by default.
- MIT license with TongjiSuperPower copyright retained; see `NOTICE.md` for third-party assets. Do not reapply the historical patches in `docs/predictive_roi` to the current source.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
