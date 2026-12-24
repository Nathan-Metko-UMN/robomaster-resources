# LLM-Assisted Mobile Robot Task Planning: language-driven RoboMaster simulation in Webots

<!-- source: https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning -->
<!-- section: s1-ep/projects -->
<!-- about: LLM task planner for a simulated RoboMaster in Webots and ROS 2 Humble, with three validated skills, optional A* navigation and limited retries. -->

Python agent that turns plain-language requests into validated calls to three skills (go to a point, follow waypoints, stop) for a simulated RoboMaster robot in Webots. Built by one GitHub user as an interview assignment, with tests, sample logs and a Chinese PDF report. Simulation only.

[Repository](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning) · Python · license: not stated · last change 2026-09-16

## What you need

- Windows 11 with WSL2 Ubuntu 22.04.5 (author's setup)
- Python 3.10.12
- ROS 2 Humble
- Webots R2025a, Linux .deb installed inside WSL
- webots_ros2 2025.0.0
- webots_ros2_robomaster 2025.0.0 from MohismLab, plus its Google Drive mesh files
- Optional: API key for an OpenAI-style LLM endpoint
- Author's PC: Ryzen 7 7700, Radeon RX 9070 XT 16 GB, 32 GB RAM

## Build and run

1. Install ROS 2 and the Webots bridge: `sudo apt install -y ros-humble-desktop ros-humble-webots-ros2`. Install Webots with `sudo dpkg -i webots-R2025a.deb`, then `sudo apt --fix-broken install -y`.
2. Clone `https://github.com/MohismLab/webots_ros2_robomaster.git` and, inside it, run `gdown --folder 126Wyz2xYeYT01z5ilD1YH_fYc0rHBA_M` to get the protos and meshes.
3. Unzip `assets-R2025a.zip` into `~/.cache/Cyberbotics/Webots/assets`. See `docs/environment.md` for details and the WSL patch.
4. Copy `ros2_ws/src/robot_skills` to `~/ros2_ws/src/` (step not in the README). With ROS 2 sourced, in `~/ros2_ws` run `colcon build --symlink-install --packages-select robot_skills` and `source install/setup.bash`.
5. Set `export WEBOTS_HOME=/usr/local/webots`, run `unset TMPDIR`, then `ros2 launch webots_ros2_robomaster robot_launch.py`. Wait for the agent0 and agent1 connection messages.
6. In a second sourced terminal at the repository root, test without an API key: `python3 -m agent.main "Go to storage." --log logs/success_storage.jsonl`.
7. For a real LLM, copy `.env.example` to `.env`, set `OPENAI_BASE_URL`, `OPENAI_API_KEY` and `OPENAI_MODEL`, check with `python3 scripts/test_llm_api.py`, then add `--planner llm`.
8. Choose navigation with `--navigation-mode map` (A* path) or `--navigation-mode direct` (PID only). If the clone path differs, set `ROBOT_MAP_PATH` to the full path of `maps/break_room_supervisor_map.pgm`.

## Where things are

| Path | What is there |
|---|---|
| `agent/main.py` | Command-line entry point |
| `agent/task_agent.py` | Overall flow: plan, validate, execute, recover |
| `agent/planner.py` | Rule-based mock planner and optional LLM planner |
| `agent/validator.py` | Whitelist, schema, workspace and step-limit checks |
| `agent/registry.py` | Machine-readable skill list with JSON Schema |
| `agent/recovery.py` | Bounded retry and recovery rules |
| `ros2_ws/src/robot_skills/robot_skills/skills.py` | ROS 2 node that implements the three skills |
| [`scripts/`](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/tree/main/scripts) | Simulation start and stop, map building, keyboard control, API test, fake laser scan |
| [`maps/`](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/tree/main/maps) | Occupancy grid maps, including the default break room map |
| [`docs/`](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/tree/main/docs) | Architecture, environment setup and report source notes |
| [`RESULTS.md`](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/blob/main/RESULTS.md) | Experiment results and metrics; latest are in section 0 |
| [`report.pdf`](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/blob/main/report.pdf) | Full technical report in Chinese |

## Good to know

- The LLM only picks from three whitelisted skills. It cannot send velocity commands or run generated code. Plans are checked for length, schema, workspace bounds and preconditions before execution.
- Default motion limits are 2.25 m/s and 6.0 rad/s. The robot stops for obstacles within 0.15 m ahead, rejects gaps under 0.45 m, and steers away from walls closer than 0.30 m.
- After an obstacle stop it backs up 0.6 s, rotates 0.6 s and retries once. With the LLM planner, a navigation failure that outlasts its retries can trigger a new plan, 1 replan by default.
- Two fallbacks can change what you are testing: a missing key or failed API call switches to the mock planner with a warning, and a failed A* search switches to direct PID control.
- The README's example skill result shows 0.049 m position error after 7.81 s. Overall metrics are in `RESULTS.md`, which was not read for this note. The README also links a demo video.
- Navigation uses simulated GPS, compass and `/scan`. A real robot would need its own localization, a lidar and a driver that accepts velocity commands. No real-robot test is mentioned.
- Named places, workspace bounds (x -7 to 7, y -4 to 7) and the map fit one break room scene. Another scene needs new values and a map rebuilt with the export and build scripts in `scripts/`.
- It has no gimbal, shooter, auto-aim or referee system functions, so it is a task-planning example rather than competition robot code.
- No license is stated. The README does not list Python package dependencies, and one example uses the author's own `/mnt/d/...` path, which must be changed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
