# SMBU Polar Bear custom client v1.0.1: Python operator client for the 2026 protocol

<!-- source: https://github.com/ZEALHT001/robomaster_custom_client -->
<!-- section: embedded/referee-ui -->
<!-- about: Basic Python/tkinter client for the 2026 RoboMaster protocol with MQTT/Protobuf messages, UDP video, map targets, an offline test mode and a serial fallback. -->

A Windows desktop client that connects to the RoboMaster server over MQTT with Protobuf messages, shows match state and UDP video in a tkinter window, and sends map targets and remote control commands. By the Polar Bear team (SMBU). Early version; the README warns the MQTT link may fail with the student engine.

[Repository](https://github.com/ZEALHT001/robomaster_custom_client) · Python · Polar bear (Shenzhen MSU-BIT University) · 2026 · license: not stated · last change 2025-12-15

## What you need

- Windows (the only system the README lists as tested)
- Python 3.8 or newer, 3.11 recommended
- Python packages: paho-mqtt, protobuf, opencv-python, pillow, pyserial
- protoc, the Protobuf compiler (Windows build)
- Full version of RoboMaster Engine/Server, reachable at 192.168.12.1:3333
- Optional: serial (COM) cable to the main controller for the fallback mode

## Build and run

1. Install packages: `pip install paho-mqtt protobuf opencv-python pillow pyserial`.
2. Put `protoc.exe` in the project root and run `protoc --python_out=generated proto/robomaster.proto` there. This creates `generated/robomaster_pb2.py`.
3. Check `SERVER_IP` (192.168.12.1) and `MQTT_PORT` (3333) in `config.py`, and create a `logs/` folder.
4. On the engine PC, set the main IP to 192.168.1.2 and add 192.168.12.1 as a secondary IP. Start `RoboMasterEngine.exe` and a simulated 1v1 or 3v3 match.
5. Run `python src/client.py`. The console prints "Connected successfully", or "Connection failed" and then enters simulation mode.
6. In the window, enter X and Y and click "Send Map Target", or click "Send RemoteControl". Check `logs/client.log` for the result.
7. To test without the engine, run `utils/simulate_server.py` (local broker), set the IP to `localhost` and the port to 1883 in `config.py`, then start the client.
8. Serial fallback: set `COM_PORT` (example `COM3`) in `src/serial_client.py`, then run `python src/serial_client.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZEALHT001/robomaster_custom_client/blob/master/README.md) | Setup, run steps, test checklist and troubleshooting, in Chinese |
| [`config.py`](https://github.com/ZEALHT001/robomaster_custom_client/blob/master/config.py) | Server IP and MQTT port |
| `src/client.py` | Main program: MQTT link, tkinter window and video display |
| `src/serial_client.py` | Fallback client that sends and receives serial protocol frames |
| `proto/robomaster.proto` | Protobuf message definitions |
| [`generated/`](https://github.com/ZEALHT001/robomaster_custom_client/tree/master/generated) | Output folder for the Python classes made by protoc |
| `utils/simulate_server.py` | Local broker for tests without the engine |
| [`requirements.txt`](https://github.com/ZEALHT001/robomaster_custom_client/blob/master/requirements.txt) | Python dependency list |

## Good to know

- The README says the student version of the engine may not support MQTT, so the connection fails. It advises asking DJI for the full version.
- The README asks for an MQTT test once a full engine is obtained, which suggests the link had not been confirmed against a real server.
- If the connection fails, ping 192.168.12.1, check the firewall, and check that ports 3333 and 3334 are listening: `netstat -an | Select-String "3333"` in PowerShell.
- Simulation mode only prints test send and receive data to the console. It checks the Protobuf logic, not the network link.
- Video arrives over UDP port 3334 and is shown inside the window; press `q` to close it. The README does not state the codec, resolution or latency.
- The controls described are basic: X/Y fields for a map target and a button that sends a RemoteControl message. The overview also lists graphics drawing but gives no steps for it. No key bindings or custom controller support are described.
- The status display covers game stage and red score, plus a list of events with ID and parameter. No other match data is mentioned for the window.
- No license is stated, so ask the authors before reusing the code.
- This note is based on the README and the top-level file list only. The source code was not read, so check the message definitions against the current official protocol.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
