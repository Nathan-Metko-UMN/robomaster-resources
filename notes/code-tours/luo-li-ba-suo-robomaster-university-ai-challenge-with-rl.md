# Code tour: RoboMaster AI Challenge with RL: 2D simulator and self-play PPO, I Hiter, 2022

<!-- source: https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL -->
<!-- section: autonomy/learning -->
<!-- about: 2D AI Challenge match simulator with self-play PPO training (LSTM, 1D convolution), a store of past opponents and a C++ path planner for scripted enemies. -->

Python training code and a 2D match simulator (`robomaster2D`) that teach a team of robots AI Challenge strategy with PPO, LSTM and 1D convolution. It runs on a PC, with a C++ path planner for simulated robots. The README reports up to 92% wins over a scripted opponent. The simulator core, PPO agent and training scripts were not visible.

[Repository](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL) · I Hiter (Harbin Institute of Technology) · 2022 · license: not stated · commit `ccc8248` of 2026-12-13 · [README notes](../repos/luo-li-ba-suo-robomaster-university-ai-challenge-with-rl.md)

## How it runs

1. Install: the README says to enter `robomaster2D/` and run `pip install -e .`. Running `RMUA_Env_for_RL.py` in `robomaster2D/robomaster2D/envs/` then lets you drive a robot by hand to test the simulator.
2. Training start: `scripts/` (3 files) and `elegantrl_dq/train/` (4 files) are the likely entry points, judging by folder names. Their code was not visible, apart from an empty `__init__.py`.
3. Wrap the simulator: `PreprocessEnv` in `elegantrl_dq/envs/env.py` calls `gym.make`, reads state size, `MultiDiscrete` action sizes, agent IDs and observation matrix shape, and returns one state per agent.
4. Run many matches: `VecEnvironments` in `elegantrl_dq/envs/env.py` starts one process per environment when `env_num` > 1. Pipes carry `step`, `reset`, `render`, `display_characters` and `stop`.
5. Build the input: `VecEnvironments.init` in `elegantrl_dq/envs/env.py` stacks past frames and past actions. State size becomes state size x `frame_stack_num` + sum of action sizes x `history_action_stack_num`.
6. Choose actions: `MultiAgentActorDiscretePPO` in `elegantrl_dq/agents/net.py` joins a linear layer on the state with a `Conv1d` branch, passes an optional LSTM or GRU, then uses one output head per action type.
7. Sample or replay: in `elegantrl_dq/agents/net.py`, `get_stochastic_action` samples, `get_deterministic_action` takes the highest score, and `get_logprob_entropy` recomputes log probabilities and entropy for stored actions.
8. Pick opponents: `ModelPool` in `elegantrl_dq/agents/model_pool.py` stores copies of past policies. `push_model` adds one and `pull_model` returns a random one. The code that calls it was not visible.
9. Scripted opponent: the README describes a behavior tree plus A* enemy. `path_planning/src/simulator_interface.cpp` exposes `set_goal`, `add_obstacle`, `update_pos`, `path_plan` and speed getters to Python.
10. Follow the path: `Navigation::navigation_path` in `path_planning/src/navigation.cpp` picks a look-ahead point, ramps speed and sets turn rate. It returns false within 0.05 m of the target point.

## Read in this order

| File | What is there |
|---|---|
| README (repository root) | Chinese notes: install step, reward and network findings, known bugs, self-play modes, rendering rules, links to the video and IEEE paper. |
| [`robomaster2D/robomaster2D/envs/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/envs) | The match simulator (16 files), including `RMUA_Env_for_RL.py`, the environment and manual test entry named in the README. Code not visible here. |
| [`robomaster2D/robomaster2D/envs/src/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/envs/src) | Simulator modules (4 files), with 6 more in `agents/`. Contents not visible here. |
| [`elegantrl_dq/envs/env.py`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/elegantrl_dq/envs/env.py) | `PreprocessEnv`, `VecEnvironments` and `get_gym_env_info`: the bridge between simulator and trainer, with frame and action stacking. |
| [`elegantrl_dq/agents/net.py`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/elegantrl_dq/agents/net.py) | Networks: `ActorPPO`, `ActorDiscretePPO`, `MultiAgentActorDiscretePPO`, and a version where actor and critic share layers. |
| [`elegantrl_dq/agents/model_pool.py`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/elegantrl_dq/agents/model_pool.py) | `ModelPool`, the store of past policies for self-play. |
| [`elegantrl_dq/train/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/elegantrl_dq/train) | Training code (4 files). Only the empty `__init__.py` was visible. |
| [`scripts/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/scripts) | Three files, not visible here. Look here first for the training and test commands. |
| [`scripts/results/models/2023-01-04_10-22-01/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/scripts/results/models/2023-01-04_10-22-01) | 130 files from one dated run, saved models by folder name. |
| [`robomaster2D/robomaster2D/path_planning/src/simulator_interface.cpp`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/path_planning/src/simulator_interface.cpp) | C functions called from Python. Converts simulator cm and degrees to planner meters and radians, and flips the y axis. |
| [`robomaster2D/robomaster2D/path_planning/src/navigation.cpp`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/path_planning/src/navigation.cpp) | Path follower: `navigation_path`, `calc_target_index` (look-ahead point) and `trapezoidal_plan` (speed profile). |
| [`robomaster2D/robomaster2D/path_planning/src/build_map.cpp`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/path_planning/src/build_map.cpp) | `Map::update_costs` spreads cost outward from obstacles. `ComputeCaches` precomputes cost by distance. |
| [`robomaster2D/robomaster2D/path_planning/src/main.cpp`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/path_planning/src/main.cpp) | Standalone planner demo with an OpenCV window. Esc quits. |
| [`robomaster2D/robomaster2D/path_planning/src/robot.cpp`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/ccc82482ab6c04ebc45cfadf04b810360f74e823/robomaster2D/robomaster2D/path_planning/src/robot.cpp) | A second planner wrapper, class `Robot` in namespace `hitsz_icra_simulator`. It replans when an obstacle blocks the path. |
| [`elegantrl/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/ccc82482ab6c04ebc45cfadf04b810360f74e823/elegantrl) | Copy of the general ElegantRL library with Isaac Gym tasks and assets, plus a few RoboMaster edits such as the logging project name. Most of it has nothing to do with RoboMaster. |

