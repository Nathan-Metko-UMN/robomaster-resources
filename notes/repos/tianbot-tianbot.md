# Tianbot: ROS 1 mapping and navigation framework for robots on RoboMaster motors

<!-- source: https://github.com/tianbot/tianbot -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 1 packages from the vendor Tianbot for 2D lidar mapping and navigation on mecanum, differential or Ackermann robots that use DJI RoboMaster motors. -->

ROS packages from the robot vendor Tianbot for 2D lidar mapping, saved-map navigation, GPS and multi-robot use. It targets Tianbot's own mobile platforms, which use DJI RoboMaster boards, motors and motor drivers. It is not a competition robot and the README covers no shooter, gimbal or auto-aim.

[Repository](https://github.com/tianbot/tianbot) · Python · license: BSD-3-Clause · last change 2025-11-05

## What you need

- ROS 1 with a catkin workspace (ROS and Ubuntu versions not stated)
- `tianbot_core`, the separate chassis driver repository
- Tianbot base with DJI RoboMaster controller, motors and motor drivers (models not stated)
- 2D lidar for mapping (model not stated)
- Optional: RGBD camera, USB camera, GPS receiver
- A PC with a display, networked over ROS, to view navigation in RViz

## Build and run

1. Clone both repositories into `~/catkin_ws/src/`: `git clone https://github.com/tianbot/tianbot.git` and `git clone https://github.com/tianbot/tianbot_core.git`
2. Build: `cd ~/catkin_ws && catkin_make`
3. Start the whole robot: `roslaunch tianbot_bringup tianbot_bringup.launch`
4. Or start parts separately: `roslaunch tianbot_core tianbot_core.launch` for the base, and `lidar.launch`, `rgbd_camera.launch`, `usb_cam.launch` or `gps.launch` from `tianbot_bringup`
5. Map with one of three methods: `roslaunch tianbot_slam tianbot_gmapping.launch`, `tianbot_hector.launch` or `tianbot_cartographer.launch`
6. Save the map: `roslaunch tianbot_slam map_save.launch`
7. Navigate on the saved map: `roslaunch tianbot_navigation tianbot_nav.launch`
8. On a PC in the same ROS network, open the view: `roslaunch tianbot_rviz view_nav_amcl.launch`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tianbot/tianbot/blob/master/README.md) | English instructions: install, bringup, mapping, navigation |
| [`README_CN.md`](https://github.com/tianbot/tianbot/blob/master/README_CN.md) | Chinese version, with more detail on supported chassis types |
| [`tianbot/`](https://github.com/tianbot/tianbot/tree/master/tianbot) | Top-level package folder; not explained in the README |
| [`tianbot_bringup/`](https://github.com/tianbot/tianbot/tree/master/tianbot_bringup) | Launch files for the full robot, lidar, cameras and GPS |
| [`tianbot_slam/`](https://github.com/tianbot/tianbot/tree/master/tianbot_slam) | GMapping, Hector and Cartographer launch files; saved maps go in `maps/` |
| [`tianbot_navigation/`](https://github.com/tianbot/tianbot/tree/master/tianbot_navigation) | Navigation on a saved map, started with `tianbot_nav.launch` |
| [`tianbot_rviz/`](https://github.com/tianbot/tianbot/tree/master/tianbot_rviz) | RViz launch files, including `view_nav_amcl.launch` |
| [`tianbot_description/`](https://github.com/tianbot/tianbot/tree/master/tianbot_description) | Robot description package, judging by its name; not explained in the README |
| [`tianbot_gps/`](https://github.com/tianbot/tianbot/tree/master/tianbot_gps) | GPS package; not explained in the README |
| [`tianbot_qrcode_nav/`](https://github.com/tianbot/tianbot/tree/master/tianbot_qrcode_nav) | QR code navigation, judging by its name; not explained in the README |
| [`tianbot_teleop/`](https://github.com/tianbot/tianbot/tree/master/tianbot_teleop) | Manual driving package, judging by its name; not explained in the README |
| [`.gitmodules`](https://github.com/tianbot/tianbot/blob/master/.gitmodules) | Git submodule list; check it before building |

## Good to know

- The chassis driver is not in this repository. The Chinese README says `tianbot_core` supports the TOM, Tianracer and Tianrover series.
- Supported bases are four-wheel mecanum, differential drive, and a six-wheel rover with Ackermann steering.
- The README says the framework can be moved to other robots but gives no porting steps. A non-Tianbot base would need its own driver in place of `tianbot_core`.
- The saved map is named `tianbot_office` by default, and navigation loads the default map.
- A `.gitmodules` file exists, but the install steps use a plain `git clone` and do not mention submodules. If packages are missing, try `git submodule update --init`.
- The README gives no ROS version, dependency list, sensor models, tuning guide or measured mapping and navigation results.
- Multi-robot operation is advertised, but the README has no setup steps for it.
- Further documentation is linked: a detailed manual in Chinese at doc.tianbot.com/tianbot and a ROS Wiki page at wiki.ros.org/tianbot.
- License is BSD 3-Clause. The last repository change was 2025-11-05.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
