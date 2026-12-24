# DJI RoboMaster Python SDK for the EP robot and Tello EDU drones

<!-- source: https://github.com/dji-sdk/RoboMaster-SDK -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of dji-sdk/RoboMaster-SDK. -->

Python control of chassis, gimbal, blaster, arm, gripper, camera and vision over Wi-Fi or USB, with 18 topic folders of examples plus plain-text protocol samples. S1 is not listed as supported. Built for Python 3.6 to 3.8; forks cover newer versions.

[Repository](https://github.com/dji-sdk/RoboMaster-SDK) · C · license: Apache-2.0 · last change 2024-05-10 · **[Code tour](../code-tours/dji-sdk-robomaster-sdk.md)**

## Known problems and fixes

- **Does the SDK work on the RoboMaster S1? TCP fails: 'target machine actively refused it' (WinError 10061) or Errno 104** No, only the EP is officially supported; DJI said it had no plan for the S1 (issues 3, 110). One user runs it on rooted S1s with files copied from an EP, but that is not simple. On an EP, a reply in issue 31 asks for firmware 01.01.0500 or later. ([issue 10](https://github.com/dji-sdk/RoboMaster-SDK/issues/10))
- **pip install robomaster fails: 'No matching distribution found for robomaster' (Mac, M1, Python 3.8 or newer)** Use 64-bit Python 3.7; pip finds no package on 3.8 (issue 30). On an M1 Mac install the x86 build of Anaconda, then conda create --name dji python=3.7, conda activate dji, pip install robomaster. One M1 user confirmed this; a user in issue 33 said 3.7 still failed. ([issue 16](https://github.com/dji-sdk/RoboMaster-SDK/issues/16))
- **ModuleNotFoundError: No module named 'libmedia_codec' when importing robot from robomaster (Raspberry Pi, Linux)** Build the codec from the repo. Reported working on Ubuntu: sudo apt install libopus-dev; in RoboMaster-SDK run pip install . then cd lib/libmedia_codec and pip install . again. On Windows with Python 3.10 a user still got 'DLL load failed' after building. ([issue 46](https://github.com/dji-sdk/RoboMaster-SDK/issues/46))
- **KeyError: 'broadcast' in multi_robomaster tool.py with robomaster 0.1.1.65 on Ubuntu 20.04 and 21.10** Downgrade to 0.1.1.63, for example pip3 install robomaster==0.1.1.63. The reporter went back to that version, and a reply says rmtt_ros works with it too. ([issue 57](https://github.com/dji-sdk/RoboMaster-SDK/issues/57))
- **multi_robot scan finds no EP robots when the laptop is on wired Ethernet and the robots are on WiFi** Suggested, not confirmed: the EP announces itself by broadcast to port 40927 only, so open that port and make sure broadcasts pass from WiFi to the wired network. Single robots did connect with LOCAL_IP_STR and ROBOT_IP_STR set by hand. ([issue 105](https://github.com/dji-sdk/RoboMaster-SDK/issues/105))
- **EP chassis sub_position always returns 0 for z rotation** The docs were wrong: commit ff6646e changed z to a height in metres, not an angle. For yaw, if the gimbal is fixed relative to the chassis, set robot.CHASSIS_LEAD, use gimbal.sub_angle and subtract the first yaw_ground_angle. Suggested, not confirmed. ([issue 59](https://github.com/dji-sdk/RoboMaster-SDK/issues/59))
- **How to read incoming UART data on the EP through the Python SDK? serial_read_data() is only 'pass'** No working way was shown. Sending with serial_send_msg() works, but the receive callback (cmdset 0x3f, cmdid 0xc1) never fired for one user on the latest firmware. UART read and write do work from Python running onboard the robot. ([issue 32](https://github.com/dji-sdk/RoboMaster-SDK/issues/32))
- **Plaintext UART control: EP behaves erratically on a stand and still rotates slightly at zero speed** Test on the floor: with the wheels off the ground the robot went haywire, which the user blamed on IMU feedback. For the slow rotation at zero speed, the user put down IMU drift and offset it with an initial z value of 1.15 on that robot. ([issue 58](https://github.com/dji-sdk/RoboMaster-SDK/issues/58))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
