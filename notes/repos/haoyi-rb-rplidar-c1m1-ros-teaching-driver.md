# rplidar_c1m1_ros_teaching_driver: ROS 2 Humble driver for the Slamtec C1M1 lidar

<!-- source: https://github.com/Haoyi-rb/rplidar_c1m1_ros_teaching_driver -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 Humble driver for the Slamtec RPLIDAR C1M1 with working speed control (8 to 15 Hz measured), USB reconnect and Chinese teaching guides. -->

ROS 2 lifecycle driver that publishes `/scan` from a Slamtec RPLIDAR C1M1. It is a teaching fork of frozenreboot/rplidar_driver v1.4.2 with C1M1 settings, a motor speed fix, USB reconnect fixes and Chinese guides. Tested by the author on a real C1 lidar. No RoboMaster team or robot is named.

[Repository](https://github.com/Haoyi-rb/rplidar_c1m1_ros_teaching_driver) · C++ · license: BSD-2-Clause · last change 2026-11-07

## What you need

- Slamtec RPLIDAR C1M1 (tested unit: firmware 1.2, hardware 18)
- USB serial link through a CP2102N chip, usually `/dev/ttyUSB0`, at 460800 baud
- Ubuntu 22.04
- ROS 2 Humble with `colcon`
- RViz 2 (optional, can be turned off at launch)
- `rclpy` for the Python watchdog example
- Slamtec SDK, already included in `src/sdk/`

## Build and run

1. Check the lidar with `ls /dev/ttyUSB*`. If your user is not in the `dialout` group, run `sudo usermod -aG dialout $USER` and log in again.
2. Put the package in a workspace (the README uses `~/c1m1_ros`) and run `source /opt/ros/humble/setup.bash`.
3. From the workspace root, build with `colcon build --packages-select rplidar_c1m1_teaching_driver`, then `source install/setup.bash`.
4. Start the driver and RViz with `ros2 launch rplidar_c1m1_teaching_driver c1m1.launch.py`. It loads `param/c1m1.yaml` and activates the node.
5. Add launch arguments as needed: `rviz:=false` for no display, `serial_port:=/dev/ttyUSB1` for another port, `dummy_mode:=true` for simulated data without a lidar.
6. Check it: `ros2 lifecycle get /rplidar_node` should report active, and `ros2 topic hz /scan --window 20` should show about 10 Hz.
7. Change speed live with `ros2 param set /rplidar_node rpm 480`, then measure with `python3 examples/scan_probe.py 5` from the package folder.
8. For a fixed device name, run `scripts/create_udev_rules.sh` and launch with `serial_port:=/dev/rplidar`.

## Where things are

| Path | What is there |
|---|---|
| `launch/c1m1.launch.py` | The launch file to use for the C1M1: driver, automatic activation and RViz |
| `param/c1m1.yaml` | C1M1 settings: 460800 baud, `/dev/ttyUSB0`, `frame_id: laser`, `publish_tf: false` |
| `src/rplidar_node.cpp` | Main node: `scan_loop()` reconnect logic, `publish_scan()`, lifecycle and parameter callbacks |
| `include/rplidar_node.hpp` | `DriverState` state list, `Parameters` struct and `init_param()`; start here to add a parameter |
| `src/lidar_driver_wrapper.cpp` | SDK calls, model detection, connection code and the simulated lidar |
| `src/sdk/src/sl_lidar_driver.cpp` | Bundled Slamtec SDK file with the C1 speed control patch |
| `examples/scan_probe.py` | Measures the real scan rate from message timestamps |
| `examples/scan_watchdog.py` | Warns after 3 s without `/scan` and can reactivate the node |
| [`README_INSTALL.md`](https://github.com/Haoyi-rb/rplidar_c1m1_ros_teaching_driver/blob/main/README_INSTALL.md) | Beginner install guide: ROS 2 Humble, build, serial permission and udev (Chinese) |
| [`README_CN.md`](https://github.com/Haoyi-rb/rplidar_c1m1_ros_teaching_driver/blob/main/README_CN.md) | Main reference: unplug tests, bug fixes and differences from upstream (Chinese) |
| `doc/PARAM_GUIDE_C1M1.md` | Effect of each parameter, with C1M1 measurements (Chinese) |
| `doc/UPSTREAM_README_EN.md` | Archived English README of the original driver; its commands do not suit the C1M1 |

## Good to know

- Speed fix: the bundled SDK took the C1 (model ID 0x41) for an A-series lidar and never sent RPM commands, so it stayed at 10 Hz. The startup log should now show `motorCtrlSupport = 2 (RPM)`.
- Measured after the fix: 480, 600, 720 and 900 rpm gave 8.006, 10.015, 12.014 and 15.011 Hz. Points per scan fell from 388 at 480 rpm to 177 at 900 rpm, so faster scans have coarser angular resolution.
- Do not use `rplidar.launch.py`, `rplidar_with_args.launch.py`, `composition.launch.py` or a bare `ros2 run` of the node with a C1M1. They lack its settings; at the upstream 1000000 baud no scan data arrives.
- In a 36 s USB unplug test, the driver declared the lidar lost after about 9.5 s and published `/scan` again about 8 s after replugging, with no node restart. If the port name changes, reconnecting keeps failing; the README's fix is the udev alias.
- `/scan` is published as Best Effort. A subscriber set to Reliable, including the RViz LaserScan default, receives nothing and shows no error. The supplied `rviz/c1m1.rviz` is already set correctly.
- `rpm` accepts 0 to 1200, where 0 means the model default. Turning on `publish_point_cloud` live does not start `/cloud` until the node is deactivated and activated again.
- Plain `ros2 topic hz` averages up to 10000 messages and hides a speed change for minutes. Use `--window 20` or `examples/scan_probe.py`.
- With USB unplugged, `ros2 param set` can still block for several seconds because it waits for the serial lock. Lifecycle queries stayed at about 0.9 s after the fix.
- License is BSD-2-Clause, the same as upstream. Guides and added code comments are in Chinese. Section 2 of `README_CN.md` still says rpm changes have no effect on the C1M1; that describes the driver before the patch.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
