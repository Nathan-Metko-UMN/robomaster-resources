# Daedalus Simulator: prebuilt auto-aim test simulator with C++17 SDK (team not stated)

<!-- source: https://github.com/biqibao112212-bot/daedalus-simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Prebuilt Daedalus simulator with a C++17 SDK for testing auto-aim code; the current version is Linux only, and 1.1.1 also runs on Windows. -->

Prebuilt simulator that streams camera images to your own auto-aim program and accepts gimbal commands back through a C++17 SDK. It has three maps, including a shooting range and a power rune scene. The repository holds only documentation and checksums; the binaries are on its GitHub releases page.

[Repository](https://github.com/biqibao112212-bot/daedalus-simulator) · Rust · 3SE (Southeast University) · 2026 · license: AGPL-3.0 · last change 2026-12-22

## What you need

- x86_64 computer; hardware GPU advised for real-time image capture
- Linux: Ubuntu 22.04 or compatible recommended
- Linux: glibc, `libudev.so.1`, `libasound.so.2`, Vulkan loader, hardware GPU driver
- Windows (version 1.1.1 only): Windows 10/11 x64, current DX12/Vulkan GPU driver
- Windows: Microsoft Visual C++ v14 x64 Runtime
- To build SDK client programs: CMake 3.16+ and a C++17 compiler

## Build and run

1. Choose a release: `simulator-v1.4.0-learning-r3` (Linux only, advised for data collection, calibration and auto-aim prediction) or `simulator-v1.1.1` (Windows and Linux).
2. Download `linux-x86_64.tar.gz` or `windows-x86_64.zip` from that release. The Linux `.zip` is a fallback that needs execute permissions added after unpacking.
3. Check the download on Linux with `sha256sum -c SHA256SUMS.txt --ignore-missing`, or on Windows with `Get-FileHash .\windows-x86_64.zip -Algorithm SHA256`.
4. On Ubuntu/Debian, install dependencies: `sudo apt update`, then `sudo apt install libvulkan1 mesa-vulkan-drivers libudev1 libasound2`.
5. Linux: unpack and run `./install-linux.sh`. For 1.4.0-learning-r3 you can run `./start-simulator.sh` instead.
6. Windows: unpack the whole archive, then double-click `setup.cmd`.
7. Write your client against the packaged C++17 SDK, using its CMake package and interface examples. Images arrive on TCP 5602, gimbal control uses UDP 5601, and scene control uses UDP 5603.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/biqibao112212-bot/daedalus-simulator/blob/main/README.md) | Download links, dependencies, ports and checksum commands |
| `RELEASE_NOTES_1.4.0-learning-r3.md` | Release notes for the current Linux version |
| `RELEASE_NOTES_1.1.1.md` | Release notes for the older Windows and Linux version |
| `SHA256SUMS.txt` | SHA-256 checksums for the downloads |
| `docs/SDK_API_REFERENCE_ZH.md` | Inside the release package, not this repository: SDK functions, parameters, coordinate frames and examples |
| `docs/SIMULATOR_USER_GUIDE_ZH.md` | Inside the release package, not this repository: full simulator user guide |

## Good to know

- Simulator source, inference models and auto-aim code are not included, so you cannot change the simulator itself and must supply your own detection and aiming software.
- Images are 1440x1080 RGBA32 and latest-only: the interface serves the newest frame, so do not count on receiving every frame.
- The SDK also provides image timestamps, the gimbal pose for the same frame, command acknowledgement and runtime adapter information.
- The three built-in maps are Normal Map, Shooting Range and Energy Mechanism (power rune). The README does not describe a way to add maps or robots.
- Camera calibration is fixed and ships with the package. Expect to use those parameters in the simulator and your own calibration on a real robot.
- Linux high-performance mode runs without X11, Wayland or Xvfb; visual mode needs a desktop session. The llvmpipe software renderer is suitable only for startup diagnosis.
- SDK versions differ: simulator 1.4.0-learning-r3 has SDK 1.4.0-learning-r3, while simulator 1.1.1 has SDK 1.1.0. The README does not say whether client code works with both.
- CUDA, TensorRT and ONNX Runtime are not bundled. Install them separately if your auto-aim code uses them.
- No license is stated. The README gives no frame rate, latency or physics accuracy figures, and names the packaged manuals as Chinese documents.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
