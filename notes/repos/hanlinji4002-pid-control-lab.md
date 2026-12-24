# PID Control Lab: browser PID simulator with log replay and auto-tuning

<!-- source: https://github.com/hanlinji4002/pid-control-lab -->
<!-- section: tools/calculators -->
<!-- about: Browser-based PID simulator with step response, line-following car, log replay and auto-tuning pages, including a RoboMaster EP camera model. -->

Static web page for tuning PID on step responses and simulated line-following cars, with log import, plant identification and auto-tuning. Presets model an Arduino two-wheel car and a RoboMaster EP with a camera. By GitHub user hanlinji4002; working app with 26 numerical self-checks.

[Repository](https://github.com/hanlinji4002/pid-control-lab) · JavaScript · license: MIT · last change 2026-08-28

## What you need

- Web browser plus any static file server (Python 3 `http.server` is the README example)
- Node 18+ only for the self-checks and sample log generation
- Python 3 for the log capture scripts
- Optional robot 1: Arduino UNO, L298N driver, 3x TCRT5000 sensors (ADS1115 16-bit ADC also modeled). Source project: hanlinji4002/2WD-Arduino-project-for-B37VR
- Optional robot 2: RoboMaster EP with camera. Source project: hanlinji4002/Summer-Semester-Project-for-Robomaster-S1

## Build and run

1. Try it online without installing: https://hanlinji4002.github.io/pid-control-lab/
2. Local copy: `git clone https://github.com/hanlinji4002/pid-control-lab.git`, then `cd pid-control-lab`
3. Start a server with `python3 -m http.server 8000` and open http://localhost:8000. There is no build step. Opening `index.html` through `file://` does not work because it uses ES modules.
4. Run the self-checks: `node tests/run.mjs`
5. Regenerate the example logs: `node tools/make_sample_logs.mjs`
6. Arduino logs: change `printDebug()` as described in `tools/arduino_csv_logging.md`, then run `python3 tools/capture_serial.py -b 115200 -t 40 -o data/my_run`
7. RoboMaster EP logs: import `LineLogger` from `tools/robomaster_logger.py` into your control script and call `log()` once per control cycle
8. Drag the log file into the log replay page to fit a model, test other gains or auto-tune

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/hanlinji4002/pid-control-lab/blob/main/index.html) | Single-page app entry point |
| `js/core/pid.js` | PID with two discretizations, four anti-windup methods and gain conversion |
| `js/core/plant.js` | First-order, lag plus integrator and second-order plants with dead zone, saturation, delay and noise |
| `js/core/ident.js` | ARX least-squares plant fit and re-simulation |
| `js/core/autotune.js` | Relay feedback, reaction curve, Ziegler-Nichols, Cohen-Coon, SIMC, Nelder-Mead and stability margins |
| `js/core/logparse.js` | Automatic detection of four log formats |
| `js/sim/car.js` | Differential-drive motion, sensor models and both robots' control logic |
| `js/sim/track.js` | Five tracks and lap timing |
| `js/i18n.js` | Chinese and English interface text |
| `tests/run.mjs` | 26 numerical self-checks |
| [`tools/`](https://github.com/hanlinji4002/pid-control-lab/tree/main/tools) | Serial capture, RoboMaster logger, Arduino logging guide and sample log generator |
| [`data/`](https://github.com/hanlinji4002/pid-control-lab/tree/main/data) | Example logs, all simulated |

## Good to know

- The example logs come from the project's own simulator, not a real robot. The README says their format matches real logs.
- The two robot presets use different PID forms. The Arduino one omits dt (Kp 0.6, Kd 6, error range +/-100); the EP one uses dt (Kp 280, Kd 30, error range +/-0.5). A side panel converts gains between them. Auto-tuning outputs code snippets in either form.
- The EP model runs at 30 Hz with 2 frames of camera delay, a rotation command limit of 250 and jitter in the color mask.
- Simulated Arduino result: step-tuned gains settled in 220 ms against 370 ms for the original gains, but mean S-curve error rose from 6.6 mm to 19.9 mm. Gains tuned on full laps gave 1.7 mm.
- Logs recorded in closed loop can bias the fit toward a falsely stable plant. The option that forces an integrator into the model is on by default to prevent this.
- Not modeled: wheel slip, uneven floor, battery voltage drop, TCRT5000 nonlinearity and ambient light. The README warns that real overshoot is usually larger than simulated.
- The model fitted from logs is single-input, single-output heading only. It misses forward speed loss when the actuators saturate, so check tuned gains on the line-following page.
- The README lists no presets for gimbal control, friction wheels or competition robots. For those, use the generic first- or second-order plants or write new code.
- MIT license. Interface is in Chinese and English; the README is in Chinese. Created and last changed on 2026-08-28, with 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
