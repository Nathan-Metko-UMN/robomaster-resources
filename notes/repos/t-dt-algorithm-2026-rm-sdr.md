# RM_sdr: radar station radio receiver and decoder, T-DT (Northeastern University, China), 2026

<!-- source: https://github.com/T-DT-Algorithm-2026/RM_sdr -->
<!-- section: vision/radar -->
<!-- about: T-DT 2026 radar station radio software: one SDR receives information and jamming waves in parallel, GNU Radio demodulates GFSK, and ROS 2 publishes robot position, HP, ammo, buffs and keys. -->

Software-defined radio receiver by team T-DT for RoboMaster. One SDR captures the information wave and the jamming waves at once, GNU Radio demodulates them, and a ROS 2 node checks and publishes the decoded match data. The README says it was used at matches with an ANTSDR.

[Repository](https://github.com/T-DT-Algorithm-2026/RM_sdr) · Python · TDT (Northeastern University, China) · 2026 · license: MIT · last change 2026-09-13 · **[Code tour](../code-tours/t-dt-algorithm-2026-rm-sdr.md)**

## What you need

- SDR with libiio / GNU Radio IIO support: ADALM-Pluto, FMComms2 or compatible; ANTSDR with a small rubber antenna was used at matches
- GNU Radio with development files, IIO, ZeroMQ and Qt GUI support
- ROS 2 (build commands use Jazzy), colcon, ament, rosidl
- CMake and a C++17 compiler
- Python 3, NumPy, pybind11
- libiio, ZeroMQ / cppzmq
- zsh for the start scripts
- Optional: Miniconda environment named `sdr`

## Build and run

1. Clone the repository and work from its root. The README's clone command points to `https://github.com/liuhansen1/RM_sdr.git`, not to this copy.
2. Build the GNU Radio module: `cmake -S gr-robomaster -B gr-robomaster/build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build gr-robomaster/build --parallel`
3. Install it: `sudo cmake --install gr-robomaster/build`, then `sudo ldconfig`. For a custom GNU Radio environment, set `CMAKE_PREFIX_PATH` and `CMAKE_INSTALL_PREFIX` when configuring.
4. Check that it loads: `python3 -c "from gnuradio import robomaster; print(robomaster.gfsk_receiver, robomaster.gfsk_receiver_noise)"`
5. Build the ROS 2 packages: `source /opt/ros/jazzy/setup.bash`, `colcon build --base-paths src --symlink-install`, `source install/setup.bash`
6. Open `GFSK_RX_RED.grc` or `GFSK2_RX_BLUE.grc` in GNU Radio Companion, set SDR address, receive frequency, gain and channel offsets, then regenerate the matching `.py`.
7. Start one side only: `zsh red.sh` or `zsh blue.sh`. The scripts activate the conda environment `sdr` if `~/miniconda3` exists; override with `CONDA_ROOT`, `CONDA_ENV_NAME`, `PYTHON_BIN`.
8. Or use two terminals: `python3 GFSK_RX_RED.py` (blue: `GFSK2_RX_BLUE.py`) in the GNU Radio environment, and `ros2 run radio_recive radio_recive_node` in the ROS 2 environment.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2026/RM_sdr/blob/main/README.md) | Design, algorithms, build steps, ports and topics (Chinese) |
| [`GFSK_RX_RED.grc`](https://github.com/T-DT-Algorithm-2026/RM_sdr/blob/main/GFSK_RX_RED.grc) | Red side flowgraph; generated program is `GFSK_RX_RED.py` |
| [`GFSK2_RX_BLUE.grc`](https://github.com/T-DT-Algorithm-2026/RM_sdr/blob/main/GFSK2_RX_BLUE.grc) | Blue side flowgraph; generated program is `GFSK2_RX_BLUE.py` |
| `gr-robomaster/lib/` | C++ demodulator core, shared by both sides |
| `gr-robomaster/grc/` | Block descriptions for GNU Radio Companion |
| `gr-robomaster/README.md` | Build, update and uninstall details for the GNU Radio module |
| `src/radio_recive/` | ROS 2 node: ZeroMQ input, CRC checks, protocol parsing, publishing |
| `src/interface/radio_interface/` | Custom ROS 2 message definitions |
| [`red.sh`](https://github.com/T-DT-Algorithm-2026/RM_sdr/blob/main/red.sh) | Starts GNU Radio and ROS 2 for the red side |
| [`blue.sh`](https://github.com/T-DT-Algorithm-2026/RM_sdr/blob/main/blue.sh) | Starts GNU Radio and ROS 2 for the blue side |

## Good to know

- Topics: `robot_position`, `radio_hp`, `radio_fire` (ammo), `radio_state`, `radio_buff`, `key_usart_sender` (jamming keys), and `/radio` (raw hex string for debugging).
- GNU Radio and ROS 2 are separate processes linked by local ZeroMQ PUB/SUB over TCP: port 5555 main data, 6666 and 6667 jamming channels 1 and 2, 6668 optional channel 3.
- Frame search correlates a 64-bit access code using prefix sums: about 64 interval sums per position instead of about 3008 samples at 47 samples per symbol. The 47x figure covers the correlation core only, not total run time.
- Access codes: information wave `0x2F6F4C74B914492E` (up to 3 bit errors accepted), jamming wave `0x16E8D377151C712D` (up to 2). Frames must then pass the `0xA5` header, CRC8, length and CRC16 checks.
- The main receiver searches about a quarter symbol either side for the best sampling phase and adapts its high/low threshold within a frame. The jamming receiver uses only the correlation peak for alignment.
- The README gives no reception range, packet loss, CPU load or match results. It also lists no center frequencies or gains; look for those in the flowgraphs.
- The README mentions `test.py`, `docs/` and a `GFSK2_RX_TEST` flowgraph, but none of them is in the top-level file list.
- Red and blue use the same ports and SDR, so only one can run at a time. Automatic side switching and a display of reception quality and data are still on the to-do list.
- MIT license. The repository was created and last changed on 2026-09-13, so the listing shows no later maintenance.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
