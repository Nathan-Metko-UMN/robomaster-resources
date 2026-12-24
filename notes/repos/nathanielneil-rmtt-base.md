# rmtt_base: Python flight control and data logging for the RoboMaster TT drone

<!-- source: https://github.com/Nathanielneil/rmtt_base -->
<!-- section: s1-ep/projects -->
<!-- about: Python command-line control of the RoboMaster TT (Tello) drone over Wi-Fi, with video and photo capture, 50 Hz sensor logging to CSV, and a height control experiment. -->

A Python command-line program that flies the small RoboMaster TT (Tello) education drone over Wi-Fi, handles video and photos, and logs sensor data at 50 Hz to CSV. It includes a scripted height control experiment. The author's team is not stated, and it is not code for a competition drone.

[Repository](https://github.com/Nathanielneil/rmtt_base) · Python · license: not stated · last change 2025-08-27

## What you need

- RoboMaster TT drone with its ESP32-D2WD controller
- Computer with 2.4 GHz Wi-Fi, joined to the drone's hotspot
- Windows 10/11, Linux or macOS
- Python 3.11+
- Conda (`environment.yml`) or pip (`requirements.txt`)
- Optional for data analysis: pandas, matplotlib

## Build and run

1. Install: `conda env create -f environment.yml`, then `conda activate rmtt`. With pip: `pip install -r requirements.txt`.
2. In `config/settings.py`, set `WIFI_SSID` to your drone's hotspot name (the default is `RMTT-A93874`) and check `TELLO_IP` (`192.168.10.1`).
3. Power on the drone and join its Wi-Fi hotspot from the computer.
4. Start with `python main.py`, or `python main.py --auto-connect`.
5. Type commands at the prompt: `takeoff`, `up 100`, `cw 90`, `stream start`, `photo`, `record start`, `land`. `emergency` stops the drone; `help` lists commands.
6. Logging starts at `takeoff` and stops at `land`. Manual control: `record_data start [session_name]`, `record_data status`, `record_data stop`. CSV files go to `data/flight_records/`.
7. Analyze a log: `python data/sensor_analysis.py your_data.csv --plot --output ./analysis/`.
8. Height experiment: set values in `experiments/experiment_config.py`, then run `cd experiments` and `python altitude_experiment.py`.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/Nathanielneil/rmtt_base/blob/main/main.py) | Program entry point and command prompt |
| `config/settings.py` | Drone IP, hotspot name, battery thresholds, flight limits, logging interval |
| `core/tello_controller.py` | Flight commands |
| `core/connection.py` | Connection management |
| `data/flight_data_recorder.py` | 50 Hz CSV recorder |
| `data/sensor_analysis.py` | Sensor comparison, reports and plots from a CSV log |
| `media/video_stream.py` | Video stream handling |
| `utils/safety.py` | Safety checks |
| [`examples/`](https://github.com/Nathanielneil/rmtt_base/tree/main/examples) | Demos for basic flight, video recording and data recording |
| [`experiments/`](https://github.com/Nathanielneil/rmtt_base/tree/main/experiments) | Height control experiment, its settings and a separate README |
| `docs/ROBOMASTER_TT_SPECS.md` | Drone technical specifications |
| [`hx_exp_1_landing/`](https://github.com/Nathanielneil/rmtt_base/tree/main/hx_exp_1_landing) | Not described in the README; the name suggests a landing experiment |

## Good to know

- Scope is the TT education drone only. The README describes no auto-aim, shooter or referee system functions, so little carries over directly to a competition drone.
- Default limits in `config/settings.py`: 500 cm flight height and 100 cm per move. The program warns below 20% battery and lands automatically below 10%.
- The README says a lost Wi-Fi connection triggers an emergency landing. It does not explain how this works once the link is down, so test it carefully before relying on it.
- Each log has 18 columns: two time fields, height, time-of-flight distance, barometer height, their difference, three attitude angles, three velocities, three accelerations, battery, temperature and Wi-Fi signal.
- The default experiment climbs to 1.5 m, hovers 3 s, then descends at 0.1 m/s to 0.1 m, and can repeat for several cycles. Target height, descent speed and cycle count are adjustable.
- The README claims speed control within 0.01 m/s and centimeter-level time-of-flight accuracy at close range, but shows no test data to support either.
- The README names the MIT License, but no license file appears in the top-level listing and GitHub shows no license. Ask the author before reusing the code.
- The repository was created and last changed on the same day, 2025-08-27, and has 0 stars. There is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
