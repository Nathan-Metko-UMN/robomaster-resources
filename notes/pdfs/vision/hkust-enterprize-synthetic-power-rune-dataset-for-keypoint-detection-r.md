# HKUST ENTERPRIZE: synthetic power rune dataset for keypoint detection (RM2025)

<!-- source: https://bbs.robomaster.com/article/714430 -->
<!-- section: vision/datasets -->
<!-- about: How HKUST made free training data for the frameless 2025 power rune, using AI frame removal and Blender renders with automatic keypoint labels. -->

A 9-page report by HKUST's ENTERPRIZE team on making training images for the 2025 power rune without buying one. It was written before the 2025 matches, when the rune had lost its lit outer frame and no official footage was available, so results are preliminary.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7aa4e92270414d95a99aa1131f915b0e1746605301942/RUNE.pdf) · [Forum post](https://bbs.robomaster.com/article/714430) · 9 pages · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2025

## Key points

- Reason for the work: commercial rune hit-detection modules cost 495 yuan each (the team puts the bought route at 2,475 yuan or more), before light panels. Their Blender route costs 0 yuan and gives over 20,000 target combinations.
- Detector choice: YOLO11n-pose with 8 keypoints, which outputs box and keypoints in one pass. They rejected classical vision, and YOLO plus classical vision, because the 2025 rune has few strong edges and binarization fails when lighting changes.
- Method 1 reuses old photos: IOPaint (LaMa model) erases the lit frame from earlier-season images. Painting the frame black was rejected because the patch stands out and the model could learn it as a feature.
- Manual erasing runs at about 200-250 images per hour and still needs human review, so the team uses these images mostly for validation. With ready-made masks, they estimate about 1,500 per hour on a GPU.
- Suggested but not done: extract frame masks with Segment Anything, train a YOLO segmentation model on them, then batch-feed its masks to IOPaint. The team skipped this because only 1-2 people maintain the dataset.
- Method 2 renders in Blender: export the rune from the official RM2025 model, clean it in SolidWorks, repair the mesh, paint LED textures in Photoshop, and use an LCD-screen shader with noise to imitate dead LEDs. Rendering uses Cycles plus glare.
- The render script orbits a camera around the target and writes images with YOLO-style keypoint labels and visibility. You can set distances, exposures, camera layers and GPUs, and it runs headless on a server. Classes: off, target, already hit.
- Helper scripts generate the ring combinations, find the polygon indices of the light surfaces, and convert Blender labels to YOLO format. Transparent backgrounds let you swap in varied scenes.
- Error estimate at 5 m (2560x1440 image, 8 mm lens, 8 mm wide sensor): the 200 mm disc spans about 110 px, and a hit allows about 1.15 degrees of error. Assuming corner points are off by at most ±1 pixel, they calculate about ±0.045 degrees in heading and ±45 mm in distance. These are not measured results.
- A model trained only on Blender images still recognized real runes, including the team's homemade one, to some degree. The report shows example pictures but no accuracy figures, and advises adding renders to real data when real data is short.
- Admitted limits: renders lack real-world noise and need augmentation, and the first model takes time to build. The team calls the results a first check only, to be refined once real 2025 field conditions are known.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Rune changes 2016-2025 and why the missing frame matters |
| 1-2 | Comparison of three detection approaches |
| 2-3 | Dataset difficulties, comparison of the two methods, cost table |
| 3-4 | Erasing the frame with IOPaint, speed, and automation idea |
| 4-5 | Blender: goals, mesh repair, LED textures, shader |
| 6 | Other light textures, glare and render settings, keypoints |
| 7 | Render script parameters, label format, helper scripts |
| 8 | Angle and distance error estimate |
| 8-9 | Prediction examples on real runes, conclusions, references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
