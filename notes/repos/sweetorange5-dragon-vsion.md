# dragon_vsion: Python armor plate detection and tracking for HuaTeng Vision cameras (2026)

<!-- source: https://github.com/sweetorange5/dragon_vsion -->
<!-- section: vision/armor-detection -->
<!-- about: Python and OpenCV armor plate detector for HuaTeng Vision cameras, with template-matched numbers and target tracking, but no described aiming or gimbal control. -->

A classical OpenCV pipeline in Python that finds red and blue armor plates, reads their numbers by template matching and tracks them across frames. It takes images from a HuaTeng Vision industrial camera. The team and target robot are not stated. The README describes no aiming or robot control.

[Repository](https://github.com/sweetorange5/dragon_vsion) · Python · 2026 · license: MIT (stated in README; no license file listed) · last change 2026-04-16

## What you need

- HuaTeng Vision industrial camera (model not stated)
- HuaTeng Vision camera driver from the vendor's site
- Python 3.13
- opencv-python
- numpy
- scipy (linear assignment for tracking)
- mvsdk.py camera SDK wrapper (listed inside the repository)
- Your own number template images for small and large armor plates

## Build and run

1. Install the camera driver from `https://www.huatengvision.com/download/1/` and check that `mvsdk.py` imports without errors.
2. Run `pip install opencv-python numpy scipy`. A `requirements.txt` also exists, but the README does not mention it.
3. Prepare number templates: labels 1-8 for small armor plates and 11-18 for large armor plates, in two separate folders.
4. Create a frame queue with `queue.Queue(maxsize=FRAME_QUEUE_MAXSIZE)` and open the camera with `with CameraCapture(frame_queue) as camera:`.
5. Create the detector: `ArmorDetector(small_template_dir="path/to/small_templates", big_template_dir="path/to/big_templates")`.
6. For each frame from the queue, call `detector.load_image(frame)`, then `detector.detect_all_colors()`, and read the results from `detector.all_armors`.
7. If detection is poor, adjust camera exposure and gain, then tune `ArmorParam`: `brightness_threshold`, `light_min_area`, `light_max_ratio`, `armor_min_aspect_ratio`, `armor_max_aspect_ratio`.
8. If tracking is unstable, adjust `IOU_THRESHOLD` and `MAHAL_THRESHOLD` and check that the camera frame rate is steady.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/sweetorange5/dragon_vsion/blob/main/readme.md) | Overview, setup, usage snippets and tuning advice, in Chinese |
| [`requirements.txt`](https://github.com/sweetorange5/dragon_vsion/blob/main/requirements.txt) | Python dependency list; contents not reviewed |
| `.robomaster_ok!/dragon_vsion/have_zhu_shi/` | Commented version of the code; start here (path from the README) |
| `.robomaster_ok!/dragon_vsion/have_zhu_shi/moban.py` | Main vision code, commented version |
| `.robomaster_ok!/dragon_vsion/have_zhu_shi/connectok.py` | Camera connection module, commented version |
| `.robomaster_ok!/dragon_vsion/moban_okok.py` | Appears by name to be the uncommented counterpart of moban.py |
| `.robomaster_ok!/dragon_vsion/mvsdk.py` | Industrial camera SDK wrapper |
| `.robomaster_ok!/dragon_vsion/keyi_fps.py` | Purpose not explained in the README |
| [`.vidoe_material/`](https://github.com/sweetorange5/dragon_vsion/tree/main/.vidoe_material) | Probably video material, judging by the name; not described |
| [`old_time_10_29/`](https://github.com/sweetorange5/dragon_vsion/tree/main/old_time_10_29) | Probably an older version, judging by the name; not described |
| [`xyg/`](https://github.com/sweetorange5/dragon_vsion/tree/main/xyg) | Not described in the README |

## Good to know

- Detection steps: Gaussian blur, thresholding, morphology, light bar filtering, light bar pairing, number area extraction with enhancement, then template matching. No neural network is used; deep learning is listed as future work.
- Tracking matches targets using Mahalanobis distance, IOU, and size and angle scores, with SciPy linear assignment. Only the latest 5 features are kept per target to limit memory use.
- Camera capture and image processing run in separate threads linked by a queue. Gamma correction brightens dark numbers before matching.
- The README describes no distance or pose estimation, trajectory compensation, serial link or gimbal control. A team would need to add these for auto-aim. 3D positioning with several cameras is only a future idea.
- No measured frame rate, latency, detection range or accuracy is given.
- Capture depends on the HuaTeng Vision SDK. Another camera brand needs a new capture module that puts frames in the same queue.
- The README names no script to launch and does not say whether number templates are included. It tells users to prepare their own.
- License is unclear: the README says MIT and points to a LICENSE file, but no such file is in the top-level listing and GitHub reports no license.
- The repository was created and last changed on 2026-04-16. The README also lists `data11.yaml` as a configuration file, but it is not in the top-level listing.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
