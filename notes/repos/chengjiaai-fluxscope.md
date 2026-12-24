# FluxScope: desktop oscilloscope and analysis tool for motor control telemetry

<!-- source: https://github.com/ChengJiaAI/FluxScope -->
<!-- section: tools/debugging -->
<!-- about: Desktop oscilloscope for Windows, macOS and Linux that plots motor control telemetry in VOFA+ formats and analyzes step response, FFT and filters. -->

Desktop program by ChengJia, a motor control software engineer, that plots live data from motor control firmware over serial, UDP or TCP and analyzes recordings offline. It is a general tool, not tied to RoboMaster or any robot. Version 2.0.0 installers are listed for Windows, macOS and Linux.

[Repository](https://github.com/ChengJiaAI/FluxScope) · Rust · license: MIT · last change 2026-12-18

## What you need

- Windows 10/11 with the WebView2 runtime (included in Windows), macOS (Apple Silicon or Intel), or x64 Linux with WebKitGTK 4.1 (Ubuntu 22.04+, Debian 12+)
- For live plots: firmware that sends JustFloat, FireWater or RawData over serial, UDP or TCP
- For offline analysis only: a CSV recording
- Linux: `zenity` for file dialogs and membership of the `dialout` group for serial ports
- Source build: Rust 1.78+ and Node.js 18+
- Source build on Windows: MSVC Build Tools
- Source build on macOS: Xcode Command Line Tools
- Source build on Linux: Tauri packages such as `libwebkit2gtk-4.1-dev`, `libgtk-3-dev`, `libsoup-3.0-dev`; full list in the README

## Build and run

1. Windows: from the GitHub Releases page, run `FluxScope_2.0.0_x64-setup.exe`, or unzip `FluxScope_2.0.0_x64_Portable.zip` and start `FluxScope.exe`.
2. macOS: install `FluxScope_2.0.0_macOS_universal.dmg`. If the first launch is blocked, the README says to run `sudo xattr -rd com.apple.quarantine /Applications/FluxScope.app`.
3. Linux: `sudo apt install ./FluxScope_2.0.0_amd64.deb`, then `sudo usermod -aG dialout $USER` and log in again.
4. Firmware, fast option (JustFloat): send N little-endian 32-bit floats followed by the bytes `0x00 0x00 0x80 0x7F` in each frame, for example by UART DMA.
5. Firmware, simple option (FireWater): print comma-separated values ending in a newline, for example `printf("%.2f,%.2f\n", speed_ref, speed_est);`.
6. From source: `git clone https://github.com/ChengJiaAI/FluxScope.git`, `cd FluxScope`, `npm install`, `npx tauri build`. On Linux, add `--bundles deb` to build only the DEB.
7. Windows single file from source: in `src-tauri`, run `cargo build --release --bin FluxScope`; the output is `target/release/FluxScope.exe`.
8. Optional AI assistant access: start `FluxScope.exe --mcp` for stdio, or use `http://127.0.0.1:18580/mcp` while the window is open.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ChengJiaAI/FluxScope/blob/main/README.md) | Feature list, install steps, build requirements and C examples for sending data; mostly Chinese |
| [`src-tauri/src/engine.rs`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/src/engine.rs) | Rust source, by its name the core data engine |
| [`src-tauri/src/post_analysis.rs`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/src/post_analysis.rs) | Rust source, by its name the offline analysis |
| [`src-tauri/src/math_eval.rs`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/src/math_eval.rs) | Rust source, by its name the evaluator for derived-channel formulas |
| [`src-tauri/src/mcp_tools.rs`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/src/mcp_tools.rs) | Rust source, by its name the MCP tools for AI assistants |
| [`src-tauri/src/models.rs`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/src/models.rs) | Rust source, by its name the shared data types |
| [`src-tauri/tauri.conf.json`](https://github.com/ChengJiaAI/FluxScope/blob/main/src-tauri/tauri.conf.json) | Tauri application configuration |
| [`ui/oscilloscope.js`](https://github.com/ChengJiaAI/FluxScope/blob/main/ui/oscilloscope.js) | Frontend script, by its name the live plot |
| [`ui/analysis.js`](https://github.com/ChengJiaAI/FluxScope/blob/main/ui/analysis.js) | Frontend script, by its name the analysis page |
| [`ui/widgets.js`](https://github.com/ChengJiaAI/FluxScope/blob/main/ui/widgets.js) | Frontend script, by its name the sidebar gauges and indicators |
| [`.github/workflows/release.yml`](https://github.com/ChengJiaAI/FluxScope/blob/main/.github/workflows/release.yml) | GitHub Actions release workflow |

## Good to know

- It accepts the three VOFA+ protocols, so firmware that already sends VOFA+ data should work without changes. Nonstandard baud rates such as 468750 and 2000000 are supported.
- JustFloat frames and `printf` text can share one serial port; the program separates them and shows the text on a terminal page.
- Derived channels are computed on the PC without reflashing, with functions such as `sqrt`, `atan2`, `clip`, `lpf`, `movavg`, `rms_win` and `diff`. The sidebar has 14 widget types, with color alarms on limits or custom expressions.
- Recordings can be overlaid and aligned, with a residual curve. The step response table compares runs by rise time, peak time, overshoot, settling time (2% and 5%), ripple and RMSE, which suits PID tuning. Runs come from the live buffer or an imported CSV.
- FFT offers Hann, flat-top and rectangular windows, reports THD, and labels electrical harmonics 1, 2, 5, 6 and 7 with likely causes.
- The filter page previews first-order low-pass, Butterworth, moving average, notch and zero-phase filters on recorded data and generates C code for the firmware.
- The MCP interface has 16 tools that let an AI assistant read waveforms, change channel settings and run analyses.
- The README claims smooth zooming with millions of samples but gives no benchmarks. It lists no known problems, and the file list shows no test folder or separate manual.
- MIT license. The repository was created on 2026-11-16 and last changed on 2026-12-18, so it is new. The README does not say whether the interface has an English option.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
