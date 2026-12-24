# HighTorque Robotics motor SDK: Python API and config file guide (HighTorque-MiniDog repo)

<!-- source: https://github.com/Lain-Ego0/HighTorque-MiniDog -->
<!-- section: embedded/drivers -->
<!-- about: Guide to HighTorque Robotics' Python motor SDK: control modes, command buffering, stop and reset behavior, and YAML motor configuration. -->

A 17-page manual for the Python bindings of HighTorque Robotics' C++ motor SDK, which drives the company's motors through a serial-to-CAN communication board. It is shared in the HighTorque-MiniDog repository, dated July 2026, and is not tied to a RoboMaster robot or season.

[Chinese PDF](https://raw.githubusercontent.com/Lain-Ego0/HighTorque-MiniDog/main/3.Document/7%E8%B7%AFCAN%E4%B8%BB%E6%8E%A7%E7%9B%92%E5%AD%90%E8%B5%84%E6%96%99/%E6%96%87%E6%A1%A3%E8%B5%84%E6%96%99/02%E3%80%81python-SDK%20%E4%BB%8B%E7%BB%8D.pdf) · [Repo](https://github.com/Lain-Ego0/HighTorque-MiniDog) · 17 pages

## Key points

- Motor calls such as position() or velocity() only fill a buffer. Nothing moves until robot.motor_send_2() sends the whole batch.
- All motors on one CAN channel must use the same control mode. Calling a different mode clears the buffer, so commands queued earlier in the old mode are lost without being sent.
- Modes offered: position, velocity, torque, Q-axis voltage, Q-axis current, position+velocity with a torque cap, position+velocity PD, PD with feedforward torque, and a trapezoidal profile with set acceleration.
- Units are mixed: position is in rad, but velocity is in revolutions per second and acceleration in rps squared. Torque is in N·m.
- Plain position mode runs at full speed and acceleration. Current can spike to 5-10 A, and a slow or current-limited supply can make the motor report an error.
- For PD plus feedforward torque, use pos_vel_tqe_kp_kd2. The similar pos_vel_tqe_kp_kd is not recommended: it integrates position over time and can misbehave at low command rates.
- set_stop() floats all three phases so motors turn freely. brake() shorts them to ground for damping that grows with speed, but an outside force can still turn the motor slowly. Both send at once and return no motor state.
- After reset(), a motor needs about 50 ms before it can be controlled; the function waits 100 ms. The encoder is single-turn absolute, so multi-turn position is lost and readings restart within about ±1.717 rad (figure as printed).
- Motor mode and fault code always read 0 unless the SDK, communication board and motor firmware are all v4 or later. The CAN reset at startup needs SDK v4.1.0 or later and board firmware v4.1 or later.
- motor_timeout_ms (0-32760) puts a motor into damping mode if no new command arrives in time. It defaults to 0, which is off, so set it if you want protection against a lost CAN link.
- The YAML motor type, such as 4438_30, scales torque: a wrong type still spins but gives inaccurate torque. Use 5047_36_2 for the current 5047_36, since the plain name means the discontinued version.
- Motor IDs start at 1 on each CAN channel. The robot.Motors list follows the config file order, by channel and then by motor, so with 6 motors per channel the second motor on channel 2 is index 7.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Repository layout and which files users edit |
| 2-4 | Startup sequence and version requirements |
| 4-5 | Minimal example and bundled test modes |
| 5-6 | Buffering and one-mode-per-channel rule |
| 7-8 | Position, velocity, torque, voltage and current modes |
| 8-11 | Combined, PD, feedforward and trapezoidal modes |
| 11-13 | Stop, brake, reset, state request and send functions |
| 13 | Reading motor state |
| 13-16 | YAML config fields, motor types and limits |
| 16-17 | Motor ordering and indexing across CAN channels |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
