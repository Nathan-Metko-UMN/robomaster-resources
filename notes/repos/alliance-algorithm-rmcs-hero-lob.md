# rmcs-hero-lob: hero lob-shot track imaging, Alliance (NJUST), 2026

<!-- source: https://github.com/Alliance-Algorithm/rmcs-hero-lob -->
<!-- section: vision/prediction-ballistics -->
<!-- about: RMCS (ROS2) C++ component that turns 120 fps video of a hero lob shot into one 288x216 long-exposure image of the projectile tracks. -->

RMCS (ROS2) component for the hero robot by Alliance, Nanjing University of Science and Technology. After each lob shot it aligns the camera video, extracts moving projectiles and stacks their tracks into one 288x216 long-exposure image. The README covers the algorithm but not setup.

[Repository](https://github.com/Alliance-Algorithm/rmcs-hero-lob) · C++ · Alliance (Nanjing University of Science and Technology) · 2026 · license: not stated · last change 2026-08-01

## What you need

- RMCS, the team's ROS2-based robot control framework
- C++ compiler and CMake
- OpenCV (version not stated)
- Camera delivering 120 fps video (model not stated)
- A shot-fired signal from the robot (`bullet_fired_` input)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/README.md) | Six processing stages with default thresholds, then the output interfaces (Chinese) |
| [`src/lob_vsison_core.cpp`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/src/lob_vsison_core.cpp) | Main RMCS component: reads frames and the shot signal, picks the reference frame (file name is misspelled in the repository) |
| [`include/rmcs_hero_lob/pipeline.hpp`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/include/rmcs_hero_lob/pipeline.hpp) | Header for the processing pipeline |
| [`include/rmcs_hero_lob/configs.hpp`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/include/rmcs_hero_lob/configs.hpp) | Configuration header; by its name, the first place to look for tunable values |
| [`include/rmcs_hero_lob/`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/tree/main/include/rmcs_hero_lob) | Numbered headers 1 to 6, one per stage: reference frame, stabilizer, foreground, track exposure, synthesis, compression |
| [`src/camera_capturer.cpp`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/src/camera_capturer.cpp) | Camera capture source |
| [`src/image_packetizer.cpp`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/src/image_packetizer.cpp) | Source for splitting the image into packets; see also `packetizer.hpp` |
| [`docs/rmcs_image_packet_protocol.md`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/docs/rmcs_image_packet_protocol.md) | Image packet protocol document |
| [`docs/hero-lob.md`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/docs/hero-lob.md) | Project document; `docs/plan.md` sits next to it |
| [`tool/`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/tree/main/tool) | Helper programs: image broadcast, shoot signal, video recorder |
| [`test/`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/tree/main/test) | Two tests: packetizer and pipeline size |
| [`plugins.xml`](https://github.com/Alliance-Algorithm/rmcs-hero-lob/blob/main/plugins.xml) | Plugin description file; `package.xml` holds the package manifest |

## Good to know

- The README gives no build, launch, configuration or camera setup steps. Expect to work these out from `CMakeLists.txt`, `package.xml` and the source.
- The core algorithm is developed in a separate repository, https://github.com/floatpigeon/Meteor-Long-Exposure, which the README calls the core library and test bed.
- Reference frame: the median of up to 15 stored frames, one kept every 4 frames, covering about 0.5 s before the shot. After the shot, the first 60 frames are skipped and frames 61 to 300 are processed; the start is configurable.
- Alignment uses up to 200 ORB features at 0.5 scale, a 0.75 ratio test and a RANSAC homography with a 3.0 px limit. With fewer than 10 good matches or a failed estimate, the frame is used unaligned.
- Detection needs a gray value above 128 and a difference above 24 from the reference, so dim projectiles or bright backgrounds may need new thresholds. Regions under 5 px are dropped.
- Tracks are matched between frames within 120 px and filtered by direction with a 40 degree half-angle around vertical. Retune these for another camera, lens or mounting.
- Outputs are three OpenCV images: the median background, the track layer and the combined picture. The README describes no automatic aim correction or landing-point measurement.
- The index entry cites about 128 fps for the C++ core in the author's test. The README gives no speed figure or test hardware, so measure it on your own onboard computer.
- No license is stated, so ask the authors before reusing the code. Inputs and outputs use RMCS interfaces, so a team on another framework must replace that layer.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
