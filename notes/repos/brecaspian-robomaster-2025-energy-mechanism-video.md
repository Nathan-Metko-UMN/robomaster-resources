# Power rune video set (5472x3648), HORIZON, North China Univ. of Sci. and Tech., RM2025

<!-- source: https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video -->
<!-- section: vision/datasets -->
<!-- about: Four unlabeled 5472x3648 power rune clips at about 6.4 fps, 140 MB total, filmed from a radar station viewpoint during setup at the RMUC 2025 southern regional. -->

Four unlabeled AVI clips of the power rune, filmed by the HORIZON radar station group from a fixed radar station viewpoint during pre-match setup at the RMUC 2025 southern regional. Meant for power rune detection and rotation speed work. The repository holds only documentation; the videos are hosted elsewhere.

[Repository](https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video) · Horizon (North China University of Science and Technology) · 2025 · license: MIT · last change 2025-09-20

## Build and run

1. Download the clips from Hugging Face: `https://huggingface.co/datasets/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video`. A Baidu Netdisk mirror is linked in the README, extraction code `RMer`.
2. Crop or downscale the 5472x3648 frames before training to reduce GPU memory and disk load, as the authors advise.
3. Label the frames yourself; no annotations are supplied.
4. For a model that must generalize, add other footage or data augmentation, because the setup-area lighting differs from the match field.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video/blob/main/README.md) | Camera details, table of the four clips, usage advice and download links (Chinese) |
| [`Doc/`](https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video/tree/main/Doc) | Folder whose contents are not shown in the file list |
| [`CHANGELOG.md`](https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video/blob/main/CHANGELOG.md) | Change history |
| [`LICENSE`](https://github.com/BreCaspian/ROBOMASTER-2025-Energy-Mechanism-Video/blob/main/LICENSE) | MIT license text |

## Good to know

- Clips are 66 s, 29 s, 33 s and 15 s long (64.3, 28.5, 32.6 and 14.7 MB), about 140 MB in total, at roughly 8.1 Mbps. All were recorded on 2025-05-11 between 18:38 and 18:43.
- Frame rate is only 6.37 to 6.41 fps. The authors suggest static detection, tracking with a few interpolated frames, or rotation speed estimation.
- Camera: Hikvision MV-CS200-10UC industrial camera with an MVL-KF3528M-12MP lens, in a fixed position.
- The viewpoint differs from radar station footage in official matches, and so does the lighting.
- All four clips come from one session of about five minutes, so variety in lighting and background is likely small.
- The README gives no exposure settings, camera calibration, distance to the power rune or rune state for each clip.
- No detection code or trained model is listed. The README links the group's separate radar station project, `https://github.com/BreCaspian/RoboMaster-Lidar-Lab`.
- MIT license; the authors ask users to keep the source credit and license file when reusing or redistributing the data.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
