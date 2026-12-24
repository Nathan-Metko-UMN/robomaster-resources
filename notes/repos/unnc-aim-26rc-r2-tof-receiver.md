# tof_receiver: ESP32 four-channel VL53L0X distance reader for ROS 2, AIM Robotics, 2026

<!-- source: https://github.com/unnc-aim/26RC_R2_tof_receiver -->
<!-- section: electrical/sensors -->
<!-- about: ESP32 firmware and a ROS 2 node that read four VL53L0X distance sensors through a TCA9548A multiplexer and publish distance and health on one topic. -->

ESP32 firmware reads four VL53L0X time-of-flight distance sensors and a ROS 2 node publishes the distances and health flags on `/tof`. The README names foot height estimation as a use. By AIM Robotics (University of Nottingham Ningbo China) for a non-RoboMaster robot; two TODOs remain.

[Repository](https://github.com/unnc-aim/26RC_R2_tof_receiver) · Python · AIM (University of Nottingham Ningbo China) · 2026 · license: not stated · last change 2026-07-08

## What you need

- ESP32, any model with USB-UART
- 4 x VL53L0X distance sensors (I2C, fixed address 0x29)
- TCA9548A I2C multiplexer (address 0x70)
- Computer with ROS 2 and colcon (distribution not stated)
- Arduino IDE
- Arduino libraries: Wire and Pololu VL53L0X

## Build and run

1. Wire ESP32 GPIO21 to TCA9548A SDA and GPIO22 to SCL. Connect 3V3 and GND to the multiplexer and the sensors.
2. Connect one VL53L0X to each multiplexer channel, CH0 to CH3. The ESP32 connects only to the multiplexer's main bus.
3. Install the Pololu `VL53L0X` library in Arduino IDE, then flash `firmware/tof_firmware/arduino.ino` to the ESP32.
4. From the ROS 2 workspace root, run `colcon build --packages-select tof_receiver`, then `source install/setup.bash`.
5. Start with defaults (`/dev/ttyUSB0`, 115200 baud): `ros2 launch tof_receiver tof_receiver.launch.py`
6. For another port: `ros2 launch tof_receiver tof_receiver.launch.py port:=/dev/ttyACM0 baud:=115200`
7. Check values with `ros2 topic echo /tof` and the publish rate with `ros2 topic hz /tof`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/unnc-aim/26RC_R2_tof_receiver/blob/main/README.md) | Wiring, serial protocol, message definition, parameters and commands (in Chinese) |
| `firmware/tof_firmware/arduino.ino` | ESP32 firmware that reads the sensors and prints serial lines |
| [`tof_receiver_node.py`](https://github.com/unnc-aim/26RC_R2_tof_receiver/blob/main/tof_receiver_node.py) | ROS 2 Python node that parses the serial data and publishes `/tof` |
| `msg/TOF.msg` | Message with a bool health flag and an int32 height for each of the four sensors |
| [`launch/`](https://github.com/unnc-aim/26RC_R2_tof_receiver/tree/main/launch) | Launch file `tof_receiver.launch.py` with port and baud arguments |
| [`CMakeLists.txt`](https://github.com/unnc-aim/26RC_R2_tof_receiver/blob/main/CMakeLists.txt) | Package build file |
| [`package.xml`](https://github.com/unnc-aim/26RC_R2_tof_receiver/blob/main/package.xml) | ROS 2 package manifest |

## Good to know

- Serial format is one text line per sample at 115200 baud: `d0,d1,d2,d3,h0,h1,h2,h3`. Distances are int16 in mm; health flags are 0 or 1. This is simple to parse without ROS 2.
- The firmware marks a sensor healthy only if it initialized, did not time out, and reads between 0 and 8000 mm.
- The ROS 2 node applies a tighter 0 to 2000 mm check, sets health to false outside it and logs a warning. Change this limit if you need longer range.
- The multiplexer is needed because all four VL53L0X sensors share address 0x29.
- The node reads serial without blocking and splits the buffer on newlines, so split USB packets do not stall the timer callback for 1 s.
- The port is opened in exclusive mode, so `screen` or `minicom` cannot use it at the same time. The node closes it on shutdown to avoid busy-port errors on restart.
- Known issue: the 500 ms sensor timeout in the firmware can delay output in some conditions. The authors are considering about 100 ms.
- Known issue: there is no hardware alert when a sensor fails to initialize. A buzzer is planned.
- No license is stated. The README also gives no ROS 2 distribution, library versions, update rate or measured accuracy.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
