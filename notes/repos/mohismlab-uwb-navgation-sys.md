# uwb_navgation_sys: UWB indoor positioning for several robots on ROS 2 Humble (MohismLab)

<!-- source: https://github.com/MohismLab/uwb_navgation_sys -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble system that tracks several robots indoors with Nooploop LinkTrack UWB, with a Kalman filter per robot and an RViz panel; the navigation node is not included. -->

Locates several robots indoors with Nooploop LinkTrack UWB anchors and tags, filters each position and shows it in RViz. By MohismLab, currently set up for three RoboMaster robots, with robot dogs planned. Positioning is included; the navigation node and IMU calibration node are not.

[Repository](https://github.com/MohismLab/uwb_navgation_sys) · C++ · license: not stated · last change 2026-10-04

## What you need

- Nooploop LinkTrack UWB anchors, plus one tag per robot
- Control station PC with a USB serial link to the UWB anchor (CH9102/CDC, 1000000 baud)
- Ubuntu 22.04
- ROS 2 Humble
- python3-numpy and python3-colcon-common-extensions
- Qt5 for the RViz panel package
- NAssistant, used to set the anchor baud rate and coordinates
- Jetson Orin on each robot, as shown in the system diagram
- ROS 2 network using Fast DDS, domain 0

## Build and run

1. Install packages: `sudo apt install python3-numpy python3-colcon-common-extensions`
2. In an empty workspace such as `~/uwb_ws`, run `git clone --recursive git@github.com:MohismLab/uwb_navgation_sys.git .`. If submodules are missing: `git submodule update --init --recursive`
3. Build: `source /opt/ros/humble/setup.bash`, `colcon build`, then `source install/setup.bash`
4. Allow serial access once, then log in again: `sudo usermod -aG dialout $USER`
5. Map tag ids to robot names in `src/nlink_parser2/config/uwb_tags.yaml`, then rebuild, or pass your own file with `tags_file:=`
6. Start the driver and filters: `ros2 launch nlink_parser2 linktrack.ekf.launch.py`. Defaults are `port_name` `/dev/ttyACM0` and `floor_z` -1.75 m. Limit the robots with `robots:=rm_0,dog_4`
7. For raw UWB positions without filtering: `ros2 launch nlink_parser2 linktrack.launch.py`
8. In RViz, set Fixed Frame to `uwb_floor`, add `uwb_rviz_plugins/UwbNavPanel` from Panels, and display `/uwb/anchors` and `/uwb_ekf/<robot>/pose`

## Where things are

| Path | What is there |
|---|---|
| `src/docs/interfaces.md` | Topic, parameter and QoS conventions, velocity fusion, heading, and links to external nodes |
| `src/nlink_parser2/launch/linktrack.ekf.launch.py` | Everyday launch file: UWB driver plus one filter per robot |
| `src/nlink_parser2/launch/linktrack.launch.py` | Launches the UWB driver only |
| `src/nlink_parser2/config/uwb_tags.yaml` | Tag id to robot name mapping; edit this to add robots |
| `src/nlink_parser2/config/uwb_velocity.yaml` | Selects robots whose own velocity is fused into the filter; currently dog_4 |
| `src/nlink_parser2/scripts/uwb_ekf_adapter.py` | Per-robot Kalman filter: velocity fusion, dropout detection, reset and path output |
| `src/nlink_parser2/src/linktrack_node/` | Serial driver node: frame parsing, per-tag poses, anchor coordinate readout |
| `src/nlink_parser2/msg/` | LinkTrack and TOFSense message definitions |
| `src/nlink_parser2/meshes/` | RViz anchor model and the script that generates it |
| `src/uwb_rviz_plugins/src/` | Qt5 source of the RViz control panel |
| [`.gitmodules`](https://github.com/MohismLab/uwb_navgation_sys/blob/main/.gitmodules) | Third-party submodules: asio, nlink_unpack, protocol_extracter |

## Good to know

- The goal navigation node `/uwb_goal_nav_<robot>` and the IMU calibration node are not in this repository. Without them, the panel's speed settings and magnetic calibration do nothing.
- The filtered pose has no heading: orientation is always the identity quaternion and `heading_valid` is false. Heading must come from another source, such as the robot's IMU.
- The UWB frame is mirrored relative to the real world: the robot's left side appears 90 degrees clockwise from its front. Account for this when converting velocities to the chassis frame.
- A blocked anchor can make a position drift for seconds. Fusing the robot's own velocity cut the blocked-anchor error on dog_4 from 0.68 m to 0.41 m. The three RoboMaster robots are not listed as using fusion.
- After 0.5 s without tag data, `pose_valid` turns false and that robot's pose stops publishing. The filter resets to the new position when the tag returns.
- The filter drops outliers with a Mahalanobis distance gate and resets after a sustained offset above 1 m. The default UWB standard deviation `uwb_std` is 0.05 m; raising it smooths more but follows more slowly.
- Anchors sit at z = 0 in the UWB frame and the floor defaults to -1.75 m, so set `floor_z` for your anchor height. Unmapped tag ids are not published by default.
- `nlink_parser2` is modified from Nooploop's official V3.4 package. `linktrack_node` needs Ctrl+C twice to exit.
- No license is stated. The README gives no overall accuracy figure, anchor count or placement guide, and does not mention use in RoboMaster matches.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
