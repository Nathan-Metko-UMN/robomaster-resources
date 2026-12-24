# PowerControl: Python GUI simulator for buck-boost and supercapacitor power control

<!-- source: https://github.com/1772631792/PowerControl -->
<!-- section: electrical/supercapacitors -->
<!-- about: Python GUI simulator of a four-switch buck-boost converter that compares PID with cascaded PI control and models supercapacitor peak shaving for RoboMaster vehicle loads. -->

A desktop simulator of a four-switch non-inverting buck-boost converter. It compares voltage control schemes and models supercapacitor peak shaving under RoboMaster vehicle power loads. It is simulation only: no firmware or board files are listed. The team is not stated.

[Repository](https://github.com/1772631792/PowerControl) · Python · license: not stated · last change 2026-10-09

## What you need

- Python with pip (version not stated)
- Python packages listed in `requirements.txt` (names not given in the README)
- A desktop PC; the README commands are for PowerShell and a Windows batch launcher is included

## Build and run

1. Install the packages: `python -m pip install -r requirements.txt`
2. Start the GUI: `python main.py`. It opens in the RoboMaster vehicle power control mode by default; the other mode is ordinary voltage regulation.
3. Set the power stage, controller, and load or input step values in the left tabs, or double-click values in the circuit diagram on the right. The two stay in sync.
4. Run each control strategy separately and compare output voltage, inductor current and the duty cycles of both bridge legs. Export results to CSV if needed.
5. Open the steady-state tab on the right to see the ideal buck and boost voltage curves, the transition zone and both duty cycles for a chosen voltage.
6. Open the formula tab on the left for the averaged model, conversion ratio and cascaded loop equations. A red marker follows the current operating point.
7. Run the tests: `python -m unittest discover -s tests -v`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/1772631792/PowerControl/blob/main/README.md) | Overview, run commands, control rationale and model limits (Chinese) |
| `docs/README.md` | Index of the numbered documentation |
| [`main.py`](https://github.com/1772631792/PowerControl/blob/main/main.py) | Program entry point that starts the GUI |
| [`power_control/`](https://github.com/1772631792/PowerControl/tree/main/power_control) | Python package, by its name the main simulator code; contents not described |
| [`tests/`](https://github.com/1772631792/PowerControl/tree/main/tests) | Tests run with Python unittest |
| [`tools/`](https://github.com/1772631792/PowerControl/tree/main/tools) | Helper tools; contents not described |
| [`requirements.txt`](https://github.com/1772631792/PowerControl/blob/main/requirements.txt) | Python package list for pip |

## Good to know

- Two controllers can be compared on the same power stage and disturbances: a single voltage PID, and an outer voltage PI loop that sets the target for a faster inner current PI loop.
- The README explains why one voltage PID often falls short: duty cycle gain differs between buck and boost, and boost has a right-half-plane zero, so one set of gains rarely gives speed, stability and current limiting together.
- The control features include input and target voltage feedforward, soft start, current and duty cycle limits, integral anti-windup, and smooth modulation across the buck/boost transition.
- In vehicle mode the chassis motors and supply sit on the bus side and the supercapacitor bank on the other side. The main loop controls inductor current or power in both directions instead of regulating an output voltage.
- The model averages over each switching cycle and assumes continuous conduction. It does not cover switching ripple, device losses, MOSFET dead time or core saturation, and is not meant for final loop certification.
- Do not copy gains straight to hardware. The README says to retune using the real sampling rate, delays, sensor scaling and a small-signal model, and to add independent overcurrent and overvoltage protection.
- In pure boost operation the buck leg shows 100% duty because it stays on. The maximum PWM duty setting limits only the leg that is switching.
- The README gives no comparison against measured hardware data and no default component values or power figures.
- No license is stated, so ask the author before reusing the code. The repository was created 2026-10-08 and last changed 2026-10-09, with 0 stars. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
