# RoboMaster S1 and EP

[Home](../README.md) › [Guides](README.md)

**In short:** If you can choose, use an EP, because DJI's official Python SDK (its programming library) does not work on the S1<sup>[1](https://qiita.com/tamaki_omoto/items/a1288f39a73954406a64)</sup>. Start with a USB cable and short Python scripts. Move to `robomaster_ros`, an open driver for ROS 2 (a robot software framework), when you need mapping, as the BPi project did<sup>[2](https://github.com/20040910FBY/BPi-Cleanup-Bot)</sup>. If you only have an S1, you can still drive it unmodified over USB or Wi-Fi<sup>[3](https://github.com/markwinap/robomaster_web)</sup>.

## Pick a route for your robot

| Route | Choose it for | Reported numbers | Watch out for |
|---|---|---|---|
| EP, Python SDK | First scripts, sensors, arm | Sensor data at 1 to 50 Hz<sup>[4](https://github.com/YABYABuwu/Final_Assignment)</sup> | Does not install on Python 3.9 or newer<sup>[5](https://github.com/PierreOlivier-28/robomaster-projet_EP)</sup> |
| EP, `robomaster_ros` | Mapping, navigation | Wheel-based position at 10 Hz by default, 50 Hz maximum<sup>[6](https://github.com/jeguzzi/robomaster_ros)</sup> | Needs the author's SDK fork (modified copy)<sup>[6](https://github.com/jeguzzi/robomaster_ros)</sup> |
| S1, USB cable | Driving, gimbal (aiming mount), LEDs | Status data at 10 Hz<sup>[3](https://github.com/markwinap/robomaster_web)</sup> | No camera video<sup>[3](https://github.com/markwinap/robomaster_web)</sup> |
| S1, Wi-Fi port 10607 | Video and driving | 720p at 25 fps; 0.65 m/s forward<sup>[3](https://github.com/markwinap/robomaster_web)</sup> | Sideways driving is about four times weaker<sup>[3](https://github.com/markwinap/robomaster_web)</sup> |
| CAN (the robot's internal wired bus) | Adding a Raspberry Pi or Jetson | Status data at 50 Hz<sup>[7](https://github.com/iml130/robomaster_can_controller)</sup> | The S1 camera does not plug into a Pi<sup>[8](https://github.com/BaptisteCarbillet/Vega)</sup> |
| `robomaster_sim` | Testing SDK code without a robot | CoppeliaSim 4.0 to 4.10<sup>[9](https://github.com/jeguzzi/robomaster_sim)</sup> | Plugin must match the simulator version<sup>[9](https://github.com/jeguzzi/robomaster_sim)</sup> |

## Set up an EP in six steps

1. Install Python 3.8. SDK 0.1.1.68 was verified on 64-bit Windows with Python 3.8.9<sup>[10](https://github.com/faajmid/DJI-RoboMaster-AI-Rust-Inspection)</sup>.
2. If you need newer Python, choose the fork by version: [`robomaster-sdk-modern`](https://github.com/MrDaviesKellett/RoboMaster-SDK) for 3.14 and newer, or [`tiry/RoboMaster-SDK`](https://github.com/tiry/RoboMaster-SDK) for 3.9 to 3.12<sup>[11](https://github.com/danizvoyager/Trajectory-Tracking-Control-of-Differential-Drive-Mobile-Robot) [12](https://github.com/tiry/RoboMaster-Playground)</sup>.
3. Download everything before you join the robot's own Wi-Fi, which has no internet<sup>[5](https://github.com/PierreOlivier-28/robomaster-projet_EP)</sup>.
4. To use a Raspberry Pi 5, run a USB data cable to the intelligent controller's Micro-USB port. Set `conn_type` to `rndis` (network over USB) and ping 192.168.42.2<sup>[13](https://github.com/srigan-s/SchemParserBotHTN2026)</sup>.
5. If you use ROS, flip the signs of y and yaw (turning) in both commands and position data. The SDK counts right and clockwise as positive<sup>[14](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros1)</sup>.
6. For navigation, start in this order: robot driver, LiDAR (laser scanner), camera, Nav2 (ROS 2 navigation), start position, your task<sup>[2](https://github.com/20040910FBY/BPi-Cleanup-Bot)</sup>.

## Set up an S1 without the SDK

- **Do not spend time on SDK mode.** On firmware 00.06.0521 it opened no network ports<sup>[3](https://github.com/markwinap/robomaster_web)</sup>.
- **Unmodified robot:** use `robomaster-web`, with control over USB and camera over the network. Start it with `--serial auto --swv2`<sup>[3](https://github.com/markwinap/robomaster_web)</sup>.
- **Onboard computer:** copy the Wits build, which uses a Raspberry Pi 4 or 5, a Waveshare MCP2515 CAN board and ROS 2 Humble<sup>[15](https://github.com/AllyBarry/s1-robomaster)</sup>.
- **CAN speed:** try 1 Mbit/s first, as two 2026 builds do. An older teardown measured 2 Mbit/s<sup>[15](https://github.com/AllyBarry/s1-robomaster) [16](https://github.com/maoztamir/robomaster-s1-jetson) [17](https://hackaday.io/project/167276-dji-robomaster-s1-hacks)</sup>.
- **Pi power:** convert the robot's 12 V line to 5 V within 5%, and check it with a multimeter before connecting<sup>[8](https://github.com/BaptisteCarbillet/Vega)</sup>.

## Make it stop before you make it drive

- Lift the wheels, remove projectiles and test the stop command<sup>[18](https://github.com/tatsuyai713/robomaster_ros)</sup>.
- Stop the robot when new commands stop arriving. Projects wait 0.25 to 0.5 s<sup>[10](https://github.com/faajmid/DJI-RoboMaster-AI-Rust-Inspection) [16](https://github.com/maoztamir/robomaster-s1-jetson) [19](https://github.com/Moreno-Nautilus/visual-navigation-using-transformers-compressed_nomad-)</sup>.
- On CAN, send one command every 10 to 20 ms. Flooding the bus can cause unintended motion<sup>[7](https://github.com/iml130/robomaster_can_controller)</sup>.
- In `robomaster_core`, set speed limits and a shorter timeout. The defaults are no limit and 5 s<sup>[20](https://github.com/iml130/robomaster_core)</sup>.
- Keep the EP's power switch within reach. The SDK cannot stop an arm move already sent<sup>[13](https://github.com/srigan-s/SchemParserBotHTN2026)</sup>.
- Avoid `chassis.move()` for slow motion, because it enforces at least 0.5 m/s<sup>[13](https://github.com/srigan-s/SchemParserBotHTN2026)</sup>.
- Pass `INFRARED_FIRE` in EP test scripts, because the default fires gel beads<sup>[4](https://github.com/YABYABuwu/Final_Assignment)</sup>.

## Fix common problems

| Problem | Fix |
|---|---|
| EP video freezes | At program start, send `command;`, `quit;`, `command;`<sup>[21](https://bbs.robomaster.com/article/9628)</sup> |
| EP will not connect over USB | Check network card, IP address and conflicts, then try Wi-Fi<sup>[2](https://github.com/20040910FBY/BPi-Cleanup-Bot)</sup> |
| S1 does not answer ping | Normal on tested firmware; check for video instead<sup>[3](https://github.com/markwinap/robomaster_web)</sup> |
| S1 ignores drive commands on port 10607 | Send the enable frame after every power-on<sup>[3](https://github.com/markwinap/robomaster_web)</sup> |
| ROS 2 driver cannot find S1 on Wi-Fi | Close DJI's app; turn off client isolation on the router<sup>[18](https://github.com/tatsuyai713/robomaster_ros)</sup> |
| S1 on CAN shows Stop Mode while still | Run chassis calibration<sup>[16](https://github.com/maoztamir/robomaster-s1-jetson)</sup> |
| S1 needs a new battery | Buy a genuine one; the robot checks it<sup>[17](https://hackaday.io/project/167276-dji-robomaster-s1-hacks)</sup> |

Opening the S1's side panels likely voids the warranty<sup>[17](https://hackaday.io/project/167276-dji-robomaster-s1-hacks)</sup>. Check the current RoboMaster manual before using any part in competition.

## Read next

- **[RoboMaster EP control from a Raspberry Pi 5 over USB](https://github.com/srigan-s/SchemParserBotHTN2026)** `EN`: Start here with an EP: short Raspberry Pi 5 setup over USB, with chassis, arm and gripper test scripts.
- **[Web portal for the RoboMaster S1 over the raw DUML protocol](https://github.com/markwinap/robomaster_web)** `EN`: Start here with an S1: hardware-tested control on current firmware, with ports, commands and measured speeds.
- **[ROS 2 driver, messages and URDF models for the RoboMaster EP and S1](https://github.com/jeguzzi/robomaster_ros)** `EN`: Next step for mapping: ROS 2 driver for EP and S1, with install steps, the needed SDK fork and launch options.
- **[Wits RoboMaster S1 platform for Raspberry Pi with ROS 2](https://github.com/AllyBarry/s1-robomaster)** `EN`: Raspberry Pi and CAN build for the S1 to copy, with a ROS 2 bridge and topic list.
- **[robomaster_can_controller: drive a RoboMaster chassis over CAN from C++ or Python](https://github.com/iml130/robomaster_can_controller)** `EN`: C++ and Python CAN library for driving the chassis, with command and feedback reference.
- **[RS485 protocol, C driver and adapter board for the DJI M3508I motor (S1 and EP)](https://github.com/ChenYehuiCN/m3508i)** `EN`: For custom controllers: S1 and EP wheel motor protocol, C driver, STM32 example and RS485 adapter board design.

<details><summary>Sources (21)</summary>

1. [App-free RoboMaster S1 control: protocol analysis, voice via MCP, and ROS 2 mapping (4 parts)](https://qiita.com/tamaki_omoto/items/a1288f39a73954406a64)
2. [BPi: RoboMaster EP robot that maps, navigates and collects bottles](https://github.com/20040910FBY/BPi-Cleanup-Bot), 2026
3. [Web portal for the RoboMaster S1 over the raw DUML protocol](https://github.com/markwinap/robomaster_web), 2026
4. [RoboMaster EP exploration template with SLAM and a web dashboard](https://github.com/YABYABuwu/Final_Assignment), 2026
5. [RoboMaster EP student project with 2D simulator (ESIGELEC)](https://github.com/PierreOlivier-28/robomaster-projet_EP), 2026
6. [ROS 2 driver, messages and URDF models for the RoboMaster EP and S1](https://github.com/jeguzzi/robomaster_ros), 2026
7. [robomaster_can_controller: drive a RoboMaster chassis over CAN from C++ or Python](https://github.com/iml130/robomaster_can_controller), 2024
8. [Vega: RoboMaster S1 controller replaced with a Raspberry Pi 4 and CAN HAT](https://github.com/BaptisteCarbillet/Vega), 2025
9. [RoboMaster S1 and EP simulator for CoppeliaSim](https://github.com/jeguzzi/robomaster_sim), 2026
10. [Autonomous rust inspection with RoboMaster EP Core](https://github.com/faajmid/DJI-RoboMaster-AI-Rust-Inspection), 2026
11. [Trajectory tracking on RoboMaster EP Core: pole placement, LQR and servo control](https://github.com/danizvoyager/Trajectory-Tracking-Control-of-Differential-Drive-Mobile-Robot), 2026
12. [RoboMaster EP/S1 command line, joystick and LeRobot recording tools](https://github.com/tiry/RoboMaster-Playground), 2026
13. [RoboMaster EP control from a Raspberry Pi 5 over USB](https://github.com/srigan-s/SchemParserBotHTN2026), 2026
14. [RoboMaster EP mapping and navigation workspace for ROS Noetic](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros1), 2026
15. [Wits RoboMaster S1 platform for Raspberry Pi with ROS 2](https://github.com/AllyBarry/s1-robomaster), Wits RoboMaster S1 Platform, 2026
16. [ROS 2 platform for the RoboMaster S1 with Jetson Orin Nano and direct CAN](https://github.com/maoztamir/robomaster-s1-jetson), 2026
17. [RoboMaster S1 teardown and bus sniffing log on Hackaday.io](https://hackaday.io/project/167276-dji-robomaster-s1-hacks)
18. [ROS 2 driver for RoboMaster S1 and EP with S1 Wi-Fi backends](https://github.com/tatsuyai713/robomaster_ros), 2026
19. [Memory-efficient NoMaD visual navigation on a DJI RoboMaster](https://github.com/Moreno-Nautilus/visual-navigation-using-transformers-compressed_nomad-), 2026
20. [RoboMaster S1/EP base ROS 2 driver over CAN (robomaster_core)](https://github.com/iml130/robomaster_core), 2025
21. [Basic Program Architecture for an Infantry Robot Using the RoboMaster EP SDK (2024)](https://bbs.robomaster.com/article/9628), 2024

</details>

<sub>Written from 433 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
