# RoboMaster S1 control over CAN with STM32 and ROS 1: code and protocol articles

<!-- source: https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack -->
<!-- section: s1-ep/hacks -->
<!-- about: Known problems and fixes from the issue threads of RoboMasterS1Challenge/robomaster_s1_can_hack. -->

STM32 firmware and a ROS node that stand in for the S1's Intelligent Controller on its CAN bus. The author's Japanese articles explain the protocol: 1 Mbps, 0x55 frames, CRC8/CRC16. README wiring section is blank.

[Repository](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack) · C · 2019 · license: MIT · last change 2020-06-27

## Known problems and fixes

- **Intelligent and motion controllers do not communicate; motion controller light stays red** The old code sat between the two controllers using CAN1 and CAN2. The newer code removes the intelligent controller and needs one bus only: use CAN1 unless you change the code. This worked for the asker. ([issue 2](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/2))
- **How is the S1 wired for the newer single-CAN version?** Unplug the main unit (the one with antennas), connect the gimbal CAN High and Low wires to the CAN transceiver, and power the microcontroller and transceiver from 5V. One user added no ground wire and removed the termination resistor, unsure if the latter was needed. ([issue 2](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/2))
- **What is the S1 CAN baud rate?** 1 Mbit/s. pyb example for a 54 MHz peripheral clock (216 MHz CPU): can.init(mode=pyb.CAN.NORMAL, extframe=False, prescaler=3, sjw=1, bs1=15, bs2=2, auto_restart=True). ([issue 4](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/4))
- **Robot does not respond to the joystick even though the code is running** Keep L2 held down, otherwise no messages are sent. This came from a user who had the newer single-CAN code working. ([issue 3](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/3))
- **Which version of the ROS package robomaster_s1_bridge_joy works with the bridge controller?** Suggested, not confirmed: one user advised the older ROS code, which talks to the bridge controller over UDP; the newer one uses USB. Another user on the newest code, with wiring they believed correct, still got no motion. ([issue 3](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/3))
- **How to check the joystick side on Linux when roslaunch robomaster_s1_bridge_joy.launch gives no motion** Suggested, not confirmed: set the right controller type in the launch file, check your user can read /dev/input/js0 and /dev/hidraw0, and test with sudo jstest /dev/input/js0. ds4drv ran fine with sudo for one user, but that did not make the robot move. ([issue 3](https://github.com/RoboMasterS1Challenge/robomaster_s1_can_hack/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
