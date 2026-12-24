# Code tour: RoboMatrix: voice-commanded task planning and VLA control for RoboMaster EP

<!-- source: https://github.com/Robo-Matrix/RoboMatrix -->
<!-- section: s1-ep/projects -->
<!-- about: ROS2 code for the RoboMaster EP that records gamepad demonstrations, plans spoken tasks with an LLM and runs each step through an external vision-language-action model. -->

ROS2 Python packages (Foxy, tested on Humble) for a PC linked to a DJI EP over WiFi. They record gamepad demonstrations, split a spoken task into steps with an LLM, and run each step with a vision-language-action (VLA) model. Research code: the planner client looks broken as shipped, and no model server was seen.

[Repository](https://github.com/Robo-Matrix/RoboMatrix) · license: MIT · commit `958e39e` of 2026-12-17

## How it runs

1. Data collection: `collect_data.launch.py` starts three nodes, `xbox_driver`, `teleoperation` and `data_collection`, with launch arguments `name`, `idx` and `dir`.
2. `xbox_controller.py`: `XBoxDriver` reads one gamepad with pygame and publishes `XBox360Controller` on `/joystick` at about 30 Hz. The POWER button shuts the node down.
3. `teleoperation.py`: `TeleOperationNode` turns `/joystick` into chassis speed, arm position and gripper commands through the RoboMaster SDK. It publishes camera, arm, servo, gripper and chassis data on `/.../raw/...` topics.
4. `data_collection.py`: once `/data_collection_start` is true (START button, per README), `_collect` samples at up to 30 FPS with a 0.05 s time tolerance. When the flag turns false or about 10,000 frames are stored, it writes one MP4 and one JSON file and exits.
5. Task execution, server side: `vla_service.py` builds `RobotInference`, which connects to the EP by serial number in `funcs.py` (`init_robot`), then offers `vla_service` and `audio_service`.
6. Task execution, client side: `core_loop` in `robomatrix_client.py` calls `audio_service`. The robot records 5 s of audio at 16000 Hz, and `audio2text.py` denoises it, adds 30 dB and sends it to AssemblyAI.
7. `robomatrix_client.py`: `split_task` asks `gpt-4o-mini` for numbered steps such as `<VLA>: Grasp the red cola can`. Grounding DINO 1.5 must then see the first step's object with a score above 0.5, or the client drops the task and records again.
8. The client sends each step to `vla_service`. In `inference_multistage.py`, `exec_vla_task` waits for ENTER, then repeatedly posts the camera image and prompt to `http://localhost:7893/process_frame`.
9. The model must answer with 7 integers: stage end, chassis x, y and yaw, arm x and y, gripper. `Decoder` in `funcs.py` maps tokens 1 to 5 from 256 bins to the ranges in `data_distribution.json`.
10. `exec_vla_task` rotates the chassis, translates it, moves the arm, then drives the gripper at power 20. It repeats until the stop token is 1 or a count of steady steps is reached.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/README.md) | Setup, SDK install and data collection steps in English |
| [`config.yaml`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/config.yaml) | Placeholders for the LLM, Grounding DINO and AssemblyAI keys |
| [`robomatrix_client/robomatrix_client/robomatrix_client.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_client/robomatrix_client/robomatrix_client.py) | Planner node: audio, LLM step splitting, object check, service calls |
| [`robomatrix_client/robomatrix_client/agent_skills.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_client/robomatrix_client/agent_skills.py) | `SKILLS` list given to the LLM |
| [`robomatrix_client/robomatrix_client/agent_propmts.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_client/robomatrix_client/agent_propmts.py) | `RULE_PROMPT`, an extra rule for the LLM |
| [`robomatrix_client/robomatrix_client/audio2text.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_client/robomatrix_client/audio2text.py) | `AudioProcessor`: noise reduction, gain and transcription |
| [`robomatrix_interface/srv/`](https://github.com/Robo-Matrix/RoboMatrix/tree/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_interface/srv) | `Vla.srv` and `Audio.srv`, the client-server interface (contents not shown) |
| [`robomatrix_server/robomatrix_server/vla_service.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_server/robomatrix_server/vla_service.py) | Service node and `main`, with the dataset folder, task name and model URL |
| [`robomatrix_server/robomatrix_server/resource/inference_multistage.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_server/robomatrix_server/resource/inference_multistage.py) | `RobotInference`: the perception and action loop for one skill |
| [`robomatrix_server/robomatrix_server/resource/funcs.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_server/robomatrix_server/resource/funcs.py) | `BaseRobotInference` (SDK connection, sensors, motion) and `Decoder` |
| [`robomatrix_server/robomatrix_server/resource/utils.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomatrix_server/robomatrix_server/resource/utils.py) | Logging, JSON, YAML and video helpers, plus dataset check, rename and copy tools |
| [`robomaster_driver/robomaster_ros/launch/collect_data.launch.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomaster_driver/robomaster_ros/launch/collect_data.launch.py) | Launch file for data collection only |
| [`robomaster_driver/robomaster_ros/robomaster_ros/teleoperation.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomaster_driver/robomaster_ros/robomaster_ros/teleoperation.py) | Gamepad control and sensor publishing (about 2,700 characters were not visible for this tour) |
| [`robomaster_driver/robomaster_ros/robomaster_ros/data_collection.py`](https://github.com/Robo-Matrix/RoboMatrix/blob/958e39e982c10e91b1263b76971e2c15498797e6/robomaster_driver/robomaster_ros/robomaster_ros/data_collection.py) | Episode recorder: MP4 video and JSON annotations |
| [`robomaster_driver/robomaster_msgs/msg/`](https://github.com/Robo-Matrix/RoboMatrix/tree/958e39e982c10e91b1263b76971e2c15498797e6/robomaster_driver/robomaster_msgs/msg) | Chassis, arm, servo and gripper messages |
| [`teleoperation/`](https://github.com/Robo-Matrix/RoboMatrix/tree/958e39e982c10e91b1263b76971e2c15498797e6/teleoperation) | `joystick_driver` (pygame gamepad node) and `joystick_msgs` |

## To run it on your robot

- `funcs.py`: replace the default robot serial number `sn` in `BaseRobotInference.__init__`. `RobotInference` does not pass one, so the default is always used. The connection type is `sta` (robot and PC on the same WiFi).
- `vla_service.py`: set `dataset_dir` (`~/RoboMatrixDatasetsDIY`), `task_name` (`skill_model_11_12`) and `url`. `<dataset_dir>/<task_name>/data_distribution.json` must hold the `arm` and `chassis` ranges. No script shown creates this file.
- Provide your own model server at `url`. It receives an `image` file plus `text` and `temperature` form fields, and must return JSON with a `response` string of 7 space-separated integers.
- `robomatrix_client.py` reads `src/config.yaml` relative to the current folder, so start it from a workspace that has the repository contents in `src`. Fill in the API keys there.
- `src/robomatrix_client/robomatrix_client/audios/task.wav` is a relative path used by server and client. Run both on one PC from the same folder, or change `self.audio_path`. Create the `audios` folder, which is not in the file list.
- Arm poses are fixed for the EP: `INIT_POS` (180, -70) and `FINAL_POS` (100, 100) in `teleoperation.py`, and `arm_init_pose` (180, -70) in `funcs.py`.
- Another gamepad may need new `BUTTON_NAME` and `AXIS_NAME` orders in `xbox_controller.py`. The stick and trigger dead zone is `_axis_threshold` = 0.1 in `teleoperation.py`.
- A competition robot without the DJI SDK needs new versions of `init_robot`, `chassis_move`, `arm_moveto`, `gripper` and the `_update_*` callbacks in `funcs.py`, and the same SDK calls in `teleoperation.py`.

## Worth reusing

- `xbox_controller.py` with `joystick_msgs`: a standalone ROS2 gamepad node. Needs pygame and one connected controller.
- `teleoperation.py`: example of publishing EP sensor and camera data to ROS2. Needs the RoboMaster SDK, `cv_bridge`, `pyquaternion` and `robomaster_msgs`.
- `data_collection.py`: records time-matched video and robot state per episode. Needs the `/raw/` topics, `robomaster_msgs`, `cv_bridge`, OpenCV and moviepy.
- Dataset tools in `utils.py`: `check_dataset`, `rename_dataset` and `create_dataset` compare, renumber and copy MP4 and JSON pairs. No robot or ROS2 needed, but the file imports OpenCV, moviepy and PyYAML.
- `AudioProcessor` in `audio2text.py`: cleans a recording and returns text. Needs pydub, noisereduce, scipy and an AssemblyAI key.
- `Decoder` in `funcs.py`: maps a 0 to 255 token to a physical value within a given range. It needs only numpy, but copy the class out, because `funcs.py` imports ROS2 and the RoboMaster SDK.

## Watch out

- The client cannot start as shown: `robomatrix_client.py` imports `META_SKILLS` and `TASK`, which `agent_skills.py` does not define, and `setup.py` points to a `main` module that is not in the file list.
- `agent_skills.py` lacks a comma after the `position` skill, so it merges with `release`. `<shooting>` is listed as a skill, but `exec_vla_task` ignores its `task` argument and has no shooting code.
- `teleoperation.py` imports `ChassisStatus`, but no `ChassisStatus.msg` is in the file list. Check this first if the node fails to import.
- Small moves are scaled up in `inference_multistage.py`: a decoded chassis step from 1 mm to just under 10 mm is multiplied by 10, so 9 mm becomes 90 mm while 10 mm stays 10 mm.
- `exec_vla_task` has no overall time limit or obstacle check. `position` and drawer prompts never build up the steady-step count, so they end only when the model sends stop token 1.
- Each step waits for ENTER in the server terminal. The service reports `success = True` even if the skill failed, so the client always goes on to the next step.
- If the network check fails, `run_proxy_command` is meant to run a shell script fetched over plain HTTP from an outside host. An invalid `check` argument makes it crash before the script runs. Remove this function.
- `_update_image` in `funcs.py` adds every frame to `self._images` and never clears it, so memory grows until the server stops. The client's 10-minute `exit_program` timer ends only its own thread, not the program.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
