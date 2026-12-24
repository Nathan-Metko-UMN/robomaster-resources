# wust_engineer_robot_ws: engineer ore-alignment code, Chongshi (WUST), 2021

<!-- source: https://github.com/lukehugh/wust_engineer_robot_ws -->
<!-- section: embedded/engineer-control -->
<!-- about: 2021 engineer robot code from Chongshi (WUST) that finds ore with a RealSense D435i, aligns the gripper by PD control, and runs motors from an STM32 C board. -->

Software for an engineer robot in the 2021 RoboMaster Technical Challenge ore-mining event, by team Chongshi of Wuhan University of Science and Technology. A Manifold 2 finds ore with a depth camera and steers the chassis; an STM32 C board drives motors and solenoid valves.

[Repository](https://github.com/lukehugh/wust_engineer_robot_ws) · C · ChongShi (Wuhan University of Science and Technology) · 2021 · license: MIT · last change 2021-07-28

## What you need

- DJI Manifold 2 onboard computer with Ubuntu and ROS (versions not stated; built with `catkin_make`)
- Intel RealSense D435i depth camera
- librealsense built from source with Python bindings
- OpenCV
- Python 3.8 (the README build command points to a miniforge3 install)
- RoboMaster C board (STM32)
- Keil uVision (MDK-ARM project) and STM32CubeMX for the firmware
- USB cable between the Manifold 2 and the C board (virtual serial port)

## Build and run

1. Connect the C board over USB and read its vendor and product IDs with `lsusb`. The README rule uses 0483 and 5740.
2. Create `/etc/udev/rules.d/roborts.rules` with a rule that matches `ttyACM*` and those IDs, sets mode 0777 and adds the symlink `serial_sdk`.
3. Run `sudo service udev reload` and `sudo service udev restart`. Replug the board if the link does not appear.
4. Configure librealsense with `cmake`, including `-DFORCE_RSUSB_BACKEND=true`, `-DBUILD_WITH_CUDA=false`, `-DBUILD_PYTHON_BINDINGS:bool=true` and `-DPYTHON_EXECUTABLE=` set to your Python path.
5. Build and install librealsense with `make -j$(($(nproc)-1))` and `sudo make install`.
6. Build the ROS packages with `catkin_make`.
7. Add `start.sh` to the startup programs so the vision code starts at boot.
8. On the robot, put remote control switch s[0] in the middle position to turn on alignment assist.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lukehugh/wust_engineer_robot_ws/blob/main/README.md) | Chinese documentation: system overview, vision code, setup, motor API and serial protocol |
| [`manifold2/`](https://github.com/lukehugh/wust_engineer_robot_ws/tree/main/manifold2) | Onboard computer code. The README names three ROS packages: `wust_base` (C board link), `wust_auto_align` (ore detection and alignment), `wust_bringup` (starts everything) |
| [`c_board/`](https://github.com/lukehugh/wust_engineer_robot_ws/tree/main/c_board) | STM32 C board firmware. The README lists the folders Core, Drivers, MDK-ARM, Middlewares, application, bsp and components; `application` holds the hand-written code |
| [`resources/`](https://github.com/lukehugh/wust_engineer_robot_ws/tree/main/resources) | Contents not described; possibly the README pictures |
| [`LICENSE`](https://github.com/lukehugh/wust_engineer_robot_ws/blob/main/LICENSE) | MIT license text |

## Good to know

- Ore detection is classical vision: remove the background by depth, threshold color in HSV, erode and dilate, then take the largest contour if its area is within limits. The color and area limits will likely need tuning for your ore and lighting.
- The camera intrinsics turn the pixel at the ore center and its depth into a 3D point. A PD controller then sets sideways speed from the horizontal error, with a set forward speed and zero rotation.
- Alignment is an assist, not full autonomy. Computer speed commands are added to the operator's remote control input, and the forward speed keeps the robot pressed against the resource island.
- Motor position control is cascaded PID: a position loop feeds a speed loop. Motors are managed in groups, so motors can be added easily.
- `motor_position_task.c/h` holds the motor API: set position, set zero, and moves with chosen acceleration, deceleration and top speed. Each asynchronous move runs in its own RTOS thread. Pressing KEY on the C board starts quick motor ID setup.
- The serial frame is a 5-byte header (0xA5 start byte, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, and a CRC16 over the whole frame.
- The README has a hardware block diagram, but its text gives no motor models, PID gains or mechanical design. It also reports no alignment accuracy, timing or match results.
- Missing setup details: ROS, Ubuntu and librealsense versions, and steps to flash the C board. The Python path in the build command is specific to the team's computer.
- MIT license. The repository was created on 2021-07-08 and last changed on 2021-07-28, so expect old dependencies.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
