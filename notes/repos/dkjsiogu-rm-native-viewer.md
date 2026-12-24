# rm-native-viewer: Rust viewer for the 0x0310 custom client video link, RoboMaster 2026

<!-- source: https://github.com/dkjsiogu/rm-native-viewer -->
<!-- section: embedded/referee-ui -->
<!-- about: Rust viewer for Ubuntu that rebuilds and displays H264 video from 300-byte 0x0310 packets received over MQTT, for the RoboMaster 2026 custom client. -->

Native Rust desktop viewer for the RoboMaster 2026 custom client. It takes 300-byte `0x0310` packets from MQTT, rebuilds the H264 stream, decodes it with ffmpeg and shows it in a window with a status overlay. The README covers the receiving side only, with autostart scripts; the team is not named.

[Repository](https://github.com/dkjsiogu/rm-native-viewer) · Rust · 2026 · license: not stated · last change 2026-05-08 · **[Code tour](../code-tours/dkjsiogu-rm-native-viewer.md)**

## What you need

- Ubuntu Linux with a Wayland or X11 desktop
- Rust stable, latest recommended
- System `ffmpeg`
- `pkg-config` and `libxkbcommon-dev`
- MQTT server carrying topic `CustomByteBlock`, default `192.168.12.1:3333`
- A sender that outputs H264 in this project's 3-byte-header packet format

## Build and run

1. Install packages: `sudo apt update`, then `sudo apt install -y ffmpeg pkg-config libxkbcommon-dev`. Install Rust stable with rustup.
2. Build with `cargo build --release`. The program is written to `target/release/rm-native-viewer`.
3. Start with `cargo run --release`. Defaults: MQTT at `192.168.12.1:3333`, topic `CustomByteBlock`, H264, client ID 101.
4. For client ID 1, use `cargo run --release -- 1` or `./scripts/run-viewer.sh 1`.
5. For another MQTT server, set `--mqtt-host`, `--mqtt-port` and `--mqtt-topic`, or the matching `RM_VIEWER_MQTT_*` environment variables.
6. Test without a window: `cargo run --release -- --headless-seconds 8`. It returns success if at least one frame is decoded within 8 seconds.
7. To start at login, copy the whole folder to the target computer and run `./scripts/install-autostart.sh --default-client 101` (or `1`). Add `--skip-build` if it is already built.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dkjsiogu/rm-native-viewer/blob/main/README.md) | Setup, all command-line options, packet layout, deployment and troubleshooting (Chinese) |
| [`src/`](https://github.com/dkjsiogu/rm-native-viewer/tree/main/src) | Rust main program, compact 0x0310 video header parser and telemetry parser |
| [`scripts/`](https://github.com/dkjsiogu/rm-native-viewer/tree/main/scripts) | Launch and deployment scripts, including run-viewer.sh, run-profile.sh and install-autostart.sh |
| [`deploy/`](https://github.com/dkjsiogu/rm-native-viewer/tree/main/deploy) | Templates for desktop autostart and systemd |
| [`Cargo.toml`](https://github.com/dkjsiogu/rm-native-viewer/blob/main/Cargo.toml) | Rust package definition and dependencies |

## Good to know

- Each 300-byte packet holds a 3-byte header (flags and high payload bits, sequence number, low payload length byte) and 297 bytes of video. A sender must match this layout.
- The design rate is 50 packets per second: about 15 KB/s in total and 14.85 KB/s of video. These are design figures; the README gives no measured latency, frame rate or packet loss.
- The index entry mentions a C++ Hikrobot camera sender, but the README does not describe one and the top-level file list shows no separate sender folder. Check `src/` and `scripts/` before relying on it.
- Packets that do not fit the video header are parsed as telemetry v1 and overlaid on the picture: camera and gimbal status, yaw and pitch, exposure, gain, muzzle speed, projectile count and status text.
- An older HEVC link over UDP port 3334 is off by default. Enable it with `--raw-udp --input-format hevc`. Local UDP input of 0x0310 video is also off; enable it with `--0310-udp`.
- `Invalid data found when processing input` at startup is normal when joining mid-stream. The picture recovers once SPS, PPS and an IDR key frame arrive.
- If MQTT connects but there is no picture, check that the sender uses H264, `--input-format` matches, the topic is right, and the sender uses the current packet format.
- Display size follows the monitor up to 2560x1600, or falls back to 800x800 with no desktop. Override it with `--width` and `--height`.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The last listed change was 2026-05-08, six days after the repository was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
