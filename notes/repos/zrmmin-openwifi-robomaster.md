# OpenWiFi-Robomaster: Tkinter GUI controller for RoboMaster EP/S1 (plaintext SDK, TCP)

<!-- source: https://github.com/zrmmin/OpenWiFi-Robomaster -->
<!-- section: s1-ep/projects -->
<!-- about: Python Tkinter app to drive a RoboMaster EP/S1 over the plaintext SDK (TCP), with live video, chassis, gimbal and arm panels, and gamepad control. -->

Python desktop app that drives a DJI RoboMaster EP or S1 over TCP on a local network, with live camera video and panels for connection, chassis, gimbal and arm. The author's team is not stated. It targets the EP/S1 education robots, not custom competition robots.

[Repository](https://github.com/zrmmin/OpenWiFi-Robomaster) · Python · license: not stated · last change 2025-10-15

## What you need

- DJI RoboMaster EP or S1 with the plaintext SDK port enabled
- Computer on the same local network as the robot
- Python 3.x with `tkinter`
- Libraries listed in `requirements.txt`
- `pygame` for gamepad mode
- Optional gamepad; default axis binding is for an Xbox gamepad on Windows
- Windows, macOS or Linux (cross-platform support is described as theoretical)

## Build and run

1. Optional: activate a Python virtual environment. The README example for Windows PowerShell is `.\venv\Scripts\Activate.ps1`; `venv` is not in the file list, so create it first.
2. Install the libraries with `pip install -r requirements.txt`. If `pygame` is not included, run `pip install pygame`.
3. Put the computer and robot on the same local network, make sure the robot's plaintext SDK port is on, and let the program through the firewall.
4. Start the app with `python robomaster_gui_controller.py`.
5. Enter the robot's IP address, click the connect button, then click the button that starts video.
6. On the basic control tab, choose continuous, single-step or gamepad mode.
7. For a gamepad, open the gamepad settings tab first to bind axes, invert them if needed and check the live axis values.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/zrmmin/OpenWiFi-Robomaster/blob/main/readme.md) | Chinese README: features, setup, operation and notes |
| [`robomaster_gui_controller.py`](https://github.com/zrmmin/OpenWiFi-Robomaster/blob/main/robomaster_gui_controller.py) | Main program, the script the README says to run |
| [`requirements.txt`](https://github.com/zrmmin/OpenWiFi-Robomaster/blob/main/requirements.txt) | Python dependency list |
| [`robomaster_control_plan.md`](https://github.com/zrmmin/OpenWiFi-Robomaster/blob/main/robomaster_control_plan.md) | Control plan document, judging by its name; the README does not describe it |
| [`robomaster_gui_controller.spec`](https://github.com/zrmmin/OpenWiFi-Robomaster/blob/main/robomaster_gui_controller.spec) | Probably a PyInstaller packaging file, judging by its name |
| [`dist/`](https://github.com/zrmmin/OpenWiFi-Robomaster/tree/main/dist) | Probably packaged build output; contents not listed |
| [`RoboMaster-SDK-master/`](https://github.com/zrmmin/OpenWiFi-Robomaster/tree/main/RoboMaster-SDK-master) | Appears to be a bundled copy of the RoboMaster SDK |
| [`examples/`](https://github.com/zrmmin/OpenWiFi-Robomaster/tree/main/examples) | Examples folder; contents not described |
| [`src/`](https://github.com/zrmmin/OpenWiFi-Robomaster/tree/main/src) | Source folder; its relation to the GUI script is not explained |
| [`test/`](https://github.com/zrmmin/OpenWiFi-Robomaster/tree/main/test) | Test folder; contents not described |

## Good to know

- Continuous mode keeps the robot moving until stop is pressed. Single-step mode makes one short move and stops, which suits fine adjustment.
- In gamepad mode, pure sideways motion switches to direct wheel speed commands for more accurate mecanum wheel movement.
- Any gamepad axis can be bound to forward/back, sideways or rotation, and inverted. Other gamepads than an Xbox one on Windows may need rebinding.
- The author says earlier versions lost the connection because the heartbeat interval was too long and some commands were wrong, and that this is fixed. No test data is given.
- Without `pygame`, the app shows a notice and disables gamepad mode.
- The README does not explain how to enable the plaintext SDK port or find the robot's IP address.
- No license is stated.
- The repository was created on 2025-10-14 and last changed on 2025-10-15.
- This note is based on the README and top-level file list only; the code was not read or run.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
