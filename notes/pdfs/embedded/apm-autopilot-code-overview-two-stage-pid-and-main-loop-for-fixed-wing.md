# APM autopilot code overview: two-stage PID and main loop for fixed-wing aircraft (2016 post)

<!-- source: https://bbs.robomaster.com/article/1989 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Short walkthrough of early APM fixed-wing autopilot code: two-stage PID, waypoint tracking, loop timing and X-Plane testing. -->

A 9-page code walkthrough of the early APM (ArduPilot Mega) fixed-wing autopilot, shared in a drone post dated January 2016. The author and team are not stated. It covers airplanes, not multirotors, and the code is very old, so use it for concepts only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/12/151658izrnyfmsr5fjmmur.attach/APM%E9%A3%9E%E6%8E%A7%E7%B3%BB%E7%BB%9F%E7%A8%8B%E5%BA%8F%E6%A6%82%E8%BF%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1989) · 9 pages

## Key points

- Control is split into two PID stages. The navigation stage turns airspeed, altitude and heading goals into desired pitch, roll and throttle; the control stage turns those angles into servo commands, which set_servos_4() outputs as PWM.
- Throttle skips the control stage: navigation computes it and it goes straight to servo output. Rudder is the reverse, with no navigation target and all of its math in the control stage.
- Two classic schemes are compared. Elevator holding airspeed stays safe if the engine quits but holds altitude loosely; elevator holding altitude reacts fast but can stall the plane after power loss.
- With an airspeed sensor, airspeed error drives desired pitch, and throttle is cruise throttle plus a PID on total energy error (airspeed energy error + altitude error x 0.098).
- Without an airspeed sensor, altitude error drives desired pitch, and throttle is scaled in proportion to that pitch between its minimum and maximum limits.
- Heading to the waypoint alone does not keep the plane on the route line. The code adds cross-track error times a gain, clamped to a maximum entry angle, to the target bearing.
- The pitch loop adds feedforward from roll angle (default gain 0.3) because a banked plane loses height. The throttle-to-pitch feedforward defaults to 0. Rudder mixes the aileron command with a PID on sideways acceleration.
- Loop rates: fast loop 50 Hz (radio, attitude, both PID stages, servos), medium loop 10 Hz (GPS, compass, navigation, altitude), slow loop every 1/3 s (failsafe, switches), and a 1 s loop for battery and CPU load.
- The author calls it a major flaw that the DCM attitude algorithm assumes zero forward acceleration during correction. The DCM math itself is not explained.
- X-Plane is recommended for testing: it sends position, attitude and airspeed over its network port, and the autopilot sends control commands back, so tuning can be done without flying.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Two-stage PID idea and the two altitude/airspeed schemes |
| 2 | Elevator and throttle code with and without an airspeed sensor |
| 2-3 | Waypoint bearing and cross-track correction |
| 3-5 | Control stage: throttle, elevator, aileron, rudder |
| 5-6 | Main loop code and 50 Hz timing |
| 6-9 | Annotated fast loop code |
| 9 | Medium, slow and one-second loops; X-Plane simulation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
