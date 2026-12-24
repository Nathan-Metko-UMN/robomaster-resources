# Code tour: Controlry: GM6020 motor control trainer with Unity simulator, DreamChaser (BIT)

<!-- source: https://github.com/Santerc/Controlry -->
<!-- section: embedded/tools -->
<!-- about: Windows motor control trainer: a Unity GM6020 simulator linked by TCP or UART, plus a C++ backend with a speed PID and a live tuning window. -->

A Unity app on Windows simulates one GM6020 motor and exchanges torque and feedback packets over TCP or a serial port. A Windows C++ backend runs a speed PID with a live tuning window. The TCP example is a full loop; no microcontroller firmware is in the file list.

[Repository](https://github.com/Santerc/Controlry) · DreamChaser (Beijing Institute of Technology) · license: MIT · commit `20c77a1` of 2025-06-21 · [README notes](../repos/santerc-controlry.md)

## How it runs

1. Simulator start: `MotorSim.Start()` in `Frontend/GM6020Sim/Assets/Scripts/MotorSim.cs` makes sure a `Motor` exists. The `Motor` constructor sets inertia, damping, friction and load from `PCFingerprint.GetDeviceId()`.
2. Simulator link: `MotorComServer.StartCommunication()` in `Frontend/GM6020Sim/Assets/Scripts/MotorCom.cs` opens a TCP listener on port 6000 (`ComMethod.Tcp`) or a serial port at 115200 baud (`ComMethod.Uart`).
3. Backend start: `main()` in `Backend/example/main.cpp` creates motor ID 0, connects to 127.0.0.1:6000, sets an initial torque of 1.5 Nm, then starts the control and debug threads.
4. Sending: `MotorCommunication::sendThreadFunc()` in `Backend/src/motor_com.cpp` builds the 7-byte command packet (header 0xA1, ID, float torque in Nm, XOR checksum), sends it, then sleeps 1 ms.
5. Simulator exchange: `TcpCommLoop()` in `MotorCom.cs` reads bytes, calls `ProcessReceivedData()`, then `SendFeedbackPacket()`. In TCP mode it blocks on the read, so feedback goes out only after data comes in.
6. Physics: `Motor.Update()` in `MotorSim.cs` runs once per Unity frame. It sums input torque, load, damping and friction, divides by inertia, integrates speed and angle, and turns the rotor model.
7. Receiving: `receiveThreadFunc()` and `processReceivedData()` in `Backend/src/motor_com.cpp` find header 0xA0, check the 11-byte packet, compare the motor ID, and store `currentAngle` and `currentOmega` in `Motor`.
8. Control: `torqueUpdateLoop()` in `Backend/User/src/MotorControl.cpp` runs every 10 ms. It passes `omega_ref` and the measured speed to `SpeedController.compute()` and writes the result with `setTorque()`.
9. Tuning: `Debug_init()` in `Backend/User/src/debug.cpp` exposes `speed_ref`, `kp`, `ki` and `kd` for editing and plots `omega_watch`. `DebugInterface::show()` in `Backend/Tools/src/ui.cpp` draws the window.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/readme.md) | Packet tables for feedback (11 bytes) and command (7 bytes), checksum rule, and the instruction to start `6020.exe` first. |
| [`Backend/example/main.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/example/main.cpp) | Entry point of the C++ example: create motor, connect, start control and debug threads, stop on Enter. |
| [`Backend/User/src/MotorControl.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/User/src/MotorControl.cpp) | The file a trainee edits: 10 ms loop, `SpeedController` gains, `omega_ref`, `omega_watch`. |
| [`Backend/User/src/PidController.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/User/src/PidController.cpp) | PID with a clamped integral and clamped output. All state is public in `PidController.h`. |
| [`Backend/User/src/debug.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/User/src/debug.cpp) | Chooses which variables are editable or plotted, and runs the debug window thread. |
| [`Backend/include/motor.h`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/include/motor.h) | `Motor` interface: `connect`, `setTorque`, `getCurrentAngle`, `getCurrentOmega`. |
| [`Backend/src/motor_manager.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/src/motor_manager.cpp) | `MotorManager` singleton: a map of motors by ID. `connectAll` uses base port plus motor ID. |
| [`Backend/src/motor_com.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/src/motor_com.cpp) | Winsock client, send and receive threads, packet building and parsing. |
| [`Backend/Tools/src/ui.cpp`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/Tools/src/ui.cpp) | Variable editor and waveform viewer built on Dear ImGui and DirectX 11. The middle of this file was not visible for this tour. |
| [`Backend/CMakeLists.txt`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/CMakeLists.txt) | Backend build file. Its contents were not visible for this tour. |
| [`Backend/readme.md`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Backend/readme.md) | Guide to the TCP C++ framework, linked from the main README. Its contents were not visible for this tour. |
| [`Frontend/GM6020Sim/Assets/Scripts/MotorSim.cs`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Frontend/GM6020Sim/Assets/Scripts/MotorSim.cs) | Simulated motor: parameters, friction model, integration, and `SetTorque`, `GetAngle`, `GetSpeed`. |
| [`Frontend/GM6020Sim/Assets/Scripts/MotorCom.cs`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Frontend/GM6020Sim/Assets/Scripts/MotorCom.cs) | TCP server and serial link of the simulator. Part of the packet code was not visible for this tour. |
| [`Frontend/GM6020Sim/Assets/Scripts/MotorUI.cs`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Frontend/GM6020Sim/Assets/Scripts/MotorUI.cs) | On-screen angle, speed, torque, connection status, COM port list and TCP/UART toggle. |
| [`Frontend/GM6020Sim/Assets/Scripts/PCFingerPrint.cs`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Frontend/GM6020Sim/Assets/Scripts/PCFingerPrint.cs) | Hashes PC name, user name and system data into the device ID that sets the motor load. |
| [`Frontend/GM6020Sim/Assets/Scenes/SampleScene.unity`](https://github.com/Santerc/Controlry/blob/20c77a10a2f8e1cd61dd5b9a20e5babc58e24964/Frontend/GM6020Sim/Assets/Scenes/SampleScene.unity) | Unity scene. Inspector values saved here can override the script defaults. |

## To run it on your robot

- Microcontroller: write your own UART code for the README packets. The simulator side uses 115200 baud, 8 data bits, no parity, 1 stop bit, default `COM1` (`MotorCom.cs`); the port can be picked in the UI.
- Motor ID: `Backend/example/main.cpp` uses ID 0, while the script default in `MotorCom.cs` is `motorId = 1` and `MotorSim.cs` creates ID 0. Check the scene value. The backend ignores feedback with another ID.
- Address and port: `Backend/example/main.cpp` hard-codes 127.0.0.1 and `basePort = 6000`. Change them if the simulator runs on another PC or `listenPort` differs.
- Gains: `SpeedController(0.23f, 0.01f, 0.0f, -1.8f, 1.8f, 0.5f)` in `MotorControl.cpp` means kp, ki, kd, output limits of -1.8 and 1.8 Nm, and an integral limit of 0.5 Nm. Retune for your motor.
- More motors: raise `numMotors` in `main.cpp`, provide a server on each port 6000 + i, and extend `torqueUpdateLoop()`, which only controls motor 0. Others keep their initial torque of 1.5 + 0.5 x i Nm.
- Different motor or load: edit the formulas in `Motor.GenerateParameters()` in `MotorSim.cs`. They give inertia, damping, static friction and load torque.
- Another operating system: `motor_com.cpp` uses Winsock and `ui.cpp` uses Win32 and DirectX 11. Both need replacing. `PidController.cpp` also includes `PIDController.h`, which fails on a case-sensitive file system.

## Worth reusing

- `DebugInterface` (`Backend/Tools/include/ui.h`, `ui.cpp`): edit and plot any `float` by pointer. Needs Dear ImGui, Win32 and DirectX 11.
- `PIDController` (`PidController.h`, `PidController.cpp`): small PID with integral and output limits. Needs only the C++17 standard library.
- `processReceivedData()` in `motor_com.cpp`: finds a header in a byte stream, checks the XOR checksum and resynchronizes. Tied to `Motor` and the 11-byte packet.
- `Motor.Update()` in `MotorSim.cs`: simple motor model with inertia, damping, static friction and load. Needs only Unity math and a rotor `Transform`.
- `MotorComServer` in `MotorCom.cs`: Unity component with TCP server and serial port modes. Needs a `MotorSim` reference.

## Watch out

- The load depends on the PC: `GetDeviceId()` hashes PC and user data, so the same gains can act differently on two PCs. Negative IDs are clamped to level 0. Motor values saved in the Unity scene may override this.
- Stopping can hang: `stopDebugThread()` waits for `show()`, which does not check the stop flag. Press Enter in the console, then close the window; closing it first opens a new one. `disconnect()` may also wait on a blocked `recv()`.
- `Frontend/GM6020Sim/Assets/Scripts/main.cpp` uses an older format: a raw 4-byte torque and an 8-byte reply, with no header or checksum. Do not copy it for the current protocol.
- If port 6000 is in use, `TryAlternativePort()` moves the simulator to a port from 6001 to 6010. The backend still connects to 6000, so it misses the simulator. Check the port shown in the simulator.
- The simulator has no torque limit: the 1.8 Nm check in `Motor.Update()` is commented out. Only the backend PID limits torque. No command timeout is visible in the source shown.
- Reconnecting may fail: `MotorCom.cs` calls Unity `Invoke` from background threads, which Unity normally does not allow. The backend does not reconnect either, and `isConnected()` stays true after a lost link. Restart both programs.
- The README gives the feedback angle in degrees, but `MotorSim.GetAngle()` returns radians. The code that fills the packet was not visible, so check the unit before writing a position loop.
- `6020.exe` and the contents of `Backend/third/imgui` are not in the file list shown. Get `6020.exe` or build the Unity project, and check for ImGui before building the backend. No CAN code is shown, so this does not drive a real GM6020.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
