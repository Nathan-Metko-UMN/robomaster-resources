# IntelligentUAVChampionship2025_FLM: RMUA drone racing stack, Fly me2the Moon (BIT)

<!-- source: https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS Noetic autonomous drone racing stack for DJI's RMUA simulator race, with acados MPC control, by Fly me2the Moon of Beijing Institute of Technology. -->

ROS Noetic software that flies a simulated drone through DJI's autonomous drone race (RMUA) in the RoboMaster AirSim simulator. Written by team Fly me2the Moon, Beijing Institute of Technology. It is working team code marked for internal use, with notes rather than a full manual.

[Repository](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM) · C · Fly me2the Moon (Beijing Institute of Technology) · 2025 · license: see repository · last change 2026-03-15 · **[Code tour](../code-tours/bit-fly-me2the-moon-intelligentuavchampionship2025-flm.md)**

## What you need

- ROS Noetic (`ros-noetic-desktop-full`) and `python3-catkin-tools`
- RoboMaster IntelligentUAVChampionshipSimulator (separate repository)
- NVIDIA GPU driver, Docker and `nvidia-container-toolkit`
- acados, built with OpenMP, qpOASES and OSQP enabled
- Python 3 for the state machine script

## Build and run

1. Install and start the simulator from `https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator`.
2. Install Docker, `nvidia-container-toolkit` and ROS Noetic with the commands in `README.md`.
3. Configure acados with `cmake .. -DACADOS_WITH_OPENMP=ON -DACADOS_WITH_QPOASES=ON -DACADOS_WITH_OSQP=ON`.
4. Build the `flm_dev` workspace. The first build fails because the AirSim messages are not in the ROS environment yet; run `source flm_dev/devel/setup.bash` and build again.
5. Start the acados controller: `roslaunch uav_control control_robomaster_ac.launch`.
6. Start the planner: `roslaunch ipc ipc_robomaster.launch`.
7. Run `state_machine_robomaster.py` from `flm_dev/src/state_machine/scripts/` with `python3`. The README uses an absolute path under `/home/fractal/`; replace it with yours.
8. For submission, build an image with `docker build -t basic_dev .` and export it with `docker image save [image:TAG] > test.tar`.

## Where things are

| Path | What is there |
|---|---|
| [`startup_flow.md`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/startup_flow.md) | Startup guide; read first. The README link points to `docs/`, but the file is at the top level |
| [`README.md`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/README.md) | Setup commands, launch order, ROS topics and drone parameters |
| [`flm_dev/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/with_SUPER/flm_dev) | Main ROS workspace |
| `flm_dev/src/state_machine/scripts/state_machine_robomaster.py` | State machine script, started last |
| [`tracker_mpc_robomaster.c`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/tracker_mpc_robomaster.c) | C source at the top level; by its name, the MPC tracker |
| [`setup.bash`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/setup.bash) | Environment setup script; contents not described |
| [`CMakeLists.txt(docker)`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/CMakeLists.txt%28docker%29) | By its name, the CMake file for the Docker build |
| [`LICENSE`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/with_SUPER/LICENSE) | License text; GitHub does not recognize it as a standard license |

## Good to know

- The index entry lists ROG-Map and SUPER planning, acados MPC down to rotor PWM, FAST-LIO, and YOLOv8 gauge and button detection, and says the team was RMUA 2025 runner-up. The README explains none of these and gives no performance figures.
- A commented-out older sequence in the README also calls the takeoff service `/airsim_node/drone_1/takeoff` and starts `roslaunch fast_lio_sam mapping_mid360_robomaster.launch` for localization. The current three steps omit both. The default takeoff point is number 3.
- Simulated drone: mass 0.9 kg, motor to center 0.18 m, inertia Ixx 0.00469, Iyy 0.00693, Izz 0.01042 (units not given), maximum rotor speed 11079.03 rpm. Another drone needs its own values in the controller.
- Simulator inputs include front and rear stereo cameras, IMU, lidar and GPS with error. Commands go out as body-frame velocity or rotor PWM, in the order front right, rear left, front left, rear right.
- The competition server opens only the topics named in the rule manual. Others, such as the true pose topic `/airsim_node/drone_1/debug/pose_gt`, are for debugging.
- The submitted image must start its program by itself, must not use a GUI, and must not set `ROS_IP` or `ROS_MASTER_URI`, or the server cannot connect to it.
- The Docker section describes a `basic_dev` folder in `IntelligentUAVChampionshipBase`. That folder is not in this repository's top level, so the steps need adapting to `flm_dev`.
- The README does not give the workspace build command, the acados version or the full dependency list. Check `startup_flow.md` for these.
- GitHub reports the license as NOASSERTION. Read `LICENSE` before reusing code. The last change was 2026-03-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
