# robomaster-stage-one: C board starter firmware with IMU, DT7 remote and two GM6020 motors

<!-- source: https://github.com/mightymouse0329/robomaster-stage-one -->
<!-- section: embedded/tutorials -->
<!-- about: Starter firmware for the RoboMaster C board that reads the BMI088 IMU and DT7 remote and makes two GM6020 motors follow the board's yaw. -->

STM32F407 firmware for a bench setup, not a full robot: a RoboMaster C board reads its BMI088 IMU and a DT7 remote, and two GM6020 motors follow the board's yaw at set ratios. It also drives the buzzer and RGB LED. Published by GitHub user mightymouse0329, team not stated. The README says all listed features were verified on hardware.

[Repository](https://github.com/mightymouse0329/robomaster-stage-one) · C · license: not stated · last change 2026-10-10

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6, 168 MHz)
- 2x GM6020 motors on CAN1 at 1 Mbit/s, IDs 1 and 2
- DT7 remote with DR16 receiver (DBUS on PC11, USART3)
- CMSIS-DAP debug probe and OpenOCD
- 120 ohm termination at both ends of the CAN bus, common ground between motors and board
- Serial adapter for telemetry: 115200 baud, 8N1, case port labeled UART2 (USART1 on the chip)
- CMake; STM32CubeMX to change the pin setup
- STM32 HAL and FreeRTOS (folders included in the repository)

## Build and run

1. Set the DIP switches: motor A has switch 1 ON, 2 and 3 OFF; motor B has switch 2 ON, 1 and 3 OFF. Switch 4 is the CAN terminator, not an ID bit; do not turn it on at both motors.
2. Build with `cmake --preset Debug`, then `cmake --build --preset Debug`.
3. Flash with `openocd -f openocd.cfg -c "program build/Debug/robomaster-stage-one.elf verify reset exit"`. VS Code tasks `CMake: build` and `OpenOCD: flash` do the same jobs.
4. With power off, fix the motors in place, clear the area around them, set the right remote switch to down, align the arrows on both motors with the board arrow, and keep the board level.
5. Power on and keep the board still for about 5 s, until column 10 of the serial output reads `30` (IMU ready).
6. Hold the right switch down for about 1 s, then move it to middle (follow board yaw) or up (return arrows to the board direction). This arms the motors and stores the alignment reference.
7. In follow mode, turn the board slowly. Motor A follows 1:1; the left switch sets motor B's ratio: down 0.5, middle -1, up 3.
8. After a fault the output locks at zero. Move the right switch back to down, then arm again.

## Where things are

| Path | What is there |
|---|---|
| `applications/control_constants.hpp` | All main tuning values: gains, current and speed limits, fault thresholds, bench test switch |
| `applications/motor_control.cpp` | CAN send and receive, motor feedback parsing, protection |
| `applications/motor_position.cpp` | Cascaded position and speed control with PID |
| `applications/motor_link.cpp` | Switches between yaw following, arrow reset and manual input |
| `applications/motor_manual.cpp` | Detects when a person turns one motor by hand |
| `applications/bmi088_simple.c` | BMI088 IMU driver; sampling and yaw integration are in imu_task.cpp and imu_yaw.cpp |
| `applications/remote_control.cpp` | DT7 reception and switch decoding |
| `applications/serialport_task.cpp` | Serial telemetry; pre-fault snapshots are in motor_report.cpp |
| [`sp_middleware/`](https://github.com/mightymouse0329/robomaster-stage-one/tree/main/sp_middleware) | Middleware: RM_Motor, PID and math tools |
| [`docs/`](https://github.com/mightymouse0329/robomaster-stage-one/tree/main/docs) | Stage-by-stage operating and debugging records |
| [`robomaster-stage-one.ioc`](https://github.com/mightymouse0329/robomaster-stage-one/blob/main/robomaster-stage-one.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`openocd.cfg`](https://github.com/mightymouse0329/robomaster-stage-one/blob/main/openocd.cfg) | Debug probe and chip configuration for flashing |

## Good to know

- Yaw comes only from integrating the gyro, with no magnetometer. It drifts slowly at rest and is valid only when the board is near level and turns about a vertical axis.
- There is no travel limit protection. You must leave enough mechanical clearance and cable slack in follow and reset modes.
- Gains: position loop Kp 9.0, Ki 10, Kd 0.1; speed loop Kp 0.02, Ki 0.6; speed feedforward 1.0. Rebuild and flash again after changing them.
- Limits: current 0.45 A (about 0.33 N·m), target speed 90 rpm, slope 300 rpm/s. The current limit was set above GM6020 static friction to avoid stick-slip at low speed.
- Protection: stops above 200 rpm for 10 control cycles (about 20 ms) or above 60 °C on either motor. Losing the remote for about 100 ms disables output. A reset not finished in 30 s is a fault.
- If you turn one motor by hand, its output goes to zero and the other follows at the set ratio. Both keep the new position after you let go. Detection needs 1.2 degrees of deviation for 60 ms.
- Telemetry is 16 comma-separated columns about every 50 ms with no header: remote state, IMU status, acceleration in m/s² and angular rate in °/s. Faults also print a snapshot between `FAULT_HISTORY_BEGIN` and `FAULT_HISTORY_END`.
- The README describes no chassis, shooter, referee system or auto-aim code. The Debug build uses 66780 B of flash and 27912 B of RAM.
- No license is stated. The README does not give compiler or tool versions.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
