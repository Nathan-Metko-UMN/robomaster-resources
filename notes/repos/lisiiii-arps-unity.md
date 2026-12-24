# ARPS-unity: single-camera radar station localization in Unity (archived)

<!-- source: https://github.com/Lisiiii/ARPS-unity -->
<!-- section: vision/radar -->
<!-- about: Archived Unity radar station program that locates robots by matching YOLOv8 camera detections to the official 3D field model, without LiDAR; weak on distant targets. -->

Unity program for the radar station that detects robots and armor plates in camera images and finds field positions using the official 3D field model, without LiDAR. One person wrote it; the team is not named. The author calls it incomplete and offers it mainly as a new idea. Config files, camera auto-calibration and UI polish were left undone.

[Repository](https://github.com/Lisiiii/ARPS-unity) · C# · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2026-07-31

## What you need

- Unity (editor version not stated in the README)
- Unity InferenceEngine package for neural network inference
- Ultralytics YOLOv8 models in ONNX format
- One or more ordinary cameras (model and lens not stated)
- Serial connection to the referee system
- Windows, Linux or Android, according to the README
- Author's test laptop: Ryzen 7 5800H CPU, RTX 3070 Laptop GPU

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Lisiiii/ARPS-unity/blob/main/README.md) | Chinese overview: feature list, method, performance screenshots, known problems |
| [`Assets/`](https://github.com/Lisiiii/ARPS-unity/tree/main/Assets) | Standard Unity folder for project content such as scenes and scripts; its contents were not listed |
| [`Packages/`](https://github.com/Lisiiii/ARPS-unity/tree/main/Packages) | Standard Unity package folder; check here for the InferenceEngine version |
| [`ProjectSettings/`](https://github.com/Lisiiii/ARPS-unity/tree/main/ProjectSettings) | Standard Unity settings folder; check here for the required editor version |

## Good to know

- Method: a virtual camera in Unity views the official field model, and a collision check against that model turns a 2D detection into a field position. This replaces PnP ranging and camera plus LiDAR calibration.
- Listed features: simultaneous reading and detection on several cameras, two-way referee system serial link, automatic triggering of the radar's double-vulnerability effect, custom console, logging and a data UI.
- README claims: second in radar marking accuracy at the RM2024 central regional and a radar first prize at RMUC 2024. The repository dates from November 2024 and the author moved the work off ROS2, so these results may belong to an earlier version.
- Far targets are weak: limited focal length and resolution leave distant armor plates with few usable features, so they are often misclassified or missed.
- Camera pose is the main unsolved error source. The Unity camera does not fully match the real one, and PnP pose error ruins accuracy for distant targets. Automatic calibration was never finished.
- Image reading and armor plate inference are the speed bottlenecks. Performance figures appear only as screenshots, so no frame rate can be quoted here.
- The README gives no build, setup or calibration steps, and saving or loading configuration was still on the to-do list. Expect to work these out from the Unity project.
- Archived and no longer updated. The README names HarryPotter1tech/alliance_radar_vision_location on GitHub as the successor, so check that first.
- No license is stated. For a new season, the field model must match that year's field, and the detection models and referee serial protocol should be checked.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
