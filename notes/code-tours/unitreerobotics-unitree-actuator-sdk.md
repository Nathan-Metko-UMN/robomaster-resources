# Code tour: unitree_actuator_sdk: Unitree SDK to drive GO-M8010-6, A1 and B1 motors over serial

<!-- source: https://github.com/unitreerobotics/unitree_actuator_sdk -->
<!-- section: embedded/drivers -->
<!-- about: Unitree's Linux SDK for driving GO-M8010-6, A1 and B1 motors over a serial port, with C++ and Python examples, packet layouts and motor ID tools. -->

Official Unitree library and examples that command GO-M8010-6, A1 and B1 motors from a Linux x86 or Arm computer through a serial port, in C++ or Python. The headers and examples are readable, but the code that packs, sends and decodes packets is not in the source shown. It is a motor driver with demos, not a robot controller.

[Repository](https://github.com/unitreerobotics/unitree_actuator_sdk) · license: BSD-3-Clause · commit `5b79a42` of 2025-01-15

## How it runs

1. Build and run: `mkdir build`, `cd build`, `cmake ..`, `make`, with gcc 5.4.0 or newer on x86 and 7.5.0 or newer on Arm. Run with `sudo`, for example `sudo ./example_a1_motor`, or `sudo python3 example_a1_motor.py` inside `python/`.
2. Start-up: the motion examples open `/dev/ttyUSB0` through `SerialPort`. Defaults in `include/serialPort/SerialPort.h` are 4000000 baud, 8 data bits, no parity, 1 stop bit, 16-byte receive length and 20000 us timeout.
3. Command: the example fills a `MotorCmd` (`include/unitreeMotor/unitreeMotor.h`) with `motorType`, `id`, `mode`, `q`, `dq`, `kp`, `kd` and `tau`. It also sets `motorType` in `MotorData`. Values are for the rotor side.
4. Lookup: `queryMotorMode()` turns `MotorMode::BRAKE`, `FOC` or `CALIBRATE` into the mode number for that motor, and `queryGearRatio()` returns its gear ratio. Both are declared in `include/unitreeMotor/unitreeMotor.h`; their bodies are not shown.
5. Packing for GO-M8010-6: `ControlData_t` in `include/unitreeMotor/include/motor_msg_GO-M8010-6.h` is 17 bytes: header, ID and mode, torque, speed, position, two gains, CRC16.
6. Packing for A1 and B1: `MasterComdDataV3` in `include/unitreeMotor/include/motor_msg_A1B1.h` is 34 bytes and ends in a 4-byte CRC. Scales are torque x256, speed x128, position x16384/6.2832, `K_P` x2048, `K_W` x1024.
7. Motor law: a comment in `motor_msg_A1B1.h` gives the torque command as `K_P*delta_Pos + K_W*delta_W + T`. So `kp = 0` with nonzero `kd` and `dq` is speed control, which the basic examples use.
8. Exchange: `serial.sendRecv(&cmd,&data)`, declared in `include/serialPort/SerialPort.h`, sends one command and reads one reply. The reply is 16 bytes for GO-M8010-6 (`MotorData_t`) or 78 bytes for A1 and B1 (`ServoComdDataV3`).
9. Output: `MotorData` holds rotor `q`, `dq` and `tau`, plus `temp`, `merror` and the `correct` flag. The motion examples print position, speed, `temp` and `merror`, sleep 200 us and repeat forever.
10. Output-side control: `example/example_a1_motor_output.cpp` reads the start angle with zero gains, converts output gains to rotor gains, then swings the output shaft 90 degrees each way around that angle on a sine.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/README.md) | Compiler versions, build and run commands, rotor-side rule and gain conversion |
| [`example/example_goM8010_6_motor.cpp`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/example/example_goM8010_6_motor.cpp) | Shortest GO-M8010-6 demo: speed control at 6.28 rad/s on the output side, `kd = 0.01` |
| [`example/example_a1_motor_output.cpp`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/example/example_a1_motor_output.cpp) | Best A1 example: output-side `kp` and `kd` converted to rotor side, sine position target |
| [`example/example_a1_motor.cpp`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/example/example_a1_motor.cpp) | A1 speed control demo, `kd = 2` |
| [`example/example_b1_motor.cpp`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/example/example_b1_motor.cpp) | B1 speed control demo, `kd = 3` |
| [`include/unitreeMotor/unitreeMotor.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/unitreeMotor/unitreeMotor.h) | Main API: `MotorType`, `MotorMode`, `MotorCmd`, `MotorData`, `queryMotorMode()`, `queryGearRatio()` |
| [`include/serialPort/SerialPort.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/serialPort/SerialPort.h) | `SerialPort` class: port settings, `send`, `recv`, and `sendRecv` for one motor or for vectors of motors |
| [`include/IOPort/IOPort.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/IOPort/IOPort.h) | Abstract base class `IOPort`: blocking mode, receive length and timeout |
| [`include/unitreeMotor/include/motor_msg_GO-M8010-6.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/unitreeMotor/include/motor_msg_GO-M8010-6.h) | GO-M8010-6 packet layout, units, fixed-point scales and error codes; comments are in Chinese |
| [`include/unitreeMotor/include/motor_msg_A1B1.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/unitreeMotor/include/motor_msg_A1B1.h) | A1 and B1 packet layout with fixed-point scales and a commented default packet; comments are in Chinese |
| [`include/crc/`](https://github.com/unitreerobotics/unitree_actuator_sdk/tree/5b79a42d81cd69adac1367db79efdb972a898fd1/include/crc) | `crc32.h` (`crc32_core`) and `crc_ccitt.h` (`crc_ccitt`, table based) |
| [`include/serialPort/include/errorClass.h`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/include/serialPort/include/errorClass.h) | `IOException` class and `THROW` macro for port errors |
| [`example/changeID.cpp`](https://github.com/unitreerobotics/unitree_actuator_sdk/blob/5b79a42d81cd69adac1367db79efdb972a898fd1/example/changeID.cpp) | Interactive ID setting for A1 or B1 by turning the motor by hand; set to B1 in the code |
| [`python/`](https://github.com/unitreerobotics/unitree_actuator_sdk/tree/5b79a42d81cd69adac1367db79efdb972a898fd1/python) | One speed demo per motor type; imports `unitree_actuator_sdk` from `../lib` |
| [`motor_tools/`](https://github.com/unitreerobotics/unitree_actuator_sdk/tree/5b79a42d81cd69adac1367db79efdb972a898fd1/motor_tools) | Prebuilt v1.2.4 Linux tools for arm32, arm64 and x86_64: `changeid`, `swboot`, `swmotor`, `cancelboot`, `unisp`; its own README was not shown |

## To run it on your robot

- Serial port: replace `/dev/ttyUSB0` in every file you use from `example/` and `python/`. `example/changeID.cpp` asks for the port name at run time.
- Motor type: set `motorType` in both `MotorCmd` and `MotorData`, and pass the same type to `queryMotorMode()` and `queryGearRatio()`. The examples repeat it in each of these places.
- Motor ID: all motion examples use `cmd.id = 0`. GO-M8010-6 accepts 0 to 14, and 15 is broadcast with no reply. For A1 and B1, `changeID.cpp` can only assign 0, 1 or 2, and 0xBB is broadcast with no reply.
- Baud rate: comments in `unitreeMotor.h` give 4.8M for A1 and 6.0M for B1, while `SerialPort` defaults to 4000000. The A1 and B1 examples pass no baud rate, and the shown source does not reveal if the library changes it.
- Gains: for gear ratio r, divide output-side `kp` and `kd` by r squared. For A1 and B1 also divide `kp` by 26.07 and multiply `kd` by 100, as in `example/example_a1_motor_output.cpp`. GO-M8010-6 needs only the r squared step.
- Targets and feedback: multiply output-side angle and speed by `queryGearRatio()` before sending, and divide `data.q` and `data.dq` by it after receiving. See `example/example_a1_motor_output.cpp`.
- Several motors: use the `sendRecv(std::vector<MotorCmd>&, std::vector<MotorData>&)` overload in `SerialPort.h`, or call the single version per ID. No example shows more than one motor.
- Embedded controller: `SerialPort.h` needs Linux headers such as `termios.h` and `linux/serial.h`. On a microcontroller, rewrite the serial layer and the packing code from the two `motor_msg` headers.

## Worth reusing

- `motor_msg_GO-M8010-6.h`: packed structs for your own GO-M8010-6 driver. Depends only on `stdint.h`. The header byte values are not in this file.
- `motor_msg_A1B1.h`: packed structs for an A1 or B1 driver. Depends only on `stdint.h`. A comment gives the command header bytes as 0xFE 0xEE.
- `include/crc/crc32.h`: `crc32_core()` works on 32-bit words, polynomial 0x04c11db7, start value 0xFFFFFFFF. Depends only on `stdint.h`.
- `include/crc/crc_ccitt.h`: table-based `crc_ccitt()`. It includes nothing, so include `stdint.h` and `stddef.h` (for `size_t`) before it. The caller chooses the start value; the one used is not shown.
- Gain and angle conversion in `example/example_a1_motor_output.cpp`: a few lines of plain math that can be copied into any A1 controller.

## Watch out

- The motor turns as soon as a basic example runs: `dq` is 6.28 rad/s times the gear ratio, about one output turn per second. C++ examples use a negative sign and Python examples a positive one.
- The motion examples loop forever and send no stop or `BRAKE` command on exit. What the motor does when commands stop is not stated in the source shown.
- No example checks the result of `sendRecv()` or `data.correct`. `MotorData` does not initialize `q`, so in `example_a1_motor_output.cpp` a failed first read can give a random start angle. Check both before using `q`.
- Function bodies for `SerialPort`, `MotorCmd`, `MotorData` and the two query functions are not in the source shown. Python loads its module from `../lib`, which is missing from the file list given here; check for it after cloning.
- Comments in `motor_msg_GO-M8010-6.h` call torque, speed and position joint output values, but the README says all commands are for the rotor side. Follow the README and test at low speed.
- `changeID.cpp` broadcasts to all motors on the bus (0xBB), so connect only one. It is set to `MotorType::B1`; edit that for A1. Turn the motor once for ID 0, twice for 1, three times for 2, then type `a` and Enter to save.
- Fixed-point fields limit commands. For A1 and B1, 16-bit scaling keeps `K_P` below 16, `K_W` below 32 and rotor speed below 256 rad/s. For GO-M8010-6, comments limit both gains to 0.0 to 1.0. Clamping is not visible.
- Temperature and errors are printed but never acted on. For GO-M8010-6, `MError` is 0 normal, 1 overheating, 2 overcurrent, 3 overvoltage, 4 encoder fault, and thermal protection trips at 90 C.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
