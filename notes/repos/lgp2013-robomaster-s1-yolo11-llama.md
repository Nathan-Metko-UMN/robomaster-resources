# RoboMaster S1 YOLO11 + local llama.cpp demo: person follow, gestures, LLM action choice

<!-- source: https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama -->
<!-- section: s1-ep/projects -->
<!-- about: Python demo for the DJI RoboMaster S1 that follows people with YOLO11, reads hand gestures and lets a local LLM suggest actions from a safe fixed list. -->

PC-side Python demo for the DJI RoboMaster S1 by GitHub user lgp2013. It reads the S1 camera, detects people with YOLO11 and hand gestures with MediaPipe, and asks a local LLM to pick an action from a fixed list. Includes a desktop dashboard and a web debug page. No team or competition robot is named.

[Repository](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama) · Python · license: not stated · last change 2026-06-05

## What you need

- DJI RoboMaster S1 reachable through the RoboMaster Python SDK
- Windows PC with a desktop session (OpenCV windows are used)
- Python; the README describes a global Python 3.8 install
- Ultralytics YOLO11 with `yolo11n.pt` weights
- OpenCV
- MediaPipe Hands for gestures
- llama.cpp server with an OpenAI-compatible API and a GGUF model
- `requests` and the other packages in `requirements.txt`

## Build and run

1. Install packages in the project folder: `python -m pip install -r requirements.txt`. The README adds a Tsinghua (China) pip mirror with `-i`; it is only a download source.
2. Edit `config.py`: set `LLM_BASE_URL` and `LLM_MODEL` to your own server, and `ROBOT_CONN_TYPE` to `sta` (shared network) or `ap` (PC joined to the robot hotspot, robot usually at 192.168.2.1).
3. Raise the chassis off the ground or use a clear open area for the first run.
4. Start the llama.cpp server, check that `/v1/models` answers, then run `python test_llm_api.py`.
5. Check camera and detection with `python test_s1_camera_yolo.py`. The first run may download `yolo11n.pt`; if that fails, place the file in the project folder by hand. Press `q` to quit.
6. Run `python s1_yolo_gimbal_follow.py` to turn the gimbal toward the person with the highest confidence.
7. Run `python s1_yolo_llm_agent.py` for the gesture and LLM agent with dashboard. Keys: `q` quit, `s` stop, `m` toggle automatic driving, `r` center the gimbal.
8. Run `python s1_web_debug.py` and open `http://127.0.0.1:5000` for video, manual control and following a locked person. Flask is not needed.

## Where things are

| Path | What is there |
|---|---|
| [`config.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/config.py) | Connection type, LLM address and model, YOLO settings, speeds, safety limits, follow distance thresholds |
| [`s1_yolo_llm_agent.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/s1_yolo_llm_agent.py) | Full agent: camera, YOLO, gestures, LLM request, safety filter, dashboard |
| [`s1_yolo_gimbal_follow.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/s1_yolo_gimbal_follow.py) | Simpler example: gimbal follows a detected person, no LLM |
| [`s1_web_debug.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/s1_web_debug.py) | Web server for video, manual control, person lock and follow |
| [`templates/`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/tree/main/templates) | HTML page for the web debug tool |
| [`gesture_detector.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/gesture_detector.py) | Hand gesture detection |
| [`gesture_action_mapper.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/gesture_action_mapper.py) | Mapping from gestures to suggested actions |
| [`dashboard.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/dashboard.py) | Desktop dashboard display |
| [`test_llm_api.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/test_llm_api.py) | Test of the llama.cpp connection |
| [`test_s1_camera_yolo.py`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/test_s1_camera_yolo.py) | Test of the S1 camera with YOLO11 |
| [`person_follower/`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/tree/main/person_follower) | Folder not explained in the README |
| [`requirements.txt`](https://github.com/lgp2013/RoboMaster-S1-YOLO11-llama/blob/main/requirements.txt) | Python package list |

## Good to know

- The LLM only suggests one of 9 actions: stop, 4 gimbal moves, 2 turns, forward, backward. `SafetyGuard` makes the final choice, speeds are fixed in `config.py`, and the shooter is never controlled.
- By default `AUTO_MOVE_ENABLED = False`, so the agent turns forward and backward into stop. The `m` key switches this at runtime. If enabled, forward moves are limited to 0.3 s with a 0.8 s cooldown, and only within a set range of person box sizes.
- The web page's follow mode does drive the chassis forward and backward at low speed, aiming for about 1 to 2 m from the person. Start with the robot 1 to 2 m away and no obstacles in front or behind.
- There is no obstacle sensing. Distance is estimated from the share of the image the person's box fills: below 0.055 counts as far, above 0.18 as near. These values need tuning for the room, camera angle and person's height.
- Locking a person saves a full frame and a cropped photo to `media_locked_people/`. The person is then matched again by color histogram. The README gives no accuracy, frame rate or latency figures.
- Following works only on the YOLO class `person`. The README describes no armor plate detection, auto-aim, referee system link or embedded control code.
- The README contains the author's own Windows paths, IP addresses and robot serial number. Replace them with yours.
- For failed SDK connections the README calls `diagnose_sdk_connectivity.py` from the parent folder, but that script is not in the file list. It says unreachable ports 40923 and 20020 mean the S1's PC SDK service is not open, without explaining how to open it.
- No license is stated, so reuse terms are unknown. The repository was created 2026-06-03 and last changed 2026-06-05.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