## To run it on your robot

- Real robot: the visible source has no ROS, serial or CAN link to a robot. You must write code that builds the same observation vector from real sensors and turns the discrete actions into robot commands.
- Field size: height is fixed at 448 cm in `simulator_interface.cpp` and 4.48 m in `robot.cpp`. The exported block map is a fixed 45 x 81 array, and `add_obstacle` divides coordinates by 5.
- Field map: `path_planning/src/main.cpp` loads `../icra2020.pgm` at 815 x 450 pixels, only to draw the demo window. The Python interface loads the planner's map with `plan.load_map`. The body of `load_map` was not visible.
- Robot motion: `navigation.cpp` uses `omiga_max_`, `a_max_` and look-ahead distance `Lfc`, whose values are not set in that file. The 0.006 s time step and 0.05 m goal tolerance are typed into the code.
- Another simulator: `elegantrl_dq/envs/env.py` expects a registered gym environment with `total_agents_ids`, `observation_matrix_shape`, `args`, `rewards` and `display_characters`, `reset(evaluation)`, and `pseudo_done` in the step info.
- Network input: `MultiAgentActorDiscretePPO` in `elegantrl_dq/agents/net.py` defaults to 6 channels, sequence length 30 and recurrent size 128. Match the first two to your observation matrix.
- Logging: `elegantrl/train/evaluator.py` sends runs to Weights & Biases project `Robomaster` under the account `dujinqi`. Change `entity` and `project`, or remove the `wandb.init` and `wandb_run.log` calls.

## Worth reusing

- `VecEnvironments` in `elegantrl_dq/envs/env.py`: parallel multi-agent environments with frame and action stacking. Needs gym, numpy, PyTorch and the attributes under porting. Remove the `robomaster2D` import.
- `MultiAgentActorDiscretePPO` in `elegantrl_dq/agents/net.py`: policy network for several discrete actions at once, with optional convolution and LSTM or GRU. Needs only PyTorch and numpy.
- `ModelPool` in `elegantrl_dq/agents/model_pool.py`: a short self-play opponent store that needs only numpy. Fix the index problem listed under surprises first.
- `Navigation::trapezoidal_plan` in `path_planning/src/navigation.cpp`: speed from start speed, end speed, maximum speed, acceleration and distance. Needs only the C++ math library.
- `Map` in `path_planning/src/build_map.cpp`: obstacle inflation on a grayscale image. Needs OpenCV and its header, which was not visible.

## Watch out

- No license is stated for the project. `elegantrl/envs/utils_OLD/parse_task.py` has an NVIDIA header that prohibits use or distribution without an express license agreement, so do not copy that folder.
- There are two training libraries. `elegantrl_dq/` imports `robomaster2D`. In `elegantrl/`, `train/run.py` passes arguments that visible agents such as `AgentDQN` and `AgentA2C` do not accept.
- `Arguments` in `elegantrl/train/config.py` sets `if_remove = True`, so `init_before_training` deletes the run folder `cwd` and everything in it without asking.
- `ModelPool` in mode 1 deletes old models but never lowers `model_num`. `pull_model` can then pick an index past the end of the list and crash, depending on `capacity` and `delta_historySP`.
- With recurrence on, `get_logprob_entropy` in `MultiAgentActorDiscretePPO` passes the matrix input only if `if_use_cnn` is true. Using `if_use_conv1D` alone fails there, so set both.
- `navigation_path` in `navigation.cpp` has its empty-path check commented out, and limits turn rate only in the positive direction. Add both checks before using it on hardware.
- `set_goal` in `simulator_interface.cpp` is declared `int` but returns nothing, which is undefined behavior in C++. Make it `void` if you rebuild the library.
- README warnings: pygame rendering does not work with multi-process environments, the evaluation process may exhaust memory in long runs, and damage counts can be wrong when several hits kill at once.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
