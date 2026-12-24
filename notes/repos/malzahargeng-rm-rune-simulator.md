# RM Rune Simulator: two-machine auto-aim test simulator, Combat team (NJUST Jiangyin), 2026

<!-- source: https://github.com/MalzaharGeng/RM_rune_simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Windows simulator for testing auto-aim against a spinning infantry robot over ROS 2 Jazzy, with UDP ground truth and per-shot logs; aiming code not included. -->

Rust/Bevy simulator for testing auto-aim without a robot, adapted by team Combat from Daedalus. A Windows PC renders the scene and simulates gimbal and projectiles; a Linux PC runs your aiming code over ROS 2 Jazzy. The simulator is runnable; the aiming code is not included.

[Repository](https://github.com/MalzaharGeng/RM_rune_simulator) · Rust · Team Combat (Nanjing University of Science and Technology, Jiangyin Campus) · license: AGPL-3.0 · last change 2026-11-06

## What you need

- Windows x64 PC with a graphics driver that supports Bevy/wgpu; the team uses an RTX 5070 Ti, not required
- Linux PC for auto-aim; the team uses Ubuntu 24.04.3 x86_64, about 31 GiB RAM, no discrete GPU
- ROS 2 Jazzy with FastDDS (`rmw_fastrtps_cpp`) linking the two machines over a local network
- Your own auto-aim node that publishes `rm_interfaces/msg/GimbalCmd`
- Prebuilt package `windows-runtime-2026.10.23-x64.zip`: no Rust, ROS, Python or Visual Studio needed
- To build from source: Git, Rust/rustup, Pixi, LLVM/libclang
- To build from source: Visual Studio 2022 C++ Build Tools with Windows SDK
- Engine versions: Bevy 0.17.2, Avian3D 0.4
- Python for the ground truth tools in `tools/`

## Build and run

1. Clone the repository on Windows and open PowerShell in its root folder.
2. Fetch the prebuilt package: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/download-runtime.ps1`. It checks the SHA256 and unpacks to `.runtime/windows/`. If access is denied, run `gh auth login` first.
3. To change settings, copy `config/local.example.json` to `config/local.json` and edit it. It overrides environment variables and `defaults.json`.
4. For two machines, use the same `ROS_DOMAIN_ID` (default 25) on both, open the firewall for DDS/UDP, and set `GT_UDP_TARGET` to the ground truth receiver, for example `192.168.1.100:9870`.
5. To record ground truth, start the listener before the simulator: `python tools/udp_gt_capture.py 20 9870 logs/gt.jsonl`.
6. Start the simulator with `start_rune_simulator.bat`.
7. On Linux, start your aiming node: subscribe to `/image_compressed` and publish `GimbalCmd` on `/rune_solver/cmd_gimbal`.
8. To build from source, stay in the root folder and run, with the same PowerShell options: `scripts/bootstrap-windows.ps1`, `scripts/build.ps1`, `scripts/build.ps1 -Test`, then `scripts/run.ps1 -Source`.

## Where things are

| Path | What is there |
|---|---|
| `docs/DEPLOYMENT.md` | Two-machine setup and start steps |
| `docs/ENVIRONMENT.md` | Tool versions and install commands for building from source |
| `docs/TESTING.md` | Test manual with A/B template and completed checks |
| `docs/UPSTREAM_COMPARISON.md` | What differs from Daedalus, reverted attempts, open proposals |
| `docs/evidence/README.md` | Raw counts from past logs and verification output |
| [`config/`](https://github.com/MalzaharGeng/RM_rune_simulator/tree/master/config) | Team defaults and an example personal override |
| `src/ros2/plugin.rs` | Coordinate conversion and GimbalCmd degree-to-radian conversion |
| `src/spin.rs` | Five target spin modes, 1069 lines, 19 unit tests |
| `src/shotlog.rs` | Per-shot log of request, launch, hit and miss |
| [`rm_interfaces/`](https://github.com/MalzaharGeng/RM_rune_simulator/tree/master/rm_interfaces) | ROS message and service definitions; build the same version on both machines |
| [`tools/`](https://github.com/MalzaharGeng/RM_rune_simulator/tree/master/tools) | Ground truth capture and checks, model checks, image speed test |
| [`DEFAULT_FASTRTPS_PROFILES.xml`](https://github.com/MalzaharGeng/RM_rune_simulator/blob/master/DEFAULT_FASTRTPS_PROFILES.xml) | FastDDS network settings; keep the file name and location |

## Good to know

- Default scene: enemy infantry 4 m ahead spinning at a constant 7.5 rad/s, plates tilted 15 degrees. If you run the exe directly instead of using the scripts, the spin default is a triangle wave from -4 to 4 rad/s. The upstream power rune scene is kept.
- GimbalCmd angles are in degrees, but UDP ground truth angles are in radians. Ground truth (gimbal pose, enemy center, 4 plate centers, spin state) is JSON on UDP 9870, not a ROS topic.
- Vertical field of view is hard-coded to 45 degrees. At 960x720, fx = fy = 869.1169, cx = 480, cy = 360, no distortion. After a resolution change, update intrinsics and ROI if your code does not read `/camera_info`.
- Hit rates do not transfer to a real robot: the projectile is a 44.5 mm, 44.5 g ball at 25 m/s with a 2 s lifetime, not 17 mm. It can pass through the robot body and hit several plates.
- One past log shows 1729 shots, 1700 total hits (98.32%) and 1637 near-side hits (94.68%). It used the team's external Linux aiming code; the authors say not to reuse the figure for other setups.
- There is no complete model of exposure, distortion, noise, motor dynamics, real occlusion or air drag. Automatic training set export is unfinished, and `SHOT_LOG` output can contain NaN.
- FastDDS uses `maxMessageSize=1400` and 8 MB socket buffers. With the default 65500, JPEG quality 100 frames of about 196 KB dropped to roughly one frame every 3 s.
- It comes from an older single-crate branch of Daedalus and lacks upstream's multi-target and Talos features. Exact fork commit is unknown. Also compare upstream: `Blackjack200/bevy_robomaster_simulator`.
- License is AGPL-3.0; the custom message package keeps Apache-2.0. The team did not test a source setup on a fresh Windows PC, or cross-machine Linux aiming, in its latest local checks.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
