# Creating 2D Laser SLAM from Scratch: ROS Noetic port of a six-lesson C++ course

<!-- source: https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch -->
<!-- section: learning/robotics-courses -->
<!-- about: Six-lesson C++ course on 2D lidar SLAM, from scan reading to Karto with loop closure, ported to Ubuntu 20.04 and ROS Noetic. -->

Six lessons of C++ ROS nodes that teach 2D lidar SLAM, from reading scans to loop closure and back-end optimization. The course was written by Li Xiang and finished in November 2021. This copy, under the SCAU-RM-NAV account, moves it to Ubuntu 20.04. It is teaching code, not a robot navigation stack.

[Repository](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch) · C++ · license: Apache-2.0 · last change 2022-11-18

## What you need

- Ubuntu 20.04 with ROS Noetic (this copy)
- Ubuntu 16.04 with ROS Kinetic (original course)
- PCL, installed by hand (original used 1.7)
- GTSAM 4.0.2
- Intel MKL 2018.2-046, only if GTSAM reports it missing
- g2o (original used ros-kinetic-libg2o)
- Ceres Solver 1.13.0 (original version)
- CSM package for PL-ICP in lesson 3 (original: ros-kinetic-csm)
- laser_geometry, for the Hector code in lesson 4

## Build and run

1. Install PCL, then run `chmod +x install_dependence.sh` and `./install_dependence.sh` for the other libraries.
2. Build GTSAM: unzip `gtsam-4.0.2.zip`, make a `build` folder inside it, then run `cmake ..` and `sudo make install`.
3. If GTSAM reports that MKL is missing, add the Intel apt repository as shown in the README and run `sudo apt-get install intel-mkl-64bit-2018.2-046`.
4. Run `catkin_make` in the workspace root.
5. Download the recorded datasets through the online table linked in the README.
6. Start with scan reading and features: `roslaunch lesson1 demo.launch`, then `roslaunch lesson1 feature_detection.launch`.
7. Try scan matching and mapping: `roslaunch lesson3 plicp_odometry.launch`, then `roslaunch lesson4 hector_slam.launch`.
8. Run the full SLAM example: `roslaunch lesson6 karto_slam_outdoor.launch`. Add `solver_type:=g2o_solver`, `ceres_solver` or `gtsam_solver` to change the back end.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch/blob/main/README.md) | Port notes, dependencies and the launch command for every lesson, in Chinese |
| [`install_dependence.sh`](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch/blob/main/install_dependence.sh) | Script that installs the required libraries |
| [`TrirdParty/`](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch/tree/main/TrirdParty) | Third-party folder (spelled this way in the repository); contents not listed |
| [`src/`](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch/tree/main/src) | Catkin source folder; its contents were not listed |
| [`LICENSE`](https://github.com/SCAU-RM-NAV/Creating-2D-laser-slam-from-scratch/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- Lessons: 1 scan reading and features, 2 PCL conversion and ICP, 3 PL-ICP odometry, 4 GMapping and Hector grid maps, 5 motion distortion correction with IMU and wheel odometry, 6 Karto with loop closure.
- The only code change the README describes for this port is in lesson 6, where the g2o solver setup now uses `std::unique_ptr` as newer g2o versions require.
- The README says the PL-ICP laser odometry in lesson 3 fails to match in long corridors.
- Lesson 6 uses sparse bundle adjustment by default and can switch to g2o, Ceres or GTSAM, so the four back ends can be compared on the same outdoor dataset.
- The README mixes old and new instructions. Some commands still name Kinetic packages, such as `ros-kinetic-csm`, so look for Noetic equivalents. Whether `install_dependence.sh` was updated is not stated.
- The detailed explanations are in the author's Chinese articles on CSDN, Zhihu and WeChat, not in the repository. The datasets are also hosted outside it.
- The README does not mention RoboMaster, a specific robot, a lidar model or accuracy figures. Using it on a robot would mean adapting topics, frames and parameters yourself.
- The code targets ROS 1. The repository was created on 2022-11-16 and last changed on 2022-11-18. The license is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
