# Controlry: motor control training simulator for embedded control recruits (Dream Chaser)

<!-- source: https://github.com/Santerc/Controlry -->
<!-- section: embedded/tools -->
<!-- about: Windows motor simulator for training embedded control recruits, using a simple packet format over TCP, with UART support for a real microcontroller. -->

Teaching tool for RoboMaster embedded control training, not robot firmware. Trainees close a control loop on a simulated motor on Windows over TCP, or work with a physical microcontroller over UART. Written by a retired embedded control member of DreamChaser (Beijing Institute of Technology).

[Repository](https://github.com/Santerc/Controlry) · ShaderLab · DreamChaser (Beijing Institute of Technology) · license: MIT · last change 2025-06-21 · **[Code tour](../code-tours/santerc-controlry.md)**

## What you need

- Windows PC for the simulator
- C++17 for the interface code, which uses ImGui (from the library index, not the README)
- For hardware mode: a microcontroller with UART (model not stated)

## Build and run

1. Read `Backend/readme.md`, which the main README links as the introduction to the TCP communication C++ framework.
2. Start `6020.exe` first. The README warns that it must be running before the control program.
3. Start your control program. It receives feedback packets (angle, angular velocity) and sends back command packets (torque).

## Where things are

| Path | What is there |
|---|---|
| `Backend/readme.md` | Introduction to the C++ framework for TCP communication; read this first |
| [`Backend/`](https://github.com/Santerc/Controlry/tree/main/Backend) | Holds the TCP framework readme; other contents not shown in the listing |
| [`Frontend/`](https://github.com/Santerc/Controlry/tree/main/Frontend) | Contents not shown in the listing |
| [`readme.md`](https://github.com/Santerc/Controlry/blob/main/readme.md) | Overview, packet format and start order |
| [`license`](https://github.com/Santerc/Controlry/blob/main/license) | MIT license text |

## Good to know

- Feedback packet, motor to controller, 11 bytes: byte 0 header 0xA0, byte 1 motor ID (0 to 255), bytes 2-5 angle as float in degrees, bytes 6-9 angular velocity as float in rad/s, byte 10 checksum.
- Command packet, controller to motor, 7 bytes: byte 0 header 0xA1, byte 1 motor ID (0 to 255), bytes 2-5 torque as float in Nm, byte 6 checksum.
- The checksum is the XOR of every byte before it: bytes 0-9 for feedback, bytes 0-5 for commands.
- Units are mixed: angle is in degrees but angular velocity is in rad/s. Convert one of them before combining both in a controller.
- The README does not state float byte order, UART baud rate, TCP address or port, or packet rate.
- The README gives no build steps, compiler or dependency versions, and does not say where to get `6020.exe`. Check `Backend/readme.md`, which was not read for this note.
- The packet format is the project's own simple protocol. The README does not describe CAN communication with a real motor.
- The README reports no motor model details, test results or comparison with a real motor, so simulator accuracy is unknown.
- MIT license. Small project: 7 stars, created 2025-06-10 and last changed 2025-06-21.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
