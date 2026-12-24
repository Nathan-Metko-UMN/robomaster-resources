# WTR Embedded Control Experience Handbook, HIT Shenzhen Robocon team (2025)

<!-- source: https://github.com/thrzer/WTR-EC-DOC -->
<!-- section: embedded/tutorials -->
<!-- about: Robocon team handbook for new embedded members: motor and ESC choice, sensors, pneumatics, feedforward, PID, LQR, filters and ROS 2 LiDAR setup. -->

A 44-page starter handbook by members of WTR, the Robocon team of Harbin Institute of Technology, Shenzhen, written in August 2025 for new embedded control members. It is about Robocon, not RoboMaster, but uses many of the same motors, ESCs and sensors. It gives directions, not full tutorials.

[Chinese PDF](https://raw.githubusercontent.com/thrzer/WTR-EC-DOC/main/%E7%94%B5%E6%8E%A7%E7%BB%8F%E9%AA%8C%E6%89%8B%E5%86%8C/%E7%94%B5%E6%8E%A7%E7%BB%8F%E9%AA%8C%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/thrzer/WTR-EC-DOC) · 44 pages · WTR, Harbin Institute of Technology, Shenzhen (Robocon team)

## Key points

- Main advice on motors: if one cannot meet the need during tuning, have the mechanical group redesign around a better one. The authors say hardware choice beats endless parameter tuning.
- DJI 2006 (36:1, C610 ESC) and 3508 (about 19:1, C620 ESC) are the default motors. Both ESCs run on 24 V and take commands over 2-pin CAN.
- The Unitree GO-8010-6 has high torque and was used for arm joints, but the 2025 members disliked it: fragile signal wires, overheating, a hard-to-read library, and different results from identical parameters.
- The 5010 KV280 drone motor is very fast with medium torque. It has no encoder or gearbox, so choose both before committing. The team drives it with VESC-type ESCs, set up over USB in VESC Tool and commanded over 4-pin CAN.
- The team's self-made remote, using AS69 radio modules and MAVLink, failed repeatedly on the field in 2025 and is blamed for losing matches. They suspect send rate and power, and suggest a commercial remote or another control method if it cannot be fixed.
- Pneumatics: the authors charge to 0.3-0.6 MPa and treat 0.6 MPa as their safe upper limit. Their air bottle is a large soda bottle wrapped in electrical tape. Use 24 V DC solenoid valves (example 4V110-06), seal every thread, and avoid sharp bends in the tubing.
- Control rule of thumb: feedforward plus PID solves about 95% of problems. Constant current can cancel friction; an arm joint needs current that varies with the sine of its angle from vertical to cancel gravity.
- Limit how much the joystick command can change per cycle. A sudden full-stick input makes the chassis drift because the wheel motors respond at different speeds; a ramp lets them stay matched.
- Filter trade-offs: a moving average is simple but adds delay; a Kalman filter avoids most delay but is harder to tune, so tune it in simulation first; band filters need the noise frequency measured beforehand.
- For debugging they prefer J-Link with Ozone over ST-Link, because it shows and plots variables live without halting the program.
- Localization follows the approach of the Polar Bear team at Shenzhen MSU-BIT University. The 2025 robots used Mid-360 and Unitree L2 LiDARs, and the authors clearly prefer the Mid-360 despite its higher price. Setup notes cover Ubuntu 22.04, ROS 2 Humble, Cartographer and FAST-LIO.
- Gaps: the vision chapter is only a heading, and the code examples are mostly names of linked files, so look for the code in the source repository.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Wires, connectors and slip rings |
| 10-14 | Batteries, distribution boards, step-down converters, relays |
| 15-20 | Servos, DJI, Unitree and drone motors, VESC-type ESCs |
| 20-24 | Encoders, photogates, gyroscope, laser distance sensor |
| 24-25 | Onboard computer, LiDAR choice, remote control failures |
| 25-29 | Air cylinders, valves and fittings |
| 30-31 | Electromagnetic lock used in the 2025 launcher |
| 32-33 | Code layers and state machine |
| 33-34 | J-Link and Ozone, MATLAB and Gazebo simulation |
| 34-35 | Feedforward and input ramping |
| 36-37 | PID, LQR with sample code, MPC, sliding mode control |
| 37-39 | Moving average, Kalman and band filters, sixth-order filter code |
| 39-43 | Ubuntu, ROS 2 and LiDAR localization setup |
| 44 | List of 2025 code projects |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
