# custom-terminal-ui: RM2027 custom client patches, protocol file and mock referee servers

<!-- source: https://github.com/herrymen/custom-terminal-ui -->
<!-- section: embedded/referee-ui -->
<!-- about: Patches for the ACE RM26 custom client with an RM2027 V1.0.0 protocol file, mock referee servers, an H.265 test streamer and an infantry HUD. -->

Archive of work on the ACE-Algorithm RM26 custom client (operator PC program): build fixes, move to the RM2027 V1.0.0 protocol, hardware-free test scripts and a changed infantry HUD. Published by herrymen, team not stated. It holds patches and scripts, not a full client.

[Repository](https://github.com/herrymen/custom-terminal-ui) · C++ · 2027 · license: not stated · last change 2026-12-03

## What you need

- Source of ACE-Algorithm/ACE_RM26_CustomClient (C++, GLFW, Vulkan, ImGui)
- Linux; the README discusses Ubuntu 22.04
- CMake 3.24 or later but below 4; 3.31.x recommended
- Python with pip, for the mock scripts and the CMake install
- Optional USB camera at `/dev/video0` for the simulated video link
- Optional NVIDIA GPU with official driver for `hevc_cuvid` hardware decoding

## Build and run

1. Get the base client source from `ACE-Algorithm/ACE_RM26_CustomClient`.
2. Install a suitable CMake with `pip install "cmake<4"`, then run `hash -r` so bash finds the new version.
3. Copy the files in `scripts/` to the root of the base client.
4. Run `chmod +x run_dev.sh`, then `./run_dev.sh`. It does an incremental build and starts MQTT (port 3333), the video stream (port 3334), mock referee data and the client, with a built-in color test source.
5. For other video sources, use `./run_dev.sh cam` for the USB camera or `./run_dev.sh demo.mp4` to loop a local video.
6. In the client, press `I` to toggle the UDP inversion setting if colors look wrong. Press `Esc` to release the mouse and open the settings panel.

## Where things are

| Path | What is there |
|---|---|
| `scripts/run_dev.sh` | One-command build and start of the whole local test setup |
| `scripts/mock_server_rm27.py` | Mock referee system for the RM27 protocol, including control degree, 8 robots and 42 mm permission for the heavy loadout |
| `scripts/mock_server.py` | Mock referee system for the RM26 protocol |
| `scripts/mock_video_streamer.py` | Low-latency H.265 streamer: USB camera, local video or test source |
| `proto/messages_rm27.proto` | RM2027 custom client protocol V1.0.0 definitions |
| `src_patches/infantry_custom_telemetry.h` | 32-byte struct for 0x0310 (CustomByteBlock) data between the robot's embedded control or vision code and the client |
| `src_patches/crosshair.cpp` | Infantry crosshair layer: barrel heat arc with Q0/Q2 red lines, 60 J buffer energy arc, video loss countdown |
| `src_patches/robot_status_panel.cpp` | Infantry status panel: 25 m/s muzzle speed warning and graded module offline alarms |
| `docs/conversation.md` | Full question-and-answer log: build problems, UI framework comparison, RM27 rules, field-by-field protocol migration |

## Good to know

- The README gives no steps for applying `src_patches/` or swapping in the RM27 protocol file. Expect to compare them with the base client by hand.
- The README does not say which base client commit the patches match.
- CMake 3.22, the Ubuntu 22.04 default, lacks `DOWNLOAD_EXTRACT_TIMESTAMP`. CMake 4.x fails on the older Boost.Locale because of stricter `source_group(TREE ...)` path checks.
- In a virtual machine without a passed-through NVIDIA GPU, `Cannot load libnvcuvid.so.1` is expected. The decoder falls back to `hevc` on the CPU.
- The HUD changes are for infantry only. The README describes no layouts for other robots.
- The README reports no latency figures and no test on a real robot or with the official referee system.
- The protocol file is for V1.0.0. Compare it with the current official RM2027 protocol before use.
- No license is stated for this repository, and the README does not give the base client's license.
- The detailed reasoning is in `docs/conversation.md`, a technical conversation log. The README is in Chinese, so plan on translating.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
