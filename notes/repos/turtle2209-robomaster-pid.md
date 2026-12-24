# RoboMaster-PID: a student's PID practice projects for DJI motors (team not known, 2026)

<!-- source: https://github.com/turtle2209/RoboMaster-PID -->
<!-- section: embedded/tutorials -->
<!-- about: A first-year student's four C practice projects for PID control of DJI motors, covering feedforward PID, fuzzy PID, FreeRTOS and a Simulink model. -->

Four small C projects by GitHub user turtle2209, a first-year student, for learning PID control of DJI motors. They go from a basic motor test to feedforward and fuzzy PID on FreeRTOS, plus a Simulink model. This is study code, not firmware for a complete robot.

[Repository](https://github.com/turtle2209/RoboMaster-PID) · C · 2026 · license: not stated · last change 2026-07-15

## What you need

- DJI motor (model not stated)
- VSCode, the development environment set up in `test`
- FreeRTOS, used in `test_freertos`
- VOFA, for debug output
- Simulink, to open `ff_pid.slx`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/turtle2209/RoboMaster-PID/blob/main/README.md) | Dated change log, the author's notes on feedforward and simulation, and three pictures: without feedforward, with feedforward, and the Simulink simulation |
| [`test/`](https://github.com/turtle2209/RoboMaster-PID/tree/main/test) | First project (2026-07-10): basic motor test code and VSCode setup |
| [`test_engine/`](https://github.com/turtle2209/RoboMaster-PID/tree/main/test_engine) | Second project (2026-07-11): restructured, with a separate PID module and VOFA debug output |
| [`test_freertos/`](https://github.com/turtle2209/RoboMaster-PID/tree/main/test_freertos) | Third project (2026-07-13): bare-metal code ported to FreeRTOS, with feedforward PID and a fuzzy PID controller added |
| [`test_ff/`](https://github.com/turtle2209/RoboMaster-PID/tree/main/test_ff) | Fourth project (2026-07-15): feedforward PID work tied to parameters found in Simulink |
| [`ff_pid.slx`](https://github.com/turtle2209/RoboMaster-PID/blob/main/ff_pid.slx) | Simulink model file, named for feedforward PID |
| [`picture`](https://github.com/turtle2209/RoboMaster-PID/blob/main/picture) | Top-level entry not described in the README; the name suggests images |

## Good to know

- The README does not name the main controller, motor model, ESC, wiring, toolchain version, or any build or flash steps. Check the project folders for these before planning to run the code.
- Feedforward here means basic PID output plus a coefficient times a feedforward value, usually the target angle. The output reacts as soon as the target changes, without waiting for error to build up.
- The author's reason for feedforward: a loaded gimbal raised to a target angle sags, then creeps back as the integral term builds up. That stored integral must unwind before the next target, which slows the response.
- The feedforward term is described as proportional to target angle. The README gives no gravity model or measured load, so the coefficient would need retuning for another gimbal.
- Pictures compare the response without and with feedforward. The author reports visible lag and overshoot without it, and faster response with much smaller tracking error with it. The README text gives no numbers.
- The author warns that gains tuned in simulation may not work directly on hardware, because simulation is usually continuous and the microcontroller runs on discrete samples. Simulation is used to find the tuning direction.
- The README lists fuzzy PID as added but does not explain its rules, inputs or tuning.
- No license is stated. The repository was created 2026-07-10 and last changed 2026-07-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
