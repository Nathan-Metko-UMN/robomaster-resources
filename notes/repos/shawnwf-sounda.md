# sounda: voice and vision-language control for a RoboMaster S1 on Jetson Orin Nano

<!-- source: https://github.com/shawnwf/sounda -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 package for a RoboMaster S1 on Jetson Orin Nano with offline speech, online Qwen-VL, YOLOv8-nano obstacle avoidance and a behavior tree. -->

ROS 2 package that lets a DJI RoboMaster S1 take spoken commands, query the online Qwen-VL model, avoid obstacles, follow people and patrol. It drives the S1 over CAN. The README calls it version 5.0.0 and marks every node as working, with measured memory use for each. No team is named.

[Repository](https://github.com/shawnwf/sounda) · Python · license: not stated · last change 2026-03-29

## What you need

- DJI RoboMaster S1, controlled over CAN
- NVIDIA Jetson Orin Nano Super 8GB
- USB microphone and speaker
- CSI or USB camera
- 2 GB or more of storage (audio models take 430 MB)
- Ubuntu 22.04 with JetPack 6.x (L4T 36.x), CUDA 12.6
- ROS 2 Humble, Python 3.10
- PyTorch 2.5.0a0 Jetson wheel, torchvision, sherpa-onnx (1.12.34+cuda measured), ultralytics, py-trees, sounddevice, requests
- Internet access and an Alibaba Cloud Bailian API key for Qwen-VL

## Build and run

1. Follow `docs/AI_FRAMEWORKS_CUDA_BUILD.md`: install the Jetson PyTorch wheel, run `pip3 install nvidia-cusparselt-cu12`, set `LD_LIBRARY_PATH`, then build torchvision and sherpa_onnx with CUDA.
2. Install the rest: `pip install py-trees ultralytics sherpa-onnx sounddevice requests`. Check afterwards that the CUDA build of sherpa_onnx is still the one in use.
3. Build the CAN driver: `cd ~/sounda/robomaster_sdk_can && bash build.sh`
4. Download the speech models: `python3 ~/sounda/s1_vlm_robot/scripts/download_audio_models.py`
5. Set the key with `export BAILIAN_API_KEY=your-api-key` or edit `api_proxy/config.json`. Run `./start_proxy.sh` in `api_proxy/`, then check it with `curl http://localhost:8080/health`.
6. In `ros2_ws/`: `source /opt/ros/humble/setup.bash`, then `colcon build --packages-select s1_vlm_robot`, then `source install/setup.bash`
7. Start everything: `ros2 launch s1_vlm_robot s1_vlm_robot_qwen.launch.py`
8. To leave parts out, add `use_behavior_tree:=false` or `use_obstacle_detection:=false` to the launch command.

## Where things are

| Path | What is there |
|---|---|
| `docs/AI_FRAMEWORKS_CUDA_BUILD.md` | CUDA build guide for the AI frameworks; the README marks it as required reading |
| [`QUICK_START.md`](https://github.com/shawnwf/sounda/blob/main/QUICK_START.md) | Quick start guide |
| [`BUILD_AND_DEPLOY_GUIDE.md`](https://github.com/shawnwf/sounda/blob/main/BUILD_AND_DEPLOY_GUIDE.md) | Build and deployment guide |
| `s1_vlm_robot/nodes/behavior_tree_node.py` | 10 Hz py_trees decision node; its actions are in the behaviors/ folder beside it |
| `s1_vlm_robot/nodes/audio_node.py` | Wake word, speech recognition and speech synthesis |
| `s1_vlm_robot/nodes/obstacle_detector.py` | YOLOv8-nano obstacle detection |
| `s1_vlm_robot/nodes/qwen_vlm_node.py` | Qwen-VL requests; vlm_parser_node.py beside it parses the JSON replies |
| `s1_vlm_robot/nodes/s1_control_node.py` | S1 control over CAN |
| `s1_vlm_robot/config/` | behavior_config.yaml for the behavior tree and vlm_prompt.yaml for the model prompt |
| `s1_vlm_robot/launch/s1_vlm_robot_qwen.launch.py` | Launch file for the full system |
| [`api_proxy/`](https://github.com/shawnwf/sounda/tree/main/api_proxy) | Local proxy that forwards requests to the Bailian API |
| [`robomaster_sdk_can/`](https://github.com/shawnwf/sounda/tree/main/robomaster_sdk_can) | RoboMaster CAN driver, credited to the University of Cambridge |

## Good to know

- The behavior tree ranks emergency avoidance first, then tasks from the language model, then follow, patrol or idle. An obstacle within 50 cm interrupts any task and makes the robot back up and turn.
- Reported memory use is about 2.5 GB in total: audio 1300 MB, YOLO 660 MB, camera 230 MB, behavior tree 120 MB, Qwen-VL node 120 MB, parser and control 55 MB each. About 1.4 GB stays free.
- The Jetson shares its 8 GB between CPU and GPU, and `nvidia-smi` does not list GPU processes separately. The README says to monitor with `ps aux`, `top` or `/proc/meminfo`.
- Reported timing: wake word 30-50 ms, YOLO about 30 ms, emergency avoidance under 100 ms, speech synthesis 0.5-1 s, voice command to action about 2-4 s.
- Speech recognition and synthesis run offline, but Qwen-VL is an online service, so model-driven commands need a network connection.
- Wake words are `sounda`, `songda` and `sangda`, plus four Chinese variants. All command examples are in Chinese; the README does not say whether English commands work.
- Paths are inconsistent: some commands use `~/sounda`, others `~/Documents/sounda`, and `LD_LIBRARY_PATH` contains `/home/shawn`. Adjust them to your machine.
- The README does not explain how to wire the Jetson to the S1 CAN bus or name a CAN adapter. It also covers no competition functions such as auto-aim or the referee system.
- No license is stated. The repository was created and last changed on 2026-03-29 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
