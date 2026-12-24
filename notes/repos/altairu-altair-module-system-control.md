# Altair Module System: Windows CAN control app for RoboMaster and RobStride motors

<!-- source: https://github.com/Altairu/Altair_module_system_control -->
<!-- section: tools/debugging -->
<!-- about: Windows 11 app (Rust, Tauri) that controls RoboMaster and RobStride motors, servos and valves over Ethernet-CAN or USB-CAN, with PID, gamepad, Blockly and Python support. -->

A Windows 11 desktop app that drives motors, servos and solenoid valves over CAN from a PC, with a GUI, gamepad input and Blockly or Python programs. It is the control software for the author's own Altair Module System, not code for a specific RoboMaster robot. The PC version is listed as v3.0.0; an Android app is in beta.

[Repository](https://github.com/Altairu/Altair_module_system_control) · JavaScript · license: see repository · last change 2026-12-23

## What you need

- Windows 11 PC with WebView2 (standard in Windows 11)
- Ethernet-CAN board (LANtoCAN, default `192.168.2.123:5000`) or a USB-to-CAN adapter using serial slcan
- Wired LAN adapter with a fixed IP, if the Ethernet-CAN board is used
- RoboMaster motors: M3508 P19, M2006 P36 or GM6020
- RobStride motors: RS00 to RS06, on 1 Mbps CAN with 29-bit extended frames
- Altair modules: MDD, servo and solenoid valve
- Optional: gamepad, including PS3 or PS5; a PS3 pad may need an extra Windows driver
- For source builds: Rust with Cargo (Tauri v2); no Node.js, npm or ROS2
- For the mobile app: Android 8.0 or later, and the Ethernet-CAN board reached through a Wi-Fi router or a USB-C Ethernet adapter

## Build and run

1. Install: download `altair_module_system_control_setup.exe` from GitHub Releases and run it. No administrator rights are needed.
2. Or run `.\altair_module_system_control.exe` from the project root. Add `--server` to run it as a background web server without a window.
3. To build from source, run `cargo build --release`.
4. For Ethernet-CAN, set the PC's wired adapter to `192.168.2.100`, mask `255.255.255.0`. In the Connection panel choose Ethernet, check `192.168.2.123` and port `5000`, then press Connect.
5. For USB-to-CAN, choose the USB tab, tick automatic search or pick the COM port, then press Connect.
6. On the Dashboard press Add Module, choose the type and set its ID. With Ethernet-CAN, each module can use CAN1, CAN2, both, or the global setting.
7. Set the control mode and PID gains, then press Send Params & Start. Turn on the UI control toggle on a module card to send slider and button changes live.
8. For the Android debug build, run `.\gradlew.bat assembleDebug` in `Altair_module_system_control_mobile`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Altairu/Altair_module_system_control/blob/main/README.md) | Setup, connection, CAN IDs and control modes, in Japanese |
| [`src/`](https://github.com/Altairu/Altair_module_system_control/tree/main/src) | Source folder, next to `Cargo.toml` and `build.rs`; contents not listed |
| [`altair_core/`](https://github.com/Altairu/Altair_module_system_control/tree/main/altair_core) | Separate folder, by name the core code; the README does not describe it |
| [`js/`](https://github.com/Altairu/Altair_module_system_control/tree/main/js) | JavaScript for the user interface, used with `index.html` and `css/` |
| [`profiles/`](https://github.com/Altairu/Altair_module_system_control/tree/main/profiles) | By name, the JSON module profiles that the app can save, import and export |
| [`user_behaviors/`](https://github.com/Altairu/Altair_module_system_control/tree/main/user_behaviors) | By name, user-written automatic programs (Python or Blockly) |
| [`Altair_module_system_control_mobile/`](https://github.com/Altairu/Altair_module_system_control/tree/main/Altair_module_system_control_mobile) | Android app, v0.2.0-beta: CAN bus monitor and simple module tests |
| [`docs/`](https://github.com/Altairu/Altair_module_system_control/tree/main/docs) | Documentation folder; contents not described in the README |
| [`FUTURE_PLANS.md`](https://github.com/Altairu/Altair_module_system_control/blob/main/FUTURE_PLANS.md) | Planned work, by its file name |
| [`tauri.conf.json`](https://github.com/Altairu/Altair_module_system_control/blob/main/tauri.conf.json) | Tauri app configuration, including the version number |
| [`.github/`](https://github.com/Altairu/Altair_module_system_control/tree/main/.github) | Holds `workflows/release.yml`, which builds the `.exe` and publishes releases |
| [`LICENSE`](https://github.com/Altairu/Altair_module_system_control/blob/main/LICENSE) | License text; read it before reuse |

## Good to know

- M3508 and M2006 take current commands: IDs 1 to 4 on `0x200`, IDs 5 to 8 on `0x1FF`, feedback on `0x201` to `0x208`. Commands that share a CAN ID are packed into one 8-byte frame.
- GM6020 takes voltage commands: IDs 1 to 4 on `0x1FF`, IDs 5 to 7 on `0x2FF`, feedback on `0x205` to `0x20B`. These ranges overlap with M3508 and M2006 IDs 5 to 8, so plan IDs before mixing motors on one bus.
- RoboMaster modes are `current`, `voltage`, `speed_pid` and `position_pid`. Default gains are P only (`vel_kp=20.0`, `pos_kp=3.0`, I and D at 0.0), so expect to tune them.
- RobStride modes are `speed` (rpm), `position` (deg), `current` (A) and `mit`. Motor IDs run from 1 to 127.
- Python and Blockly programs use `RobomasClient` and `RobStrideClient`, with calls such as `set_speed`, `set_position`, `reset_zero` and `get_feedback`.
- The README cites 100 Hz control over the CAN adapters. Generated programs can run at 100, 500 or 1000 Hz (default 1000 Hz). No latency or loop timing measurements are given.
- Control runs on a Windows PC. The README mentions no referee system, power limit or barrel heat support, so it looks better suited to bench tests and mechanism trials than to a match robot.
- The app checks GitHub Releases at startup and can replace its own `.exe` when the user clicks the update button. Keep a copy of a version that works for you.
- GitHub does not recognize a standard license (NOASSERTION), and the README does not state the terms. Read `LICENSE` before reusing code. The README names no Ethernet-CAN board supplier or design files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
