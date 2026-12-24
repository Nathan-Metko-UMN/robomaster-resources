# RMAI2020-Decision: AI Challenge 2v2 decision module, Team Neurons (CASIA), 2020

<!-- source: https://github.com/DRL-CASIA/RMAI2020-Decision -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS C++ decision module for 2v2 autonomous infantry in the 2020 AI Challenge, combining a behavior tree with a neural network policy run in PyTorch C++. -->

ROS C++ decision package for the autonomous infantry robots of the 2020 RoboMaster AI Challenge (2v2), by Team Neurons, Institute of Automation, Chinese Academy of Sciences. It picks each robot's next action with a behavior tree or a trained neural network. The README shows it in simulation and on real robots.

[Repository](https://github.com/DRL-CASIA/RMAI2020-Decision) · C++ · Neurons (Institute of Automation, Chinese Academy of Sciences) · 2020 · license: MIT · last change 2020-08-27

## What you need

- NVIDIA Jetson Xavier onboard computer, JetPack 4.2.2
- Ubuntu 18.04 or 16.04
- ROS Kinetic (listed for Ubuntu 16.04) and the RoboRTS dependencies
- CUDA 10.0 and cuDNN 7.3.1
- TensorRT 5.0.3
- OpenCV 3.3.1
- PyTorch C++ 1.1.0 (built from source) and Torchvision 0.3.0
- Robot sensors: industrial camera, lidar, rear USB camera (models shown only in an image)

## Build and run

1. Get PyTorch: `git clone -b v1.1.0 https://github.com/pytorch/pytorch.git`, then inside it `git submodule sync` and `git submodule update --init --recursive`.
2. In PyTorch's `CMakeLists.txt` set `BUILD_TORCH` ON, `BUILD_BINARY` ON and `BUILD_PYTHON` OFF.
3. Build and install PyTorch: `mkdir build && cd build && cmake .. && make -j8 && sudo make install`.
4. Clone this repository and enter the ROS workspace `RoboRTS_decision/`. The README's clone command uses the name `DRL-CASIA/Decision`, not the present repository name.
5. In `src/roborts_decision/example_behavior/nn_behavior.h`, change the path in `torch::jit::load` to your local `weights/agent_model.pt`.
6. Run `catkin_make`. Later, rebuild only this package with `catkin_make --pkg roborts_decision -j8`. For protobuf or PyTorch errors, the README says to put the libtorch v1.1.0 files into the PyTorch folder.
7. Single robot test: `roslaunch roborts_bringup roborts.launch`, then `rosrun roborts_decision decision_node`.
8. Two robot test: `roslaunch roborts_bringup multi_stage.launch`.

## Where things are

| Path | What is there |
|---|---|
| [`RoboRTS_decision/`](https://github.com/DRL-CASIA/RMAI2020-Decision/tree/master/RoboRTS_decision) | ROS workspace; the decision package is in src/roborts_decision, and the paths below are relative to that package |
| `behavior_tree/` | Behavior tree node, state and run classes |
| `blackboard/blackboard.h` | Blackboard: the input data for the decision framework |
| `blackboard/communication.h` | Messages between friendly robots |
| `example_behavior/` | Behaviors: ambush, attack, chase, escape, patrol, search, go to goal, shield buff and others |
| `example_behavior/nn_behavior.h` | Neural network policy; holds the model path you must edit |
| `executor/` | Chassis and gimbal task executors |
| `config/` | Separate prototxt files for the four robots (red/blue, master/wing), plus decision.prototxt |
| `proto/decision.proto` | Definition of the strategy parameters |
| `decision_node.cpp` | Source for the node started in the single robot test |
| red_master.cpp, red_wing.cpp, blue_master.cpp, blue_wing.cpp | One source file per robot role |

## Good to know

- Two decision methods: a hand-written behavior tree (chase, shoot, reload, take buffs) and a policy from multi-agent reinforcement learning, trained against a built-in scripted AI with rewards for winning and for health difference.
- The authors call the rules easier to explain and more stable, but unable to improve by themselves. The learned policy adapts but needs long training and is less stable. They used learning to find attack strategies, then approximated those with rules.
- Three simulators are described: StarCraft for strategy training, PyGame for end-to-end control training and Gazebo for checking. Stage also appears in the pictures. The README gives no training steps, and the top level has no separate training folder.
- This is only the decision layer. It expects robot states, health and positions from perception, and localization and planning from the rest of a RoboRTS-style stack.
- The README gives no win rates, timing or other measured results, only pictures of simulation and real robot tests.
- It is written for the AI Challenge, where robots are fully autonomous. For a RMUC or RMUL sentry, expect to replace the map positions, match rules, buff logic and robot roles.
- `reload_behavior.h` is described in the README as an outer ring patrol, not ammo reloading, so check the code before relying on file names.
- The software is from 2020 (last change 2020-08-27) and tied to ROS 1 and PyTorch 1.1.0. Plan porting work for a current Jetson or ROS 2.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

## Known problems and fixes

- **Building the decision module stops at about 85% with many missing packages** Install all RoboRTS ROS dependencies first (RoboRTS tutorial, setup_on_manifold2 page). On Ubuntu 18 with ROS Melodic, replace every kinetic with melodic in the install commands and run them line by line to spot missing packages. Suggested, not confirmed. ([issue 1](https://github.com/DRL-CASIA/RMAI2020-Decision/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
