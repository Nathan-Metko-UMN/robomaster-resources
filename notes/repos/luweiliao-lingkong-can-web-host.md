# lingkong-can-web-host: browser tuning tool for LK (Lingkong) CAN joint motors

<!-- source: https://github.com/LuweiLiao/lingkong-can-web-host -->
<!-- section: tools/debugging -->
<!-- about: Browser page for controlling, zeroing, PID tuning and plotting LK (Lingkong) CAN joint motors through an SLCAN USB adapter, with no backend to install. -->

A static web page that controls and tunes an LK (Lingkong) CAN joint motor from Chrome or Edge through an SLCAN USB adapter, with no backend to install. It covers eight motion modes (A1 to A8), brake control, zeroing, PID tuning, parameter editing, plotting and raw CAN frames. No team is named.

[Repository](https://github.com/LuweiLiao/lingkong-can-web-host) · JavaScript · license: not stated · last change 2026-11-20

## What you need

- LK (Lingkong) CAN joint motor that follows the Shanghai Lingkong / Suzhou Kongyue CAN protocol V2.4
- USB-to-CAN adapter that speaks SLCAN
- Chrome, Edge or ego lite browser (the page uses Web Serial)
- Python, only if the browser blocks serial access from a local file
- Node.js, only for the command-line tests

## Build and run

1. Fix the motor in place with no load and prepare a separate way to cut its power.
2. Open `index.html` in Chrome or Edge. If serial access is blocked for local files, run `python -m http.server 8000` in the repository folder and open `http://localhost:8000`.
3. On first use, click the add serial port button and authorize the SLCAN adapter. After that, pick it from the port dropdown.
4. Select the CAN bitrate (default 1M) and node ID (default 1), then click the connect button.
5. Wait for the automatic read of reduction ratio, phase current scale, motor parameters and runtime PID. Plotting starts by itself if the motor is already enabled.
6. Optional checks without hardware: `node test/protocol-test.js`, `node test/slcan-test.js`, `node test/check-ids.js`.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/index.html) | The page itself; open this to start the tool |
| [`js/slcan.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/slcan.js) | SLCAN serial driver: request queue, reply matching, timeouts |
| [`js/protocol.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/protocol.js) | Encoding and decoding of the motor's CAN commands |
| [`js/params.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/params.js) | Motor parameter tables from protocol appendices A, B and C |
| [`js/app.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/app.js) | Connection, polling, motor control and zero point logic |
| [`js/panel-pid.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/panel-pid.js) | PID tuning panel |
| [`js/panel-settings.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/panel-settings.js) | Motor parameter panel |
| [`js/scope.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/scope.js) | Canvas plotting with zoom and pan |
| [`js/panel-tools.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/panel-tools.js) | Maintenance tools: encoder readings, calibration, restart, factory reset, broadcast control |
| [`js/panel-monitor.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/js/panel-monitor.js) | CAN frame log, decoding and manual raw frame sending |
| [`test/mock-serial.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/test/mock-serial.js) | Simulated serial device used for testing |
| [`test/protocol-test.js`](https://github.com/LuweiLiao/lingkong-can-web-host/blob/main/test/protocol-test.js) | Checks encoding and decoding against example frames from the protocol document |

## Good to know

- Angles in normal commands and readings are on the motor side. Output angle = motor angle / R, where R is the reduction ratio read from parameters 0x00BE/0x00BF. Single-turn range is 0 to 360 x R degrees.
- Zeroing has separate commands: 0x95 sets the zero point in RAM, 0x93 clears the multi-turn count, and 0x19 writes the zero offset to flash.
- In the parameter panel, Apply writes to RAM and Save writes to flash. Parameter sets can be imported and exported as JSON.
- PID step, square and sine tests are built in. The step test reports rise time, overshoot, settling time and steady-state error. Kp and Ki can be saved to the motor's parameter table.
- Six plots cover angle, speed, current, bus voltage, bus current and encoder position, with CSV and PNG export.
- Stop commands sent over CAN do not replace an emergency stop. Calibration, factory reset and flash writes require typing a confirmation word, and command 0x4A is locked by default.
- End-to-end tests are more manual: inject `test/mock-serial.js` and one `test/*-e2e.js` file into `index.html`, run headless Edge or Chrome with `--dump-dom`, and read the `#e2e` element.
- The README is in Chinese and quotes Chinese button names, so expect a Chinese interface. It does not list tested motor models, firmware versions or SLCAN adapters.
- No license is stated, so reuse terms are unknown. The repository was created and last changed on 2026-11-20 and has 0 stars, so there is little sign of outside use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
