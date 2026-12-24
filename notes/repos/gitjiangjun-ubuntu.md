# Autonomous drone racing simulator v1.1.1 (Intelligent UAV Championship): ROS wrapper

<!-- source: https://github.com/gitjiangjun/ubuntu -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS Noetic wrapper and setup guide for the Intelligent UAV Championship drone racing simulator v1.1.1, with RGB-D, stereo and IMU data; the simulator is a separate download. -->

ROS Noetic wrapper and setup guide for a drone racing simulator that covers three contest events in one download. It provides RGB-D, stereo, FPV and IMU data and accepts control commands. The simulator itself is a separate download. The uploader's team is not stated.

[Repository](https://github.com/gitjiangjun/ubuntu) · C++ · 2022 · license: MIT · last change 2022-10-21

## What you need

- Linux PC with ROS Noetic (`ros-noetic-desktop-full`)
- Recommended: a second PC with Windows to run the simulator
- `python3-catkin-tools`
- `ros-noetic-mavros` and `ros-noetic-mavros-extras`
- `ros-noetic-tf2-sensor-msgs`
- Eigen 3 headers, copied to `/usr/include/Eigen`
- Simulator v1.1.1 archive for Windows or Linux
- Docker, if the wrapper cannot connect to its own server

## Build and run

1. On the Linux PC, clone the repository and install ROS Noetic: `sudo apt install ros-noetic-desktop-full` (the README lists the package source and key commands).
2. Install the build tool and packages: `sudo apt install python3-catkin-tools ros-noetic-mavros ros-noetic-mavros-extras ros-noetic-tf2-sensor-msgs`.
3. Copy the Eigen headers: `sudo cp -rf /usr/include/eigen3/Eigen /usr/include/Eigen -R`.
4. In `roswrapper/ros`, run `source /opt/ros/noetic/setup.bash`, then `catkin build`.
5. Download `simulator_WIN_V1_1_1.zip` (Windows) or `simulator_LINUX_V1_1_1.zip` (Linux) from the links in the README and unpack it.
6. Start the simulator first, following `simulator_WIN.md` or `simulator_LINUX.md` in the unpacked folder.
7. In `roswrapper`, run `./simulator.sh 127.0.0.1`, replacing the address with the IP of the PC that runs the simulator.
8. To shut down, exit the wrapper first, then close the simulator.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/gitjiangjun/ubuntu/blob/master/README.md) | Changelog, three setup modes (Linux + Windows, Linux + Linux, single Linux PC) and a short Q&A, in Chinese |
| [`roswrapper/`](https://github.com/gitjiangjun/ubuntu/tree/master/roswrapper) | ROS wrapper; the README starts it with `simulator.sh` from here |
| `roswrapper/ros/` | Directory where `catkin build` is run |
| [`launcher_WIN.py`](https://github.com/gitjiangjun/ubuntu/blob/master/launcher_WIN.py) | Python file, by its name a Windows launcher; the README does not explain it |
| [`doc/`](https://github.com/gitjiangjun/ubuntu/tree/master/doc) | Documentation folder; contents not listed |
| [`LICENSE`](https://github.com/gitjiangjun/ubuntu/blob/master/LICENSE) | MIT license |

## Good to know

- The simulator archives are on an Alibaba Cloud storage server, not in the repository. Check that the links still work before investing time; without the archive the wrapper has nothing to connect to.
- Running everything on one Linux PC is not recommended because the frame rate drops a lot. A Linux simulator PC also loses frame rate in the two-PC setup, so the README prefers Windows for the simulator.
- Start order matters: if the wrapper starts before the simulator, topics carry no data. If the simulator is closed before the wrapper, it freezes.
- The wrapper limits control commands to 100 Hz. An angular rate plus throttle control interface is available.
- Camera field of view is 90 degrees. Depth is planar and limited to 10 m; anything farther reads 0.
- Only the IMU remains as a non-camera sensor. Barometer, GPS, magnetometer and other sensors outside the rules were removed, and so was tf; ground truth is kept for debugging only.
- Obstacle ring positions depend on a random value in `simulator_LINUX/contest2/Content/seed.txt` (default 1), which changes in the official contest. In the autonomous flight event, ring 12 also moves. Do not hard-code positions.
- v1.1.1 adds visual calibration boards to tracks 1 and 2, and the moving rings on track 2 now stop on collision so they do not trap the drone. v1.1.0 was an unofficial build without stability tests; it fixed an IMU rate drop and image timestamp delay.
- The README gives no topic names, message types or example flight controller. Its paths use the folder name `IntelligentUAVChampionshipSimulator`, so adjust them to your clone. Created and last changed on 2022-10-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
