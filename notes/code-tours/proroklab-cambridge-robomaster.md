# Code tour: Cambridge RoboMaster: ROS 2 camera, UI and emergency stop for an S1 fleet (Prorok Lab)

<!-- source: https://github.com/proroklab/cambridge-robomaster -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 camera nodes, OLED status panel, fleet emergency stop, network scripts and assembly guides for RoboMaster S1 bases with a Jetson Orin or Raspberry Pi. -->

ROS 2 nodes and build guides that turn RoboMaster S1 bases into research robots with a Jetson Orin or Raspberry Pi in place of the turret. The shown code covers camera, OLED status panel, fleet emergency stop and firewall scripts. The robot bridge appears only as Docker and install files.

[Repository](https://github.com/proroklab/cambridge-robomaster) · Prorok Lab (University of Cambridge) · license: not stated · commit `2d8727f` of 2024-10-16

## How it runs

1. Build: `docs/_data/gallery_common_base.yml` removes the turret and taps the S1 controller for power and CAN. `gallery_d131_*.yml` covers a Jetson Orin on a D131 carrier; `gallery_raspi_*.yml` covers a Raspberry Pi with CAN hat and DC/DC converter.
2. Camera start: `cam_driver/camera/launch/camera.launch.py` starts `camera_source` (1920x1080, 15 fps) and `camera_proc` under the namespace `<hostname>/camera_0`, with dashes in the hostname changed to underscores.
3. Capture: `cam_driver/camera/src/camera_source.cpp` opens `csi://0` with jetson-utils `videoSource`, loads the calibration, and publishes `image_raw` and `camera_info` with the same time stamp.
4. Conversion: `imageConverter::Convert` in `cam_driver/camera/src/image_converter.cpp` turns the RGB8 GPU frame into a BGR8 `sensor_msgs::Image` with CUDA.
5. Undistortion: `cam_driver/camera/src/camera_proc.cpp` builds fisheye maps from `camera_info`, runs 100 iterations toward a 120 degree field of view, then remaps each frame to 224 px height and publishes `image_proc`.
6. Alternative camera path: `cam_driver_gscam2/cam_param_jpg.yaml` (JPEG quality 95, 20 fps) and `cam_param_raw.yaml` (raw, 60 fps) hold GStreamer `nvarguscamerasrc` pipelines for gscam2.
7. Robot panel: `ui/ui/launch/ui.launch.py` starts `UserInterface` from `ui/ui/src/ui/ui/ui.py`. It subscribes to `battery_state` and `cmd_wheels` and changes the OLED page every 2.0 s, drawn by `display_util.py`.
8. Panel button: in `ui.py`, a short press while `RUNNING` calls the `emergency_stop` service with `stop=True` on release. Holding over 1.0 s while running or stopped sends `stop=False`. Any other press only changes the page.
9. Fleet button discovery: `emergency_stop_button.py` in `emergency_stop/` runs on a Raspberry Pi. Every 10 s it searches for services of type `emergency_stop_msgs/srv/EmergencyStop` and creates one client per robot.
10. Fleet button action: in `emergency_stop_button.py`, `run` polls the button at 10 Hz and sends each change to all robots. A ring of 39 NeoPixels alternates between button state and one status color per robot.

## Read in this order

| File | What is there |
|---|---|
| [`docs/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/docs) | Website source: `index.md`, `hardware_setup*.md`, `software_setup.md`, `supplementary.md` (text not shown in this tour) |
| [`docs/_data/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/docs/_data) | Step-by-step assembly captions for base, crimping, UI plate, Jetson and Raspberry Pi wiring |
| [`robomaster_bridge/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/robomaster_bridge) | Dockerfile, install and run scripts for the ROS 2 robot bridge; no bridge source in the file list |
| [`joycon/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/joycon) | Docker, install and mapping files for driving with a game controller (contents not shown in this tour) |
| [`cam_driver/camera/launch/camera.launch.py`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver/camera/launch/camera.launch.py) | Camera nodes, namespace and all launch parameters |
| [`cam_driver/camera/src/camera_source.cpp`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver/camera/src/camera_source.cpp) | CSI capture; publishes `image_raw` and `camera_info` |
| [`cam_driver/camera/src/camera_proc.cpp`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver/camera/src/camera_proc.cpp) | Fisheye undistortion and downscaling to `image_proc` |
| [`cam_driver/camera/src/image_converter.cpp`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver/camera/src/image_converter.cpp) | NVIDIA CUDA color conversion, with `ros_utils.h` as its ROS macro layer |
| [`cam_driver/camera/cfg/front_camera.yaml`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver/camera/cfg/front_camera.yaml) | Calibration of one 1920x1080 front camera |
| [`cam_driver_gscam2/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/cam_driver_gscam2) | Second camera driver based on gscam2: pipelines, calibration, patch and DDS profiles |
| [`emergency_stop/emergency_stop/src/emergency_stop/emergency_stop/emergency_stop_button.py`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/emergency_stop/emergency_stop/src/emergency_stop/emergency_stop/emergency_stop_button.py) | Fleet-wide stop button node with LED ring |
| [`emergency_stop/emergency_stop/src/emergency_stop_msgs/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/emergency_stop/emergency_stop/src/emergency_stop_msgs) | `EmergencyStop.srv` definition; a second copy sits under `ui/ui/src/` |
| [`ui/ui/src/ui/ui/ui.py`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/ui/ui/src/ui/ui/ui.py) | On-robot button, OLED and stop client |
| [`ui/ui/src/ui/ui/display_util.py`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/ui/ui/src/ui/ui/display_util.py) | OLED pages: temperature, CPU, memory, disk, battery and network |
| [`adhoc/`](https://github.com/proroklab/cambridge-robomaster/tree/2d8727fb7fd975b61298e39d3d9574879ae67c81/adhoc) | Ad-hoc WiFi setup, Fast RTPS profile, and `ufw` scripts that block traffic between five robots on the management network |
| [`paper/generate_tables.py`](https://github.com/proroklab/cambridge-robomaster/blob/2d8727fb7fd975b61298e39d3d9574879ae67c81/paper/generate_tables.py) | Builds the robot comparison table and cost against speed plot from `robot_comparison.csv` |

## To run it on your robot

- Camera: change `camera_idx`, `width`, `height`, `framerate`, `image_height`, `fov` and the sensor size (`aperture_width` 6.287, `aperture_height` 4.712) in `cam_driver/camera/launch/camera.launch.py`.
- Calibration: replace `front_camera.yaml` in both `cam_driver/camera/cfg/` and `cam_driver_gscam2/`. `camera_proc.cpp` needs four fisheye coefficients.
- Paths: `camera.launch.py` expects the calibration at `/opt/robomaster/src/camera/cfg/front_camera.yaml`; `cam_param_jpg.yaml` expects `/opt/robomaster/front_camera.yaml`.
- gscam2 pipelines: both files use `videoflip method=vertical-flip` and `sensor-mode=1`; edit `gscam_config` for another mounting or sensor. Both strings also have a stray single quote after the frame rate, so check that they parse.
- Panel wiring in `ui.py`: button on BCM pin 4 (pressed is low), SSD1306 OLED on I2C port 7 at address `0x3C`. The node imports `Jetson.GPIO`, so a Raspberry Pi build needs different GPIO code and a check of the I2C port.
- Fleet button wiring in `emergency_stop_button.py`: button on BCM pin 17 with pull-up (high means stop), NeoPixel data on `board.D18`, 39 LEDs, robot status LEDs centered on indexes 7 and 27.
- Topics and services: `ui.py` needs `battery_state` (percentage from 0 to 1), `cmd_wheels` (`robomaster_msgs/WheelSpeed`) and an `emergency_stop` service, all under the hostname namespace. Change the names in `ui.py` if yours differ.
- Network: edit the `ipAssign` address pairs, user name and password in `adhoc/ros_firewall_enable.py` and `adhoc/ros_firewall_disable.py`. Pages in `ui.py` assume `wlan0`, `wlan1` and `eth0`.

## Worth reusing

- `emergency_stop_button.py`: one button that finds and stops every robot offering the service. Needs `rclpy`, `emergency_stop_msgs`, `RPi.GPIO`, `neopixel`, and a stop server on each robot.
- `camera_proc.cpp`: fisheye undistortion to a chosen field of view and height. Needs OpenCV, `image_transport`, `cv_bridge` and `image_geometry`; no Jetson library.
- `camera_source.cpp` with `image_converter.*` and `ros_utils.*`: Jetson CSI camera node. Needs jetson-utils and CUDA.
- `display_util.py`: OLED pages for system load, battery and network. Needs `psutil`, Pillow and `DejaVuSansMono.ttf` in a `fonts/` folder beside it; the repository keeps the font in `ui/ui/fonts/`.
- `Button` class in `ui.py`: debounced short and long press with callbacks on state changes. Needs `Jetson.GPIO` and a timer that calls `run` (20 Hz here).
- `docs/_data/gallery_common_crimping.yml` and `gallery_d131_computer.yml`: captions for crimping training and Jetson Orin assembly.

## Watch out

- This is a research platform, not competition code. No gimbal, shooter, auto-aim or referee system code is shown. The motor bridge source, `robomaster_msgs`, the `emergency_stop` server and any trained policy are absent from the file list.
- Panel stop has gaps: `ui.py` stops only in `RUNNING` (updated about every 2 s) and only when the button is released. Holding over 1.0 s while running sends `stop=False`, not a stop. In `IDLE` it only changes the page. Start-up also sends `stop=False`.
- The fleet stop is a network service call with no heartbeat. `future_timestamp` is stored but never checked for a timeout. A new robot can take up to 10 s to be found, and releasing the button sends `stop=False` to all robots.
- `camera_source.cpp` computes the timer period as `(int) (1.f / frameRate) * 1e9`. The cast gives 0 for any rate above 1 fps, so the timer does not limit the rate; pacing depends on `Capture`.
- Both `front_camera.yaml` files say `plumb_bob`, but `camera_proc.cpp` uses the four values with `cv::fisheye`. The projection matrix is a 3x3 identity placeholder, so other ROS tools may rectify wrongly.
- Both firewall scripts hold a plain-text login and accept unknown SSH host keys. The enable script misspells `proto` as `protop` in two rules and ignores error output. The disable script runs `ufw --force reset`, which removes all rules.
- Wiring risk: `gallery_common_base.yml` warns that the 2x2 plug fits four ways and a wrong fit breaks the computer. The first caption in `gallery_raspi_wiring.yml` describes the Jetson wiring by mistake.
- No LICENSE file is listed and both `setup.py` files say `TODO: License declaration`. Only the NVIDIA camera files and the ROS test templates carry license text. Ask the authors before reusing the rest.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
