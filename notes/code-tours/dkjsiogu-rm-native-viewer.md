# Code tour: rm-native-viewer: Rust viewer for the 0x0310 custom client video link (2026 season)

<!-- source: https://github.com/dkjsiogu/rm-native-viewer -->
<!-- section: embedded/referee-ui -->
<!-- about: Rust viewer for Ubuntu that receives 300-byte 0x0310 H264 packets over MQTT, decodes them with ffmpeg and shows video with telemetry; the sender is not included. -->

A Rust desktop program for Ubuntu that receives H264 video in 300-byte `0x0310` packets over MQTT, decodes it with the system `ffmpeg` and shows it in a native window with status text. The receive side looks complete. The robot-side sender is not in this repository.

[Repository](https://github.com/dkjsiogu/rm-native-viewer) · 2026 · license: not stated · commit `540bec8` of 2026-05-08 · [README notes](../repos/dkjsiogu-rm-native-viewer.md)

## How it runs

1. Start-up: `main()` in `src/main.rs` calls `AppConfig::from_args()`. Defaults come from constants and `RM_VIEWER_*` environment variables, then command-line options override them. A bare argument such as `1` sets the MQTT client ID.
2. Setup: `main()` in `src/main.rs` creates a shared `StatusSnapshot`, a 2048-entry channel of encoded byte blocks (`hevc_tx`, also used for H264) and a 2-entry channel of `DecodedFrame`.
3. Input: `main()` in `src/main.rs` calls `spawn_metadata_receiver` for MQTT (`192.168.12.1:3333`, topic `CustomByteBlock`), plus `spawn_udp_receiver` (port 3334) and `spawn_udp_0310_receiver` (port 3335). Both UDP inputs are off by default.
4. Unwrap: `decode_custom_byte_block` in `src/custom_client.rs` walks the protobuf bytes by hand and returns field 1, the raw `0x0310` data. No `.proto` file or protobuf crate is used.
5. Video packet: `parse_video_0310_chunk` in `src/custom_client.rs` accepts only 300-byte blocks: a 3-byte header (reset flag, payload length bit 8, 8-bit sequence, low length byte) and up to 297 bytes of H264.
6. Telemetry: per the README, data that does not fit the video header is tried as telemetry. `parse_vehicle_telemetry` in `src/custom_client.rs` checks the magic `PDL1` and version 1, then reads camera, gimbal and projectile fields.
7. Decode: per the README, packets are rejoined into an H264 stream and decoded by the system `ffmpeg`. `spawn_decoder` in `src/main.rs` reads the channel and outputs RGBA `DecodedFrame`s. Both code parts are in the section not shown here.
8. Display: `main()` in `src/main.rs` opens a maximized, always-on-top eframe/egui window. `ViewerApp` in the same file shows the video, link status, telemetry and errors, and requests a repaint every 16 ms.
9. Test mode: with `--headless-seconds <n>`, `run_headless` in `src/main.rs` prints counters every 500 ms with no window, then returns an error if no frame was decoded.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/README.md) | Chinese guide: link description, build steps, options, environment variables, autostart and common faults |
| [`src/custom_client.rs`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/src/custom_client.rs) | Packet formats: `decode_custom_byte_block`, `parse_video_0310_chunk`, `parse_vehicle_telemetry`, and 4 unit tests with example bytes |
| [`src/main.rs`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/src/main.rs) | All the rest: `AppConfig`, options, MQTT and UDP receivers, `ffmpeg` decoder, `ViewerApp` window, headless test. The middle of this file was not visible for this tour |
| [`Cargo.toml`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/Cargo.toml) | Rust edition 2024 and 4 dependencies: `anyhow`, `crossbeam-channel`, `eframe` 0.31, `rumqttc` 0.24 |
| [`scripts/run-viewer.sh`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/scripts/run-viewer.sh) | Launcher that takes the client ID, for example `1` or `101` (from the README, script not shown) |
| [`scripts/run-profile.sh`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/scripts/run-profile.sh) | Launcher kept for compatibility with older scripts (from the README, script not shown) |
| [`scripts/install-autostart.sh`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/scripts/install-autostart.sh) | Builds the release, copies it to `bin/` and installs desktop autostart entries `Client 1` and `Client 101` (from the README, script not shown) |
| [`deploy/autostart/rm-native-viewer.desktop.in`](https://github.com/dkjsiogu/rm-native-viewer/blob/540bec8d6f67702816dff3d1f8122d884863ac04/deploy/autostart/rm-native-viewer.desktop.in) | Template for the desktop autostart entry (not shown) |

## To run it on your robot

- Sender: write or find a robot-side program that emits the same format: 300-byte `0x0310` blocks, 3-byte header, up to 297 bytes of H264, 50 Hz per the README. The layout is in `parse_video_0310_chunk` in `src/custom_client.rs`.
- Client ID: the default is `101`. Pass `1` or another ID as the first argument, use `--client-id`, or set `RM_VIEWER_CLIENT_ID`. The default constant is `DEFAULT_MQTT_CLIENT_ID` in `src/main.rs`.
- MQTT server: the defaults are `192.168.12.1`, port 3333, topic `CustomByteBlock`. For a bench setup use `--mqtt-host`, `--mqtt-port` and `--mqtt-topic`, or the matching `RM_VIEWER_MQTT_*` variables read in `src/main.rs`.
- Packet header: if your sender uses another header or size, change the `VIDEO_0310_*` constants and `parse_video_0310_chunk` in `src/custom_client.rs`, then update the unit tests there.
- Telemetry: to show your own robot data, send the `PDL1` version 1 layout or edit `VehicleTelemetry` and `parse_vehicle_telemetry` in `src/custom_client.rs`. Gimbal mode names are in `gimbal_mode_str`.
- Codec: the default input format is `h264`. For the older HEVC sender on UDP port 3334, run with `--raw-udp --input-format hevc`.
- Display and decoder: set `--width` and `--height` if automatic sizing is wrong (it is capped at 2560x1600). Set `--ffmpeg` or `RM_VIEWER_FFMPEG` if `ffmpeg` is not at `/usr/bin/ffmpeg` or on the path.

## Worth reusing

- `decode_custom_byte_block` in `src/custom_client.rs`: gets the data bytes out of a `CustomByteBlock` message with no protobuf library. Standard Rust only.
- `parse_video_0310_chunk` and the `VIDEO_0310_*` constants in `src/custom_client.rs`: a 3-byte video header for 300-byte packets. Standard Rust only.
- `parse_vehicle_telemetry` and `VehicleTelemetry` in `src/custom_client.rs`: a little-endian telemetry layout with camera, gimbal and projectile fields. Standard Rust only.
- Unit tests in `src/custom_client.rs`: sample byte layouts for checking a sender written in another language.
- `run_headless` in `src/main.rs`: a pass or fail link check without a display. Depends on the receiver and decoder threads and `StatusSnapshot`.

## Watch out

- The sender is missing. The library index mentions a C++ Hikrobot camera sender, but the file tree has only the viewer. The README also names a replay tool, `replay-official-link`, that is not in the tree.
- No license file is in the tree and `Cargo.toml` has no license field. Ask the author before reusing code.
- The 3-byte video header has no magic number or checksum. Any 300-byte block whose first byte is 0 to 3 and whose length is 297 or less is accepted as H264.
- The sequence number is 8 bits, so it wraps every 256 packets, about 5.1 s at 50 Hz. How lost packets are handled is in the part of `src/main.rs` not shown.
- The README lists `RM_VIEWER_BIND` and `RM_VIEWER_ALLOW_SOURCE`, but the `AppConfig` defaults in `src/main.rs` do not read them. The launch scripts may convert them to options; those were not shown.
- Automatic window size runs `xrandr`, which is not in the README install list. If it fails, the output size falls back to 800x800.
- `parse_vehicle_telemetry` checks for at least 74 bytes, but its fixed fields take 76. The unit test declares 138 bytes for a 140-byte message. Count the bytes yourself when writing a sender.
- An `Invalid data found when processing input` error at start is normal per the README. The viewer may join mid-stream and recovers at the next SPS/PPS/IDR (H264 key frame data).

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
