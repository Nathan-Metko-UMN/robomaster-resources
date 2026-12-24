# MotorPIDSimulation: browser-based GM6020 motor PID tuning simulator

<!-- source: https://github.com/mc3545dada/MotorPIDSimulation -->
<!-- section: embedded/tutorials -->
<!-- about: Browser page for learning GM6020 PID tuning with a speed loop or cascaded angle and speed loops, using a simplified first-order motor model. -->

A static web page that simulates PID control of a DJI GM6020 motor, for beginners learning STM32 motor control. It covers a speed loop alone or a cascaded angle and speed loop. It is a teaching tool, not robot firmware. Published by GitHub user mc3545dada; no team is named.

[Repository](https://github.com/mc3545dada/MotorPIDSimulation) · JavaScript · license: not stated · last change 2026-04-22

## What you need

- A web browser with JavaScript
- No build tools, motor or control board

## Build and run

1. To use it without installing, open https://mc3545dada.github.io/MotorPIDSimulation/
2. To run it locally, clone or download the repository and open `index.html` in a browser.
3. Choose the control structure: speed loop only, or cascaded angle and speed loops.
4. Choose static mode to compute and plot a full response at once, or live mode for a scrolling plot whose target can be changed while it runs.
5. Adjust PID gains, output limit, integral limit, sampling period, mechanical time constant, load disturbance and measurement noise, then compare the curves. Hover over a plot to read time and value.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/mc3545dada/MotorPIDSimulation/blob/main/index.html) | Page structure and controls; open this to run the simulator |
| [`app.js`](https://github.com/mc3545dada/MotorPIDSimulation/blob/main/app.js) | Motor model, PID calculation, plotting and live-mode logic |
| [`styles.css`](https://github.com/mc3545dada/MotorPIDSimulation/blob/main/styles.css) | Page styling |
| [`README.md`](https://github.com/mc3545dada/MotorPIDSimulation/blob/main/README.md) | Features, default model parameters and known limits, in Chinese |
| [`.github/workflows/pages.yml`](https://github.com/mc3545dada/MotorPIDSimulation/blob/main/.github/workflows/pages.yml) | GitHub workflow; the name suggests it publishes the hosted page |

## Good to know

- Default model values, based on the GM6020 manual: 24 V rated voltage, 0.741 N·m/A torque constant, 320 rpm no-load speed, 3 ms mechanical time constant, 156 rpm/(N·m) speed-torque gradient.
- Current commands of ±16384 map to ±3 A.
- Motor and load are modeled as a first-order inertial response. Limited output current is converted to torque, and angle is the integral of speed. Load can be constant or a step disturbance.
- The model does not explicitly include armature inductance, resistance or the full back-EMF voltage equation.
- The author says defaults are teaching starting points and results show tuning trends only. Gains still need closed-loop testing on the real motor.
- The README gives no comparison between simulated and measured motor responses.
- The README describes only the GM6020 and lists no presets for other motors.
- The License heading in the README is empty and no license file is listed, so reuse terms are not stated.
- The README's example path to `index.html` points to the author's own PC and a `simulator` folder that is not in the repository. Use the `index.html` at the top level.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
