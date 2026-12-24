# Nexus X5: RDK X5 remote development toolkit with RoboMaster CAN motor control

<!-- source: https://github.com/Szturin/Nexus-X5 -->
<!-- section: vision/deployment -->
<!-- about: Python toolkit for the RDK X5 board with RoboMaster ESC control over CAN, PC camera streaming to on-board YOLO inference, a browser dashboard and SSH deployment scripts. -->

Python libraries and setup scripts for the D-Robotics RDK X5 board: a CAN/CAN FD library with the RoboMaster ESC protocol, PC camera streaming to on-board YOLO inference, and SSH deployment from Windows. It is a general toolkit, not code for a specific robot. Team and season are not stated.

[Repository](https://github.com/Szturin/Nexus-X5) · Python · license: MIT · last change 2026-03-02

## What you need

- D-Robotics RDK X5 board (Sunrise 5, 8-core A55, 8 GB RAM, Bayes-e BPU with 10 TOPS INT8)
- TCAN4550 SPI-to-CAN FD controller
- RoboMaster ESCs and motors on the CAN bus (1 Mbit/s in the examples)
- Windows 10/11 PC with WSL2 and a camera
- Wi-Fi 5 or gigabit Ethernet between PC and board
- Board: Python >= 3.10, python-can >= 4.0, OpenCV >= 4.0, NumPy >= 1.20
- PC: Python >= 3.8, OpenCV >= 4.0, ED25519 SSH key created in WSL
- ROS 2 on the board for the YOLO node example (version not stated)

## Build and run

1. On the PC, run `git clone https://github.com/Szturin/Nexus-X5.git` and enter the cloned folder.
2. Create a key with `wsl ssh-keygen -t ed25519 -f ~/.ssh/id_rdk_x5 -N ""`, then copy it with `wsl ssh-copy-id -i ~/.ssh/id_rdk_x5.pub sunrise@<board-ip>`.
3. In WSL `~/.ssh/config`, add `Host nexus` with HostName `rdkx5-nexus.local`, User `sunrise` and IdentityFile `~/.ssh/id_rdk_x5`. Check it with `wsl ssh nexus "echo ok"`.
4. From the repository folder in WSL, run `bash scripts/setup_board.sh`. This 7-step wizard sets up the board over SSH; each step can be skipped.
5. On the board, check CAN in Python: `from rdkcan import selftest`, then `selftest('can0', count=100)` for a loopback test.
6. To drive motors, open `CANBus(bitrate=1000000)` and send `RoboMasterMotor.pack_current(0x200, [1000, -500, 2000, 0])`. Read replies with `parse_feedback(msg)`.
7. For vision, start `python -m cambridge.server` on the PC. `scripts\cam_autostart_setup.bat` makes it start at boot.
8. On the board, run `python3 cambridge/examples/yolo_tros_node.py --model /opt/hobot/model/x5/basic/yolov8_640x640_nv12.bin`, then open `http://rdkx5-nexus.local:8080`.

## Where things are

| Path | What is there |
|---|---|
| `rdkcan/protocol.py` | RoboMaster ESC protocol: packs current commands and parses motor feedback |
| `rdkcan/bus.py` | CANBus class: send, receive, periodic send and statistics |
| `rdkcan/utils.py` | CAN interface setup, loopback self-test and status queries |
| `examples/motor_control.py` | RoboMaster motor control example |
| `examples/basic_can.py` | Basic CAN send and receive example |
| `cambridge/server.py` | PC camera server: MJPEG on port 9200 with UDP broadcast for discovery |
| `cambridge/streamer.py` | Sends results back as MJPEG and serves the browser dashboard on port 8080 |
| `cambridge/examples/yolo_tros_node.py` | Complete YOLO example running on the BPU as a ROS 2 node |
| `scripts/setup_board.sh` | Interactive 7-step board deployment wizard, run from WSL |
| [`tools/`](https://github.com/Szturin/Nexus-X5/tree/main/tools) | SSH wrapper, login screen setup and package mirror script |
| [`tests/`](https://github.com/Szturin/Nexus-X5/tree/main/tests) | CAN loopback, rdkcan and camera connection tests |
| `docs/architecture.md` | Architecture document |

## Good to know

- Motor commands are raw currents sent to group IDs 0x200 or 0x1FF. Feedback gives motor ID, angle, speed, current and temperature. The README API lists no speed or position controller, so expect to add your own.
- `stop_all()` generates a stop frame for all motors. The README does not mention an automatic stop if the program or link fails.
- The README diagram gives 18 FPS for BPU inference. It does not state the test conditions, latency or detection accuracy.
- The camera is attached to the PC and streamed to the board over the network. The README does not describe a camera connected directly to the board, which a robot would normally need.
- The YOLO example uses a model file from the board's system path. The README mentions no armor plate model, auto-aim, trajectory calculation or referee system support.
- The wizard's listed steps deploy only `rdkcan`. The README does not say how to copy `cambridge/` to the board, which the YOLO example needs. The wizard also changes the hostname, login screen and package mirrors; review or skip the mirror step outside China.
- The README's WSL path for the repository is the author's own folder. Replace it with your clone location. The SSH config also turns off strict host key checking.
- The README has English sections for the overview and quick start, but the API tables are in Chinese. Contributors are asked to write code comments in Chinese.
- MIT license. The repository was created and last changed on 2026-03-02, so there is no sign of later maintenance.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
