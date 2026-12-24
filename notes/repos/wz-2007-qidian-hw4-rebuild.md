# qidian-hw4-rebuild: armor plate detection homework on recorded video (C++/OpenCV)

<!-- source: https://github.com/Wz-2007/qidian-hw4-rebuild -->
<!-- section: vision/tutorials -->
<!-- about: Beginner C++/OpenCV homework based on Kisketch/rm-autoaim that detects blue armor plates in a supplied 272-frame video and draws a lock box and hit effects. -->

Training homework by GitHub user Wz-2007, built on Kisketch/rm-autoaim. It finds blue armor plates in one supplied 272-frame video, draws a lock box and health bar, and plays block-style hit effects. It is an offline demo that writes a video file, not a robot auto-aim program.

[Repository](https://github.com/Wz-2007/qidian-hw4-rebuild) · C++ · license: MIT · last change 2026-12-19

## What you need

- Ubuntu 22.04 recommended; Ubuntu 24.04 checked by GitHub Actions
- C++ compiler (`build-essential`)
- CMake
- OpenCV 4 (`libopencv-dev`)
- FFmpeg, for converting AVI to MP4
- Git
- No camera or robot hardware needed; the input video is included

## Build and run

1. Install packages: `sudo apt update`, then `sudo apt install -y git build-essential cmake libopencv-dev ffmpeg`
2. Clone: `git clone https://github.com/Wz-2007/qidian-hw4-rebuild.git`, then `cd qidian-hw4-rebuild`. Run all later commands from this folder.
3. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`
4. Build: `cmake --build build -j2`. Success ends with `Built target qidian_effect_demo`.
5. Run: `./build/qidian_effect_demo video/target.mp4 --snapshot-frame 172 --snapshot docs/preview.png --out docs/demo.avi`
6. Compare the last output line with the README: 272 frames processed, 128 tracked, 144 temp lost, max lost streak 12, 1 triggered hit.
7. Convert: `ffmpeg -y -i docs/demo.avi -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -movflags +faststart docs/demo.mp4`
8. Useful options: `--color red`, `--max-frames N`, `--flash-delta D` (default 12), `--min-plate-ratio R` (default 0.80), `--classifier`, `--preview` (live window).

## Where things are

| Path | What is there |
|---|---|
| `apps/qidian_effect_demo.cpp` | Program entry: options, target selection, box and health bar drawing, frame loop |
| `src/detector.cpp` | Light bar extraction, recovery of overexposed white cores, pairing of bars into armor plates |
| `src/qidian_hit_effect.cpp` | Block particles, hit text, damage number and screen shake |
| `include/autoaim/` | Header files for the detector, the hit effect and the retained upstream modules |
| `config/default.yaml` | Camera, detector, pose, tracker, ballistic and aimer parameters; the demo overrides some detector values |
| [`model/`](https://github.com/Wz-2007/qidian-hw4-rebuild/tree/main/model) | Optional number classifier `mlp.onnx` and its `label.txt` |
| `video/target.mp4` | Input test video, 720x1280, 30 FPS, 272 frames |
| [`docs/`](https://github.com/Wz-2007/qidian-hw4-rebuild/tree/main/docs) | Result videos `demo.avi` and `demo.mp4`, `preview.png`, plus upstream documents and debug notes |
| [`tools/`](https://github.com/Wz-2007/qidian-hw4-rebuild/tree/main/tools) | Calibration, evaluation and debug scripts |
| [`tests/`](https://github.com/Wz-2007/qidian-hw4-rebuild/tree/main/tests) | Automated tests |
| [`UPSTREAM.md`](https://github.com/Wz-2007/qidian-hw4-rebuild/blob/main/UPSTREAM.md) | Upstream source, license record and scope of the changes |

## Good to know

- Detection subtracts the red channel from the blue, thresholds, applies open/close operations, filters contours into light bars, then pairs them. The README prefers this to HSV because overexposed bar centers turn white and split.
- Only 128 of 272 frames have a fresh detection. In the other 144 the program reuses the previous box, for up to 20 frames (about 0.67 s). The longest gap was 12 frames.
- Pairing limits: height offset up to 0.45 of mean bar length, spacing ratio up to 2.8, plate width ratio up to 4.2, angle difference up to 20 degrees.
- Some rules are fitted to this video: plate centers must lie at 10 to 40% of image height, and the target may move at most 60 px between frames. Review both before using other footage.
- A hit is not a real impact. It triggers when mean brightness in the box exceeds a smoothed baseline by 12 and at least 0.72 s has passed since the last one. The threshold must be re-tuned for other lighting.
- The number classifier is off by default because the targets are small and it gives correct light bar pairs low confidence. Plate numbers are therefore not identified.
- Upstream pose, tracking, trajectory and evaluation code is kept, but this demo does not use it. For a full auto-aim base, look at Kisketch/rm-autoaim first; this copy is pinned to commit `c53910f`.
- MIT license, inherited from upstream. The README names a Gitee repository as the main submission and GitHub as the mirror; its own clone command uses Gitee.
- The README explains basic image terms, each command and common errors for beginners, but only in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
