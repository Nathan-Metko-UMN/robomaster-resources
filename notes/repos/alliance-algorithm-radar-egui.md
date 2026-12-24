# radar-egui: radar station HUD and process launcher in Rust, Alliance (NJUST), 2026

<!-- source: https://github.com/Alliance-Algorithm/radar-egui -->
<!-- section: vision/radar -->
<!-- about: Rust operator panel for a RoboMaster radar station that starts and monitors lidar, SDR and laser programs and shows minimap, point cloud status and video; needs sibling repos. -->

Linux operator panel for the RoboMaster radar station by the Alliance team, Nanjing University of Science and Technology. It starts and monitors a ROS2 lidar locator, an SDR receiver and a laser guidance program, and shows minimap, point cloud status and laser video. Useful alone mainly as reference code.

[Repository](https://github.com/Alliance-Algorithm/radar-egui) · Rust · Alliance (Nanjing University of Science and Technology) · 2026 · license: MIT · last change 2026-08-06

## What you need

- Linux with X11 or Wayland
- Rust toolchain 1.75 or newer
- ROS2 Jazzy, for the lidar locator
- Sibling repo `alliance_radar_location_lidar`, built
- Sibling repo `laser_guidance`, built; it owns the HikCamera
- SDR source `alliance_radar_sdr` on `tcp://127.0.0.1:5555`
- Fonts: LXGW WenKai Mono GB Screen, JetBrainsMono Nerd Font, Maple Mono
- Main crates: eframe/egui, tokio, zmq2, serial2, deku, serde
- Optional: Rerun viewer (3D view), gstreamer (`video` feature)

## Build and run

1. Build the lidar and laser repos first. Default locations, relative to this repo's manifest, are `../../alliance_radar_location_lidar` and `../../laser_guidance`.
2. If they are elsewhere, set `ALLIANCE_RADAR_LOCATION_LIDAR_ROOT` and `LASER_GUIDANCE_ROOT`.
3. Check that the lidar repo contains `ros_ws/install/setup.bash` and `ros_ws/src/radar_bringup/launch/competition.launch.py`.
4. With the team's full radar workspace, run `cd ~/radar`, then `./deploy.sh` to pull and build everything, or `./deploy.sh egui` for this program only.
5. The one direct launch command given is `cargo run --release --features rerun`, which enables optional Rerun logging.
6. For the 3D view, install the viewer with `cargo install rerun-cli --locked` or `pip install rerun-sdk`. Open the supplied field point cloud with `rerun assets/map.rrd`.
7. In the UI, choose your own side, red or blue. The radar side, SDR enemy side and laser enemy command are derived from it.
8. Press Start All. It starts Radar, SDR and Laser, then sends the laser FIFO configuration, with a 1 s wait after Radar and after SDR. Stop All cancels remaining steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/radar-egui/blob/main/README.md) | Architecture, setup, port list and packet tables (Chinese) |
| `docs/lidar-location-protocol.md` | Message format for lidar robot positions over ZMQ |
| `docs/pointcloud-producer-spec.md` | What a program must write to shared memory `/pointcloud_frame` |
| `src/services/` | Process control: command actor, script runner, FIFO |
| `src/serial/` | Referee serial protocol: parser, frame packing, CRC8/CRC16, RX/TX threads |
| `src/zmq/zmq.rs` | ZMQ publish and subscribe threads, JSON messages |
| `src/laser/` | Laser message types and `/laser_frame` video reader |
| `src/pointcloud/` | Point cloud frame format, shared memory reader, Rerun logging |
| `src/widgets/` | Minimap, panels and laser view |
| `src/state.rs` | Shared state read by the UI |
| [`assets/`](https://github.com/Alliance-Algorithm/radar-egui/tree/main/assets) | Includes `map.rrd`, the field point cloud |
| [`tests/`](https://github.com/Alliance-Algorithm/radar-egui/tree/main/tests) | Tests; contents not described in the README |

## Good to know

- Localization, SDR decoding and laser guidance are in separate repos. This one displays their data and controls their processes. The README gives no links to those repos.
- `deploy.sh` belongs to the parent radar workspace and is not in this repo's top-level file list. The README gives no plain build command without the Rerun feature.
- Known limit: data received over ZMQ does not trigger serial transmission. Only frames parsed from the serial port notify the serial sender, so there is no working ZMQ to UART relay.
- The README lists `tcp://127.0.0.1:5556` for both laser and lidar location data. It does not explain how the two sources share the port, so check this before running both.
- The README tabulates referee packets 0x0001, 0x0002, 0x0101, 0x0105, 0x020C, 0x020E, 0x0301 and 0x0305 with fields and byte counts. Check them against the current DJI protocol.
- JSON message IDs from other programs: 0x2001 lidar location, 0x2002 SDR, 0x2003 laser. SDR data covers enemy position, health, ammo, state, buffs and jamming key.
- Process control runs outside the UI thread, so delays and FIFO retries do not freeze the screen. Video and point cloud readers start only when their tab is first opened.
- Older paths are obsolete: TCP port 2000 and the `sdr` module were replaced by ZMQ, and `src/laser/observer.rs` is a legacy UDP reader.
- The README says MIT, but GitHub reports no license and no LICENSE file appears at the top level. No performance figures or match results are given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
