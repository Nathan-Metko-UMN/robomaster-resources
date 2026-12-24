# Code tour: rm_vision_core: power rune corner detection and PnP, South China Tiger (SCUT), 2025

<!-- source: https://github.com/scutrobotlab/rm_vision_core -->
<!-- section: vision/energy-rune -->
<!-- about: C++ and OpenCV power rune detector that finds target and fan blade corners, solves the rune pose with PnP and filters it; the demo runs on a video file. -->

C++ and OpenCV program for a PC or onboard computer, no ROS. It finds the targets, fan blades and center of the power rune in each frame, solves its pose with PnP and filters it. The demo reads a video file. Detection looks complete; the file tree has no camera driver, trajectory solver or gimbal output.

[Repository](https://github.com/scutrobotlab/rm_vision_core) · SouthChinaTiger (South China University of Technology) · 2025 · license: not stated · commit `5c8085a` of 2025-08-31 · [README notes](../repos/scutrobotlab-rm-vision-core.md)

## How it runs

1. `examples/rune_detect_demo/main.cpp`: `parseCommandLine` fills `rune_detect_demo_param`, `VideoCapture` opens `video_path`, then an endless loop calls `process(cap)` and `DebugTools::get()->show()`. The body of `process` is not shown.
2. `rune_detector.cpp`: `RuneDetector::detect` takes a `DetectorInput` (image, tick, gyro data, color, threshold, feature nodes) and creates a `RuneGroup` if none is passed in. The group holds the state between frames.
3. `rune_detector_calc.cpp`: `binary` sets a pixel to 255 when red minus blue (or blue minus red) exceeds the threshold. `rune_detector_find.cpp`: `findFeatures` runs `findContours` and drops contours by area.
4. `rune_detector_find.cpp`: `extractRuneFeatures` searches in order: inactive targets, active targets, active fans, inactive fans, center. Contours already used are skipped. If no center is found, `forceMakeCenter` builds one from the other features.
5. `rune_fan_active.cpp`: `getAngles` smooths the contour direction, `getAllLine` finds straight runs, and `matchLine` pairs opposite runs into strip ends. `hump_top.cpp`, `hump_bottom_center.cpp` and `hump_side.cpp` turn these into corners.
6. `rune_fan_active_incomplete.cpp`: `find_incomplete` joins three strip ends, from one to three contours, into a partly hidden blade. `getMatchedFeature` in `rune_detector_calc.cpp` then pairs each blade with a target if the angle is under 20 degrees.
7. `rune_detector_get_pnp_data.cpp`: `getRuneDeviation` gives each blade a multiple of 72 degrees, `getPnpPoints` collects 2D and 3D points of the whole rune, and `solvePnP` runs with `SOLVEPNP_SQPNP`.
8. `rune_group.cpp`: `RuneGroup::update` keeps roll within 36 degrees of the last frame, moves the pose to the gyro frame, rejects outliers and filters with `RuneFilterFusion`. `updatePnpData` in `pnp_calc.cpp` stores gyro, joint and camera poses.
9. `rune_detector_get_runes.cpp`: `getRunes` builds five `RuneCombo` objects 72 degrees apart, typed `STRUCK`, `PENDING_STRUCK` or `UNSTRUCK`. `rune_detector_match.cpp` assigns them to five `RuneTracker` objects.
10. `rune_detector.cpp`: `sync` stores the roll history, and `DetectorOutput` returns the group and a valid flag. If detection fails, `updateRuneGroupVanish` runs on the filter prediction for up to `MAX_VANISH_NUMBER` (20) frames, then the group is reset.

## Read in this order

| File | What is there |
|---|---|
| [`examples/rune_detect_demo/main.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/examples/rune_detect_demo/main.cpp) | Entry point: opens the video and runs the loop |
| [`examples/rune_detect_demo/include/rune_detect_demo/rune_detect_demo_param.h`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/examples/rune_detect_demo/include/rune_detect_demo/rune_detect_demo_param.h) | Demo settings: `video_path`, `color_type` (0 red, 1 blue), `color_thresh` (50) |
| [`common/modules/detector/include/vc/detector/`](https://github.com/scutrobotlab/rm_vision_core/tree/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/common/modules/detector/include/vc/detector) | `Detector` base class with `DetectorInput` and `DetectorOutput`: the interface to your own program |
| [`common/modules/feature/include/vc/feature/feature_node.h`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/common/modules/feature/include/vc/feature/feature_node.h) | `FeatureNode` base class: image cache, pose cache and child features shared by every rune part |
| [`modules/detector/rune_detector/src/rune_detector.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/detector/rune_detector/src/rune_detector.cpp) | `detect`: the whole pipeline for one frame, including the lost-frame path |
| [`modules/detector/rune_detector/src/rune_detector_find.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/detector/rune_detector/src/rune_detector_find.cpp) | Contour search, order of feature search, forced center |
| [`modules/detector/rune_detector/src/rune_detector_calc.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/detector/rune_detector/src/rune_detector_calc.cpp) | Binarization, false-feature filters, target to blade pairing |
| [`modules/feature/rune_target/src/`](https://github.com/scutrobotlab/rm_vision_core/tree/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/feature/rune_target/src) | Target detection; `rune_target_inactive.cpp` finds the ring gaps and their corners |
| [`modules/feature/rune_fan/src/`](https://github.com/scutrobotlab/rm_vision_core/tree/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/feature/rune_fan/src) | Fan blade detection: strip-end (`hump`) algorithm, full, partly hidden and inactive blades |
| [`modules/feature/rune_center/src/rune_center.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/feature/rune_center/src/rune_center.cpp) | Center mark detection by area, side ratio, roundness and child contours |
| [`modules/detector/rune_detector/src/rune_detector_get_pnp_data.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/detector/rune_detector/src/rune_detector_get_pnp_data.cpp) | Blade numbering, PnP point lists and `solvePnP` |
| [`modules/feature/rune_group/src/`](https://github.com/scutrobotlab/rm_vision_core/tree/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/feature/rune_group/src) | Pose filter, frame transforms, outlier limits, lost-frame prediction |
| [`modules/detector/rune_detector/src/rune_detector_match.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/detector/rune_detector/src/rune_detector_match.cpp) | Assigns five rune blades to five trackers by image distance |
| [`modules/feature/rune_tracker/src/rune_tracker.cpp`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/modules/feature/rune_tracker/src/rune_tracker.cpp) | History queue and lost-frame count per blade, plus drawing |
| `modules/feature/*/include/vc/feature/yml/` | Tuned values and rune geometry in mm, one YAML file per parameter struct |
| [`common/camera/include/vc/camera/yml/CameraParam.yml`](https://github.com/scutrobotlab/rm_vision_core/blob/5c8085ae4b5f1f8f75e7c7d157ea60395f118429/common/camera/include/vc/camera/yml/CameraParam.yml) | Camera matrix, distortion, exposure and camera to joint offset |

## To run it on your robot

- `CameraParam.yml`: replace `cameraMatrix` (fx 1613.35, fy 1585.95 px), `distCoeff`, `image_width` and `image_height` (1440 x 1080), `serial_number` and the exposure and gain values with your own calibration.
- `CameraParam.yml`: set `cam2joint_tvec` (now -55, -40, 165.54, apparently mm) and `cam2joint_rmat` (identity). The shown pose code uses only the matrix, not `camera2joint_euler_angle`, which is set to 0, -13, 0.
- `DetectorInput`: supply `GyroData` with gimbal yaw and pitch in degrees for each frame. Check signs against `rune_combo.cpp`, which negates pitch before building the rotation.
- `DetectorInput`: pass `Tick` in OpenCV ticks. `rune_filter_ekf.cpp` divides by `getTickFrequency()`, although the comment in `detector_input.h` says microseconds or milliseconds.
- `main.cpp`: replace `VideoCapture` with your camera driver. Pass the returned feature nodes back in on the next frame, or the filter and trackers start again every time.
- `RuneTargetParam.yml`, `RuneFanParam.yml`, `RuneCenterParam.yml`: check the geometry in mm against the current season. The YAML puts the center 650 mm from the target and 165.66 mm off its plane; the C++ defaults use 700 mm.
- Contour area limits in the same YAML files are in square pixels, for example `ACTIVE_MIN_AREA` 100 and `ACTIVE_MAX_AREA` 20000 for blades. Retune them, and the color threshold, for another lens or resolution.
- `RuneGroupParam.yml`: poses outside `MIN_DISTANCE` 3000 mm to `MAX_DISTANCE` 12000 mm are rejected. Adjust these and the frame-to-frame limits for your shooting position.

## Worth reusing

- Strip-end corner finder: `rune_fan_active.cpp` with the `hump_*.cpp` files. Works on contour points; needs OpenCV, `geom_utils.hpp` and `RuneFanHumpParam`.
- Ring gap corners: `make_gap` in `rune_target_inactive.cpp` maps the outer ellipse to a circle, finds gap edges and maps them back. Needs OpenCV and the geometry helpers.
- `getRuneDeviation` in `rune_detector_get_pnp_data.cpp`: fits visible blades to a 72 degree grid so all points can go into one PnP. Needs the target and fan classes.
- `RuneFilterEKF_CV` in `rune_filter_ekf.cpp`: a 12-state constant-velocity pose filter with a predict-only mode for lost frames. Needs OpenCV, the `RuneFilterStrategy` base class and `RuneEKFParam`.
- `ParamCanvas` and `ParamViewManager` in `common/core`: live line plots of named values in OpenCV windows, useful for tuning.
- `RuneDetector::binary` in `rune_detector_calc.cpp`: parallel red-minus-blue threshold for 8-bit BGR images. Needs only OpenCV and the `PixChannel` type.

## Watch out

- No license is stated, so ask the team before you reuse the code. This tour is based on 63 of 115 text files, some cut; the demo's `process` function, command-line options and CMake files were not seen.
- Four file names contain `::`, for example `RuneFanDrawParam::Active.yml`. Windows does not allow colons in file names, so check the repository out on Linux.
- `rune_detector_match.cpp`: `cost_matrix` is filled as [combo][tracker], but the result is applied as tracker to combo. Some orderings would then update the wrong tracker. Test this before you rely on blade history.
- Lost frames: the filter coasts at constant velocity, but `getCamPnpDataFromPast` sets roll to 0 unless `PredictFunc` is set, and no shown code sets it. The outlier check (40 degrees) uses that roll, so a turning rune can be reset before 20 frames.
- C++ defaults and YAML values use different origins: target `TRANSLATION` is -700 mm in `rune_target_param.h` but 0 in the YAML, and the fan is -505 against 195. If only some YAML files load, the pose is wrong.
- `detect` calls `imshow("Binary Image")` on every frame, so it needs a display. Remove it on a headless robot. Many checks use `VC_THROW_ERROR`, so catch exceptions around `detect`.
- `find_incomplete` in `rune_fan_active_incomplete.cpp` computes `filtered_fans` but never uses it, so its direction check has no effect there. It also has fixed limits of 300 px and 30 degrees.
- PnP point weights are computed but not passed to `solvePnP`. Weighting is done by repeating points: active target and center 5 times, blade 2 times. `correctPnpData` only copies its input, and `checkPnpData` is not called.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
