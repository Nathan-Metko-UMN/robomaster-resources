# dgzx-robomaster Pi-robot: Raspberry Pi to RoboMaster robot serial link, Team EOR (DGZX)

<!-- source: https://github.com/Aunnno/dgzx-robomaster-converstion-Pi-robot -->
<!-- section: s1-ep/projects -->
<!-- about: Two Python scripts from Team EOR (DGZX) for a 115200 baud serial link between a RoboMaster robot and a Raspberry Pi, with handshake, heartbeat, skill triggers and status codes. -->

Two small Python scripts by Team EOR from DGZX that link a RoboMaster robot and a Raspberry Pi over serial. The robot sends a handshake, numbered skill triggers and heartbeats; the Pi answers with status codes. It is an early framework: the Pi's reply code is still passed in as a plain number.

[Repository](https://github.com/Aunnno/dgzx-robomaster-converstion-Pi-robot) · Python · EOR (DGZX) · license: not stated · last change 2025-06-26

## What you need

- Raspberry Pi
- RoboMaster robot whose Python environment provides `serial_ctrl` (model not stated)
- Serial connection at 115200 baud, 8 data bits, 1 stop bit, no parity
- Python with the `serial` module on the Pi side (version not stated)

## Build and run

1. On the Pi side, edit `ser.port` in `Connect.py`. It is set to `COM3`, a Windows port name; the other settings are 115200 baud, 8N1, 0.2 s timeout.
2. Start the Pi side first. Its `conv_init()` is meant to wait for code 1001 from the robot and send 1001 back.
3. On the robot side, call `conv_init()` from `pc-to-robot.py`. It sends 1001 and waits up to 10 s for a reply.
4. Call `send(skill_num)` with your own skill number to trigger a skill. It waits up to 1.5 s and returns True only if the reply is 1001.
5. While a skill runs, the robot should send data at intervals; `heart(num)` on the Pi replies with status code `num`. The README describes the robot-side heartbeat but shows no function for it.
6. Pass reply codes to `inv(accept)` on the robot side. It prints a message for most codes and returns 1 for 1001 or 1003, and 0 for 1004, 1005, 1102, 1103 or no reply (`False`).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Aunnno/dgzx-robomaster-converstion-Pi-robot/blob/main/README.md) | Chinese explanation of both scripts, with code excerpts and the full code table |
| [`PC-To-Robot/`](https://github.com/Aunnno/dgzx-robomaster-converstion-Pi-robot/tree/main/PC-To-Robot) | Holds `pc-to-robot.py`, the robot (operator) side: handshake, skill trigger, reply decoding |
| [`Pi-And-Robot/`](https://github.com/Aunnno/dgzx-robomaster-converstion-Pi-robot/tree/main/Pi-And-Robot) | Holds `Connect/Connect.py`, the Raspberry Pi side: port setup, handshake, heartbeat reply |

## Good to know

- Message codes: 1001 handshake, 1002 heartbeat, 1003 skill started, 1004 skill closed, 1005 end communication.
- Status codes: 1100 all normal, 1101 connection failed, 1102 skill failed to start, 1103 skill failed while running.
- As shown in the README, `inv()` has no branch for 1100 or 1101, and `send()` has none for 1003 or 1100, so those replies return None.
- Likely bug: with pyserial, `ser.write(1001)` and `ser.write(num)` do not send a number as text; write needs bytes. Encode the value and add a line ending, since the robot reads lines.
- Likely bug: the Pi handshake is described as blocking forever, but the port timeout is 0.2 s. An empty read would make `int()` raise an error.
- Likely bug: `ser.readline(1.5)` is described as a 1.5 s timeout, but in pyserial that argument is a size limit. Set `ser.timeout` instead.
- Planned but not done according to the README: run the Pi connection code in its own thread and take the status code from `main()`.
- Messages are bare numbers. The README describes no checksum, packet framing or automatic reconnect.
- Not stated: robot model, wiring, dependency versions, test results and license. The repository was last changed on 2025-06-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
