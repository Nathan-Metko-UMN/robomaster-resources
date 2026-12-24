# PNX Studio: desktop debugger and live plotter for Cortex-M boards (PnX, HKUST Guangzhou)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio -->
<!-- section: embedded/tools -->
<!-- about: Desktop and browser tool from PnX to build, flash, debug and plot variables on Cortex-M boards, with IMU view, CSV recording and gimbal system ID; flashing and stepping are untested on hardware. -->

Desktop and browser workbench to build, flash, debug and plot variables on Cortex-M boards, by team PnX. It is not tied to one robot type. Read-only sampling was checked on real boards on Windows; flashing, stepping and real probes on macOS, Linux or WSL are not yet hardware-tested.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio) · JavaScript · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: not stated · last change 2026-12-19

## What you need

- Cortex-M target board; the high-speed acquisition template is for STM32H723
- Debug probe: CMSIS-DAP, DAPLink, ST-Link or J-Link
- Windows x64, macOS (Intel or Apple Silicon), Linux x64 or WSL 2
- To build from source: Node.js 20+ and stable Rust 1.85 or newer
- Windows with ST-Link: ST USB driver STSW-LINK009
- Linux and WSL: udev rules from `assets/70-embedded-studio-probes.rules`
- WSL 2: `usbipd` on Windows for probe access; `libnss3 libasound2t64 libgtk-3-0 libgbm1` for the desktop window
- Matching ELF file with DWARF debug data for call stacks, local variables and source stepping
- Your own firmware toolchain; CMake Presets, Make, Ninja and some VS Code tasks are supported

## Build and run

1. Use an installer from the GitHub releases page if one is published. To build from source, run `npm ci`, then `npm run build:native`, which puts the Rust core in `bin/<platform>-<arch>/`.
2. Try it without hardware: `npm run start:mock` connects to a simulated target. The welcome page also offers a simulated target with 37 Hz and 11 Hz waveforms.
3. Start normally with `npm start`, or run `./studio-web` for browser mode (options `--port 7420`, `--no-open`, `--mock`).
4. On Linux or WSL, install the udev rules file into `/etc/udev/rules.d/`, reload udev and replug the probe. On WSL, first attach the probe with `usbipd bind` and `usbipd attach --wsl`.
5. Open your firmware project folder. The app uses the saved firmware path, or else the newest ELF, AXF or OUT file. It saves settings in `.embedded-studio.json` in the project root.
6. Build with `F7`, build and review the flash target and image with `Shift+F7`, then connect with `F5`. Monitor mode is read-only.
7. Add signals from the plot, then set the requested rate (50 Hz to 50 kHz) and time window (1 ms to 120 s). Export as CSV or PNG.
8. Package installers with `npm run dist`. From WSL, `npm run install:windows` builds and installs the Windows version; it needs the Rust Windows target, mingw-w64 and `rcedit-x64.exe` in `~/.cache/embedded-studio/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/README.md) | Features, shortcuts, platform setup, build steps and known limits (Chinese) |
| [`docs/WORKFLOWS.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/docs/WORKFLOWS.md) | Guide to connecting a real board, reusing VS Code settings, importing variables and fixing sampling problems |
| [`docs/HIGH_SPEED_ACQUISITION.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/docs/HIGH_SPEED_ACQUISITION.md) | STM32H723 firmware template and procedure for ring-buffer capture |
| [`docs/PLUGINS.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/docs/PLUGINS.md) | Plugin API and examples |
| [`docs/releases/v3.0.0.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/docs/releases/v3.0.0.md) | Release notes for v3.0.0 |
| [`electron/main.cjs`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/blob/main/electron/main.cjs) | Desktop main process: IPC and plugin host |
| [`electron/core/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/electron/core) | Adapter link, build, CSV export, plugin, update and workspace modules |
| [`renderer/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/renderer) | User interface as ES modules with no build step |
| [`native/crates/studio-core/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/native/crates/studio-core) | Rust ELF/DWARF symbols, line tables, SVD and expressions |
| [`native/crates/studio-probe/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/native/crates/studio-probe) | Rust probe backends (probe-rs and mock) and the sampling worker |
| [`native/crates/studio-adapter/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/native/crates/studio-adapter) | Rust Debug Adapter Protocol executable, including Auto-ID code |
| [`plugins/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_studio/tree/main/plugins) | Bundled plugins, including CSV recorder, IMU attitude and embedded toolchain setup |

## Good to know

- Only read-only sampling with ST-Link and CMSIS-DAP was checked on real boards, on Windows. The README does not list J-Link among the hardware-checked probes. Automated tests use a simulated backend.
- Online gimbal system ID drives the gimbal for about 40 s on the yaw axis and is not yet verified on hardware. The abort button only asks the firmware to stop and does not replace an emergency stop.
- Online system ID needs firmware that implements `AUTO_ID_START` and `AUTO_ID_ABORT` over serial (default 921600 baud). The PnX STM32 template does not include this by default. Offline analysis of an Auto-ID V1 `raw.csv` also works.
- System ID fits a first-order model and delay from current command and angular velocity. It reports J and B only if you supply signed calibration factors.
- The PnX template configuration tool edits `configs/user_config.json`, a file from the team's own firmware template. It checks board resources and module conflicts, and the config header is regenerated at build time.
- The real sampling rate and history length depend on the device and channel count; 50 kHz is a requested maximum. High-speed capture on a real board needs matching firmware that fills an SRAM ring buffer.
- The Rust adapter speaks the Debug Adapter Protocol with `studio/*` extensions, so VS Code and other DAP clients can use it. Samples travel on a separate local TCP channel. There is no ETM instruction trace.
- No license is stated for the repository as a whole. There is a `native/LICENSE` file, and bundled probe-rs, Capstone and fonts have their own licenses. Check before reuse.
- Plugins run with the same permissions as the app, and project builds can run local commands, so use only trusted projects and plugins. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
