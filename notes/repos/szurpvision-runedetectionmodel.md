# RuneDetectionModel: 5-keypoint power rune detector, RobotPilots (Shenzhen Univ.), 2026

<!-- source: https://github.com/SZURPVision/RuneDetectionModel -->
<!-- section: vision/energy-rune -->
<!-- about: Trained YOLOv8n-pose model for power rune blades and the R mark, with a C++ OpenVINO inference and benchmark tool, from RobotPilots (Shenzhen University). -->

A trained YOLOv8n-pose ONNX model that finds power rune blades (4 target corners plus the R mark center), with a C++17 OpenVINO tool for images, video and benchmarks. RobotPilots' vision group says it was used from regionals to national finals. It is a detector only, not a full auto-aim program.

[Repository](https://github.com/SZURPVision/RuneDetectionModel) · C++ · RobotPilots (Shenzhen University) · 2026 · license: MIT · last change 2026-08-15 · **[Code tour](../code-tours/szurpvision-runedetectionmodel.md)**

## What you need

- Ubuntu 20.04 or 22.04 LTS
- C++17 compiler
- CMake 3.10 or newer
- OpenCV 4.5.0 or newer
- Intel OpenVINO 2024.0 or newer (2024.x or 2025.x LTS recommended)
- Intel iGPU for the reported speed (team used a NUC13, 32 GB RAM); CPU mode also works
- Camera with 4:3 images; the team captures at 1440 x 1080

## Build and run

1. Add Intel's OpenVINO 2025 APT source as shown in the README (its line targets Ubuntu 22), then `sudo apt install -y openvino-2025`.
2. Load the environment: `source /opt/intel/openvino_2025/setupvars.sh`
3. Clone the repository, then in its root run `mkdir build && cd build && cmake .. && make -j$(nproc)`. This produces `build/fivepoints_infer`.
4. Optional, from the repository root, convert to OpenVINO format: `ovc model/model-0624.onnx --output_model model/model-0624.xml`
5. Run on an image folder: `./build/fivepoints_infer model/model-0624.onnx path/to/images_dir output_dir --device GPU`
6. Run on video and save the marked result: `./build/fivepoints_infer model/model-0624.onnx video/test_video.avi result_video.avi --device GPU`
7. Measure latency without saving images or video: `./build/fivepoints_infer model/model-0624.onnx video/test_video.avi --device GPU --benchmark`. Use `--device CPU` to compare.
8. Tune with `--conf` and `--kconf` (both default 0.8), `--nms-dist` (default 30 pixels) and `--min-kpts` (default 3 valid keypoints per blade).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/RuneDetectionModel/blob/master/README.md) | Chinese documentation: output format, labeling rules, benchmark table, build steps and options |
| `infer/fivepoints_infer.cpp` | OpenVINO inference and benchmark program: preprocessing, decoding, suppression, statistics |
| `model/model-0624.onnx` | Trained 5-keypoint model; can be opened in Netron to inspect the layers |
| [`CMakeLists.txt`](https://github.com/SZURPVision/RuneDetectionModel/blob/master/CMakeLists.txt) | Build configuration for `fivepoints_infer` |
| [`pic/`](https://github.com/SZURPVision/RuneDetectionModel/tree/master/pic) | Images showing keypoint order for each class and where to place labels |
| [`video/`](https://github.com/SZURPVision/RuneDetectionModel/tree/master/video) | Folder for test video; README commands use `video/test_video.avi` |
| [`LICENSE`](https://github.com/SZURPVision/RuneDetectionModel/blob/master/LICENSE) | MIT license |

## Good to know

- Classes: 0 inactive blade (same for small and large rune), 1 small rune activated, 2 large rune activated. The team claims no false detections or lost frames in matches for classes 0 and 1. Class 2 got less data and may drop frames.
- Output tensor is `[1, 18, 6300]`: 3 class scores plus 5 keypoints with x, y and confidence, over 6300 candidates. There are no bounding box channels, so a standard YOLOv8-pose decoder will not fit unchanged.
- Reported mean time is 8.5 ms per frame on a NUC13 iGPU with the full auto-aim program running: about 0.5 ms preprocessing, 7.8 ms inference, 0.2 ms postprocessing.
- Model input is 640 x 480. It matches the 4:3 camera image, so resizing needs no padding. A camera with another aspect ratio loses this benefit.
- At about 7 m, the team found raw network keypoints too jittery for stable PnP. On the robot they refine them with sub-pixel edge extraction and geometric fitting. The repository lists no code for this step.
- The listing also shows no PnP, rune motion prediction, trajectory or robot communication code. You must supply these to hit the rune.
- Training used over 14,000 images selected from over 30,000 labeled by the team. No dataset, download link, training script or PyTorch weights are listed, so retraining needs your own data and setup.
- Labeling rules: put the 4 blade points mid-edge on the dark-to-bright boundary and the fifth at the R mark's rotation center. Blades over 1/3 covered or missing more than 2 keypoints are removed or used as negatives.
- License is MIT. The README also says RobotPilots keeps the right of final interpretation of the release.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
