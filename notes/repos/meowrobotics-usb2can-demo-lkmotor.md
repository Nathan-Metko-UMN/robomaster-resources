# USB2CAN-Demo-LKmotor: Linux C++ demo driving 12 LK MG motors over four CAN buses

<!-- source: https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor -->
<!-- section: embedded/drivers -->
<!-- about: Linux C++ demo that controls 12 LK MG motors at 1000 Hz over four CAN buses from two USB2CAN modules, with MIT-style control, aimed at quadruped robots. -->

C++ demo for Linux that uses two USB2CAN modules to add four CAN buses to a PC and control 12 LK MG motors, three per bus, at 1000 Hz. It is meant as the low-level motor layer of a quadruped robot, not a RoboMaster robot. The citation names the author as tangair.

[Repository](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor) · C++ · license: Apache-2.0 · last change 2026-05-17

## What you need

- Linux computer (distribution and version not stated)
- Two DingLab USB-to-dual-CAN modules, named USB2CAN0 and USB2CAN1
- USB2CAN module manual and SDK (Baidu Pan link in the README)
- LK MG motors; the code is set up for the MG6012-i8v3, up to 12 units
- CMake, make and a C++ compiler (versions not stated)
- sudo rights to install the udev rules file

## Build and run

1. Clone the repository and enter it: `git clone https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor.git`, then `cd USB2CAN-Demo-LKmotor`. The README's own clone command points to the SOULDE-Studio copy.
2. Install the udev rules with the `install.sh` described in the module manual, or by hand: `cd can`, then `sudo cp usb_can.rules /etc/udev/rules.d/`.
3. Apply the rules with `sudo udevadm trigger`. The program expects the devices to be named USB2CAN0 and USB2CAN1.
4. Wire each motor's CAN H to the module's H and L to L. Do not set the motors to CAN broadcast control mode.
5. For a motor other than the MG6012-i8v3, change the motor parameters in the header file (probably `include/Tangair_usb2can.h`).
6. Set the initial parameters and live commands in `CAN_TX_test_thread()` in `src/Tangair_usb2can.cpp`.
7. Build from the project root: `mkdir build`, `cd build`, `cmake ..`, `make`.
8. Start it from the build folder: `./can_code`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/readme.md) | Setup, wiring and timing notes, in Chinese |
| [`src/Tangair_usb2can.cpp`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/src/Tangair_usb2can.cpp) | Main control code; `CAN_TX_test_thread()` sets motor parameters, sends commands and prints data, and is the place for user code |
| [`include/Tangair_usb2can.h`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/include/Tangair_usb2can.h) | Header for the control class; likely where the motor parameters are |
| [`src/can_node.cpp`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/src/can_node.cpp) | Second source file, probably the program entry point |
| [`can/usb_can.h`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/can/usb_can.h) | Header for the USB2CAN module, by its name |
| [`can/usb_can.rules`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/can/usb_can.rules) | udev rules file to copy to /etc/udev/rules.d/ |
| [`CMakeLists.txt`](https://github.com/MeowRobotics/USB2CAN-Demo-LKmotor/blob/master/CMakeLists.txt) | CMake build file |

## Good to know

- The motors run in their closed-loop torque mode. The program adds MIT-style control on top: you set target position, speed, torque, kp and kd in a motor struct and call a send function.
- Leave at least 300 us between commands on the same CAN bus of one module. Commands to different buses can be interleaved.
- Measured with a single motor: at a 250 us send interval, command-and-reply bandwidth peaked at 3932.03 Hz with 1.5% packet loss.
- One computer can take at most four modules, which is 8 CAN buses. Using more than two modules requires changing the code.
- For the allowed command ranges, the README refers to the manual of a different motor brand (Lingzu). This may be left over from another project, so check limits in the LK motor manual.
- The file list shows no library file for the USB2CAN module, only a header and a rules file. The SDK is a separate download, and the README does not say whether the build needs it.
- The README does not mention RoboMaster, the referee system or a power limit. A team would have to add these for a competition robot.
- For quadruped work the README points to two other projects: `fan-ziqi/robot_lab` for Isaac Lab training and `fan-ziqi/rl_sar` for simulation and deployment on hardware.
- License is Apache-2.0. The README also asks users to cite the project. The module and motor purchase links go to Taobao.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
