# DrEmpower smart joint C library manual (Dr Robot, revised September 2023)

<!-- source: https://github.com/Smoaflie/2024_Alliance_Engineer -->
<!-- section: embedded/drivers -->
<!-- about: Vendor manual for the C functions that control DrEmpower integrated joint actuators over CAN, with a full parameter table. -->

Vendor manual by Dr Robot for the C library that drives its DrEmpower integrated joint actuators over CAN. Cover date is 30 September 2023. It was found in the code repository of a 2024 University League engineer robot; it is not a team report and has no RoboMaster-specific content.

[Chinese PDF](https://raw.githubusercontent.com/Smoaflie/2024_Alliance_Engineer/master/modules/motor/DRmotor/%E5%A4%A7%E7%84%B6%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%99%BA%E8%83%BD%E4%B8%80%E4%BD%93%E5%8C%96%E5%85%B3%E8%8A%82%E5%BA%93%E5%87%BD%E6%95%B0%EF%BC%88C%E8%AF%AD%E8%A8%80%E7%89%88%EF%BC%89%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/Smoaflie/2024_Alliance_Engineer) · 35 pages · 2024

## Key points

- Covers three joint families: HSA (harmonic reducer), PDA (planetary reducer) and HCA (hollow shaft). Units throughout are degrees, r/min and Nm.
- Give every joint a unique ID from 1 to 63 with set_id() before use. ID 0 is broadcast: motion commands then move every joint on the bus, and most readback calls only work with 0 if a single joint is connected.
- set_angle() has three modes. 0 tracks a stream of points, with filter bandwidth set to half the command rate and below 300; 1 is a trapezoidal profile with target speed and acceleration; 2 adds speed and torque feedforward to the PID.
- impedance_control() outputs torque = kp*(angle error) + tff + kd*(speed error), so the joint holds a target with some give. kp is in Nm/degree and kd in Nm/(r/min); both must be above 0.
- The adaptive angle calls cap speed and torque during a move. If the speed cap is too high for the torque cap, the joint cannot brake in time and overshoots; the vendor says it has no good fix.
- motion_aid() adds assist torque once it senses a set angle and speed change. The manual urges keeping the torque low enough for a person to stop the joint, or else fitting solid mechanical hard stops.
- Live angle, speed and torque feedback defaults to every 2 ms; with n joints on the bus, set it to 2n ms. The first reading may be wrong, and feedback should be turned off before calling other read functions.
- Most settings are lost at power-off unless save_config() is called, and it saves all parameters at once. Do not call it after set_zero_position_temp(), or the original zero point changes. set_zero_position() already saves everything.
- The joint has a built-in angle limit of -180.5 to 180.5 degrees that returns at every boot. Change it with set_angle_range_config() and then save; set_angle_range() only lasts until restart.
- CAN baud rate can be 125k, 250k, 500k or 1M, and takes effect only after saving and restarting. Changing the ID, zero, baud rate or saved settings can briefly release the joint, so do it with no load.
- The appendix lists 57 parameters with addresses, data types and write access. Speed and torque limits there apply to the motor, not the output: divide speed by the reduction ratio and multiply torque by it.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Setting joint IDs |
| 6-9 | Absolute and relative angle control, three modes |
| 9-10 | Adaptive angle control with speed and torque caps |
| 10-11 | Impedance control and torque formula |
| 11-13 | Motion assist and its safety notes |
| 13-16 | Wait for position, speed control, torque control, emergency stop |
| 17-19 | Reading ID, angle, speed, torque, voltage and current |
| 19-22 | Real-time CAN feedback |
| 22-23 | Reading PID gains and other parameters |
| 24-26 | Zero point and angle limits |
| 27-29 | Speed and torque limits, PID gains |
| 29-31 | Control mode, CAN baud rate, writing and saving parameters |
| 32 | Reboot and factory reset |
| 33-35 | Parameter table with addresses and data types |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
