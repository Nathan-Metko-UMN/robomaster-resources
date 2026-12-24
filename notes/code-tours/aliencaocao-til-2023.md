# Code tour: TIL-2023: RoboMaster maze robot with vision and speech AI (10000SGDMRT, 2023)

<!-- source: https://github.com/aliencaocao/TIL-2023 -->
<!-- section: s1-ep/projects -->
<!-- about: Python code that drives a DJI RoboMaster robot through a maze, matches plushies by camera and recognizes speech and speakers; model weights are not included. -->

Python program on a CUDA PC that drives a DJI RoboMaster robot through a maze, finds a target plushie by camera and identifies speakers from audio. The README says it won the 2023 final. Model weights are not included, so it does not run as cloned. The planner source and part of the main loop were not shown for this tour.

[Repository](https://github.com/aliencaocao/TIL-2023) · 10000SGDMRT (Hwa Chong Institution) · 2023 · license: AGPL-3.0 · commit `ae48944` of 2024-05-30

## How it runs

1. Start-up, `Robot/autonomy.py`: `main()` connects with `robot.initialize(conn_type="ap")`, sets mode `chassis_lead`, then builds `CVService`, `ASRService`, `SpeakerIDService`, `LocalizationService` and `ReportingService`.
2. Map and planner, `Robot/autonomy.py`: `loc_service.get_map()` returns a `SignedDistanceGrid` that goes to `MyPlanner` (waypoint spacing 0.4 m, robot radius 0.17 m). 20 pose reads warm up a `SimpleMovingAverage` filter.
3. First goal, `Robot/autonomy.py`: `rep_service.start_run()` returns x, y and heading. `planner.plan()` returns a waypoint list, which is reversed so `pop()` gives the nearest one.
4. Main loop, `Robot/autonomy.py`: each pass reads `loc_service.get_pose()`. Optical flow, speed estimation and outlier rejection exist but are switched off; stuck detection is on (15 s inside 0.1 m).
5. Driving, `Robot/autonomy.py`: `PIDController` turns distance and heading error into speeds, capped at 0.3 m/s forward. Above a heading error limit of 10 to 25 deg, set from wall clearance, the robot only rotates.
6. Photo, `do_cv()` in `Robot/autonomy.py`: stops the chassis, waits 15 s, grabs one 720p frame, calls `cv_service.predict()` and sends the result with `rep_service.report_situation()`.
7. Vision, `Robot/cv_service.py`: crops the frame, runs the InternImage detector (score above 0.9), compares each box with the suspect and hostage photos using SOLIDER-REID, and returns `suspect`, `hostage` or `none` (distance limit 1.0).
8. Speaker ID, `SpeakerIDService` in `Robot/nlp_service.py`: takes two clips, denoises with FRCRN and DeepFilterNet3, classifies 3 s pieces with M2D, and returns the clip and opponent member (of 4) with the highest score.
9. Speech to text, `ASRService` in `Robot/nlp_service.py`: runs wav2vec2-conformer, applies LanguageTool corrections and looks for spoken digits. If a clip has none, a Levenshtein fallback looks for the closest word, but its indexing is wrong.
10. End, `Robot/autonomy.py`: calls `rep_service.end_run()`, sends zero speed, closes the robot and stops the LanguageTool Java process. The checkpoint logic between tasks is in the part not shown.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/README.md) | Contest rules, scores, and the approach for each model and for localization, path planning and movement |
| [`Robot/autonomy.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/autonomy.py) | Main program: settings, model paths, start-up, main loop, waypoint driving, photo task |
| [`Robot/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot) | Also holds the `planner` module with `MyPlanner`, imported by `autonomy.py` (source not shown) |
| [`Robot/cv_service.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/cv_service.py) | `CVService`: plushie detection plus re-identification |
| [`Robot/nlp_service.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/nlp_service.py) | `SpeakerIDService` and `ASRService` |
| [`Robot/mock_services.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/mock_services.py) | Stand-in services with fixed answers for simulator use |
| [`Robot/sim_cfg.yml`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/sim_cfg.yml) | Simulator settings: map file, scale 0.01, ports, start pose, task locations, proxy to the real localization server |
| [`Robot/optical flow static.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/optical%20flow%20static.py) | Small optical flow test on one still image |
| [`Robot/finals run archive/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/Robot/finals%20run%20archive) | 4 files archived from the finals (contents not shown) |
| [`CV/InternImage/detection/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/CV/InternImage/detection) | Detector code: `train.py`, `deploy.py`, configs and the `ops_dcnv3` CUDA extension |
| [`CV/InternImage/detection/work_dirs/cascade_internimage_l_fpn_3x_coco_custom/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/CV/InternImage/detection/work_dirs/cascade_internimage_l_fpn_3x_coco_custom) | Full config of the detector used in the finals, one class: `plushie` |
| [`CV/SOLIDER-REID/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/CV/SOLIDER-REID) | Re-identification code; `config/defaults.py` holds the default settings, and the robot program loads `TIL.yml` |
| [`CV/utils/extract-predicted-bboxes.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/CV/utils/extract-predicted-bboxes.py) | Cuts detected boxes out of test images to build the re-identification gallery |
| [`CV/Yolo-to-COCO-format-converter/main.py`](https://github.com/aliencaocao/TIL-2023/blob/ae489441074876bbac6557cff4f7adce47a3e6a8/CV/Yolo-to-COCO-format-converter/main.py) | Converts YOLO label files to one COCO JSON file |
| [`ASR/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/ASR) | Speech-to-text training, model config and submissions |
| [`SpeakerID/`](https://github.com/aliencaocao/TIL-2023/tree/ae489441074876bbac6557cff4f7adce47a3e6a8/SpeakerID) | M2D speaker classifier plus the FRCRN and DeepFilterNet3 denoisers |

## To run it on your robot

- `Robot/autonomy.py`: needs the contest `tilsdk` services. `LocalizationService` (localhost:5567) goes through the simulator, which forwards to the real server; `ReportingService` is 172.16.118.20:5501. Replace both with your own.
- `Robot/autonomy.py`: motion uses the DJI `robomaster` SDK call `robot.chassis.drive_speed(x, z)`. A custom competition robot needs its own chassis and camera interface here.
- `Robot/autonomy.py`: set `ROBOT_RADIUS_M` (0.17), `path_opt_max_safe_dist_cm` (24) and `astargrid_threshold_dist_cm` (15) for your robot size and aisle width. The noted robot size is 0.390 x 0.245 m.
- `Robot/autonomy.py`: retune `PIDController` gains Kp=(0.25, 0.2), Ki=(0.1, 0.0), Kd=(0, 0), the 0.3 m/s cap and `REACHED_THRESHOLD_M` (0.3 m; half that for the last waypoint).
- `Robot/autonomy.py`: the crop (100 px top, left and right, 280 px bottom) assumes this camera view at 720p. `FLOW_PIXEL_TO_M_FACTOR` (0.000694 m/pixel) is also camera-specific; optical flow is off and its x and y means look swapped.
- `Robot/autonomy.py`: change the model paths, both reference photo paths and `current_opponent`. Paths are relative, so run it from `Robot/`. `Robot/nlp_service.py` also fixes 32 speaker classes and 4 members per team.
- `CV/InternImage/detection/configs/_base_/datasets/`: `data_root` points to `/home/alc/TIL-2023/...` and the only class is `plushie`. Change both, and `num_classes` in the model config, to train on other objects.
- `Robot/sim_cfg.yml`: change `map_file`, `image_file` (an absolute path on the team's PC), `proxy_host`, the ports and the task positions.

## Worth reusing

- Waypoint follower in `Robot/autonomy.py`: turn in place, then drive, with a heading limit computed from wall clearance. Needs a pose source, a planner clearance function and `PIDController` from `tilsdk`.
- `Robot/cv_service.py`: detect, crop, then match against reference photos. Needs mmdet, the compiled `DCNv3` extension, SOLIDER-REID and trained weights.
- Denoising chain in `SpeakerIDService` (`Robot/nlp_service.py`): FRCRN, peak normalization, DeepFilterNet3, resample to 16 kHz. Needs modelscope, `df`, pyloudnorm, soundfile and librosa.
- `CV/Yolo-to-COCO-format-converter/main.py`: label converter. Fix first: an image with no label file does not advance `image_id`, so the next image reuses its ID. Needs OpenCV, numpy and imagesize.

## Watch out

- Model weights are missing; the README says to email the author for them. `Robot/data/imgs/`, which should hold the suspect and hostage photos, is not in the file list either.
- Setting `SIMULATOR_MODE = True` in `Robot/autonomy.py` is not enough: `do_cv()` passes 6 arguments to `predict()` but the mock `CVService` accepts 2, and the code uses port 5566 while `Robot/sim_cfg.yml` sets 5567.
- `Robot/autonomy.py` runs `eval()` on text from the scoring server. Use this only on a trusted network, or replace it with a safe parser.
- If no path to the first goal exists, `Robot/autonomy.py` shrinks the robot radius to 2/3 but does not replan in that branch. `path` stays `None` unless the hidden part of the loop handles it.
- `SpeakerIDService` has rules written for two named 2023 teams, PALMTREE and TOMATOFARMER. On any error it returns a random opponent member, so a failure looks like a normal answer.
- The digit fallback in `ASRService` is broken: it mixes up digit and word positions from `np.where()`. With a single closest match it raises an error, so `predict()` returns `None`. Rewrite it before reuse.
- The detector needs an NVIDIA GPU: `ops_dcnv3/setup.py` stops without CUDA, and the CPU functions only raise an error. `ASRService` needs Java for LanguageTool and runs `chmod` on `./ffmpeg` at start-up, so it expects Linux.
- The repository is AGPL-3.0, which has source-sharing terms. The InternImage files carry their own MIT notice. Check the license of each bundled project before copying code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
