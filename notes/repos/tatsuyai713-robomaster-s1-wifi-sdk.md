# RoboMaster S1 Wi-Fi SDK: unofficial Python control of the S1 from a PC

<!-- source: https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK -->
<!-- section: s1-ep/sdk -->
<!-- about: Unofficial Python SDK and GUI apps to control a DJI RoboMaster S1 from a PC over Wi-Fi, directly or through a bridge program on the robot; the bridge is not fully verified on hardware. -->

Unofficial Python SDK and GUI apps to control a DJI RoboMaster S1 from a PC over Wi-Fi, directly (SOLO SDK) or through a bridge program stored on the robot (LAB SDK). The LAB app also saves your own Python code as DSP files and loads them onto the S1. Tests replay app traffic; key bridge steps are unverified on a real S1.

[Repository](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK) · Python · license: not stated · last change 2026-12-14

## What you need

- DJI RoboMaster S1
- Windows or Linux PC (setup steps given for both)
- Python 3.10 or later with Tkinter
- Pillow 10 or later
- `LAB-SDK` package from this repository with its `media` extra
- Wi-Fi network that lets the S1 and PC reach each other
- On Ubuntu, `python3-venv` and `python3-tk` if missing

## Build and run

1. Windows, in the repository root: `py -3 -m venv .venv-lab`, then `.\.venv-lab\Scripts\python.exe -m pip install -e "./LAB-SDK[media]" "Pillow>=10"`. On Linux use `python3` and `.venv-lab/bin/python`.
2. Close the official RoboMaster app and other SDK apps. Put the S1 and PC on the same Wi-Fi; first-time Wi-Fi setup is in `docs/getting-started.md`.
3. Start the GUI: `.\.venv-lab\Scripts\python.exe .\robomaster_s1_lab_app.py`.
4. Press Search or type the Robot IP, check AppID (default `b6359877`), Control UDP 40923 and Telemetry UDP 42024, then press Connect.
5. First use: lift the wheels off the ground. Select `LabBridge.dsp`, press Register Autonomous, confirm the overwrite and wait for "Registration acknowledged".
6. Press the autonomous program button on the side of the robot, then Start Bridge. Check for "Host bridge running" and a changing `seq` value in Lab Telemetry.
7. Later sessions: Connect, robot side button, Start Bridge. To finish: Stop Bridge, confirm the robot has stopped, then Disconnect.
8. For direct control with no program stored on the robot, use `robomaster_s1_sdk_app.py` and follow `SDK/README.md`, in a separate virtual environment.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK/blob/main/README.md) | Setup, connection settings, bridge registration and fault table, in Japanese |
| `docs/getting-started.md` | First-time setup, including Wi-Fi |
| [`robomaster_s1_lab_app.py`](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK/blob/main/robomaster_s1_lab_app.py) | GUI to write, upload and register programs and run the bridge |
| [`robomaster_s1_sdk_app.py`](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK/blob/main/robomaster_s1_sdk_app.py) | GUI for direct control without a program on the robot |
| [`LAB-SDK/`](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK/tree/main/LAB-SDK) | Bridge-based SDK, its README and tests |
| [`SDK/`](https://github.com/tatsuyai713/RoboMaster-S1-WiFi-SDK/tree/main/SDK) | Direct-control SOLO SDK and its README |
| `lab/programs/LabBridge.dsp` | Bridge program that runs on the S1 |
| `docs/protocol.md` | Ports and communication paths |
| `docs/lab-sdk-api.md` | LAB SDK API; the SOLO API is in `docs/sdk-api.md` |
| `docs/lab-lifecycle.md` | Temporary and button start, connect and shutdown order |
| `docs/troubleshooting.md` | Detailed fault finding |
| `docs/development.md` | Tests, DSP file generation and checks to make after changes |

## Good to know

- Not verified on a real S1: overwriting the stored program with the supplied `LabBridge.dsp`, starting it by button after a power cycle, and connecting to it from the PC. Tests replay responses recorded from the official app.
- Register Autonomous replaces the program now assigned to the robot's button. Keep the original project in the official app so it can be registered again.
- The Python call `register_autonomous_bridge()` overwrites that program without the confirmation the GUI shows. Keep it out of normal startup code.
- Bridge UDP traffic and FTP transfers are not encrypted. The README says to use a trusted closed network.
- Both SDKs import as `robomaster`, so each needs its own virtual environment.
- Changing a UDP port means editing `COMMAND_PORT` or `TELEMETRY_PORT` in `LabBridge.dsp`, matching it in the GUI, then reconnecting and registering again.
- Other ports: search uses UDP 45678, robot control normally uses PC UDP 10609 and robot UDP 10607, and FTP uses TCP 21 plus a data connection. The official app can hold the search port and cause `WinError 10013`.
- No repository-wide license file. The README tells users to ask the rights holders about redistribution and derivative work.
- The README is in Japanese, not Chinese. The ROS 2 driver is a separate repository, `tatsuyai713/robomaster_ros`, which includes this SDK as a submodule.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
