# MicroPython CAN bus controller for the RoboMaster S1 on STM32

<!-- source: https://github.com/JohnieBraaf/Robomaster-Micropython -->
<!-- section: s1-ep/hacks -->
<!-- about: Known problems and fixes from the issue threads of JohnieBraaf/Robomaster-Micropython. -->

Replaces the S1's Intelligent Controller with a NUCLEO-F767ZI or PYBD-SF6W board on the gimbal's CAN lines, driven from a PC over TCP. Includes patched MicroPython firmware. Moves the chassis only; main.py sets up Ethernet, not Wi-Fi.

[Repository](https://github.com/JohnieBraaf/Robomaster-Micropython) · Python · license: GPL-3.0 · last change 2020-11-22

## Known problems and fixes

- **RoboMaster S1 messages are longer than the 8 byte CAN data field; how are they handled?** Messages are split over consecutive 8 byte frames. Start a new message at 0x55, take the length from the second byte, and process or reject once that length is reached. Several messages can be sent back to back, so split at 0x55. C version: RoboMasterS1Challenge/robomaster_s1_can_hack. ([issue 3](https://github.com/JohnieBraaf/Robomaster-Micropython/issues/3))
- **STM32 board and RoboMaster S1 do not communicate; is a CAN transceiver needed?** Yes, a converter from CAN RX/TX to CAN H/L is needed. Owner says to connect it at the gimbal, for example, and unplug the control unit (the part with antennas). The follow-up question about which pins to use was not answered. ([issue 1](https://github.com/JohnieBraaf/Robomaster-Micropython/issues/1))
- **What are the ways to take over a RoboMaster S1 with your own computer?** Owner names two routes. 1) Root the control unit and install EP binaries: keeps all functions and allows the official SDK with audio/video, but needs strong Linux skills and leaves no room for mistakes. 2) Replace the controller and speak the CAN protocol, as this repository does. ([issue 2](https://github.com/JohnieBraaf/Robomaster-Micropython/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
