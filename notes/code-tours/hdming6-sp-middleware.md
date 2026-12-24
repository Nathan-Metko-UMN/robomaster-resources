# Code tour: sp_middleware: C++ STM32 device and control library, Tongji SuperPower, 2025 season

<!-- source: https://github.com/HDMing6/sp_middleware -->
<!-- section: embedded/frameworks -->
<!-- about: C++ library for STM32 robots with drivers for DJI, Damiao, LK and DDT motors, IMU, remote, referee system and operator screen, plus PID and chassis math. -->

C++ classes (namespace `sp`) for motors, sensors, remotes, referee data and control math, added to your own STM32 HAL project. Comments give DJI Type C board settings; an FDCAN class covers chips with FDCAN. It is a parts library: no main program, tasks or interrupt callbacks.

[Repository](https://github.com/HDMing6/sp_middleware) · SuperPower (Tongji University) · 2025 · license: not stated · commit `7056c79` of 2025-06-10

## How it runs

1. Set-up: your CubeMX project supplies the HAL handles (`hcan1`, UART, SPI, timer). Your code builds the `sp` objects from them. No example main file is in the source; the order below follows from the class interfaces.
2. Start buses: call `CAN::config()` then `CAN::start()` (`io/can/can.cpp`), or `FDCAN::start()` (`io/fdcan/fdcan.cpp`). Call `BMI088::init()` (`io/bmi088/bmi088.cpp`) from an RTOS task, because it uses `osDelay`.
3. Start serial input: `request()` in `io/dbus/dbus.cpp`, `referee/pm02/pm02.cpp` and `referee/vt03/vt03.cpp` begins one receive-to-idle transfer, by DMA by default. `update()` does not restart it, so call `request()` again after each one.
4. Motor feedback: in your CAN receive callback call `recv()`, compare `rx_id` with each motor's `rx_id`, then call its `read()`. `motor/rm_motor/rm_motor.cpp` turns the bytes into `angle` (rad), `speed` (rad/s) and `torque` (N·m).
5. Operator and referee input: `DBus::update(size, stamp_ms)` fills sticks, switches, mouse and keys. `PM02::update(size)` checks CRC8 and CRC16, then copies each message into a struct such as `robot_status` or `power_heat` (`referee/pm02/pm02.cpp`).
6. Attitude: `BMI088::update()` reads `acc` (m/s^2) and `gyro` (rad/s) and rotates them by `r_ab`. `Mahony::update(acc, gyro)` in `tools/mahony/mahony.cpp` gives quaternion `q` (wxyz), `yaw`, `pitch`, `roll` and their rates.
7. Auto-aim link: `io/vision/vision.cpp` exchanges `SP` frames with the onboard computer over USB CDC. `yaw_motor_torque()` and `pitch_motor_torque()` compute gimbal torque from the received targets, gains and feedforward torque.
8. Control: `calc()` in `tools/mecanum/mecanum.cpp` or `tools/swerve/swerve.cpp` turns chassis speed into wheel speeds (and swerve angles). `PID::calc(set, fdb)` in `tools/pid/pid.cpp` leaves its result in `out`.
9. Motor output: `cmd()` stores a limited command, `write(can.tx_data)` packs it, and `can.send(motor.tx_id)` sends it. DJI, LK and DDT motors share one frame per group of four IDs; each Damiao motor has its own frame.
10. Operator screen: call `UI_Manager::set_sender_id()` with your robot ID, pack elements from `referee/ui/element.hpp` with `pack()`, then pass `data()` and `size()` to `PM02::send()`. Elements start as ADD; later use `set_operate_type()` for MODIFY.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/HDMing6/sp_middleware/blob/7056c7961fc8f501d643d584ced759f4a4ebae5b/readme.md) | Short overview of the four folders and the git submodule command. Many modules also have their own `readme.md`. |
| [`io/can/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/io/can) | `CAN` class for bxCAN chips: accept-all filter, `recv()`, `send()`. Standard 11-bit IDs only. |
| [`io/fdcan/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/io/fdcan) | `FDCAN` class with a similar interface, for chips with FDCAN. Sends classic 8-byte frames and has no `config()`. |
| [`motor/rm_motor/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/motor/rm_motor) | DJI M2006, M3508 and GM6020 (current or voltage mode): CAN IDs, torque scaling, multi-turn angle, `is_alive()`. |
| [`motor/dm_motor/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/motor/dm_motor) | Damiao motors in MIT mode, torque command only (Kp and Kd sent as 0), plus enable and clear-error frames. |
| motor/lk_motor/, motor/ddt_motor/ | LK motors (multi-motor mode, MF series scaling) and DDT motors, both commanded in N·m. |
| [`motor/super_cap/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/motor/super_cap) | Supercapacitor board protocol: receives on 0x301, sends on 0x300, and computes stored energy. |
| [`io/dbus/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/io/dbus) | DJI remote receiver: sticks, two three-position switches, mouse, keyboard, 100 ms alive check. |
| [`io/bmi088/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/io/bmi088) | SPI driver for the BMI088 IMU. Register names are in `bmi088_defs.h`. |
| [`io/vision/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/io/vision) | USB frames to and from the onboard computer: `VisionToGimbal` and `GimbalToVision`. |
| [`referee/referee_protocol/referee_protocol.hpp`](https://github.com/HDMing6/sp_middleware/blob/7056c7961fc8f501d643d584ced759f4a4ebae5b/referee/referee_protocol/referee_protocol.hpp) | Robot IDs, client IDs, command IDs and packed structs for the referee serial protocol. The other referee code builds on it, except `vt02`. |
| [`referee/pm02/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/referee/pm02) | `PM02` class: receives and decodes referee messages 0x0001 to 0x020E and 0x0303, and sends raw bytes. |
| referee/vt02/, referee/vt03/ | Video link receivers: custom controller data (0x0302) and mouse and keyboard (0x0304). `VT03` also decodes its own remote frame. |
| [`referee/ui/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/referee/ui) | Operator screen drawing: lines, shapes, numbers and strings in `element.*`, frame packing in `manager.*`. |
| [`tools/`](https://github.com/HDMing6/sp_middleware/tree/7056c7961fc8f501d643d584ced759f4a4ebae5b/tools) | `pid`, `fuzzy_pid`, `mahony`, `low_pass_filter`, `yaw_feedward`, `crc`, `math_tools`, and kinematics: `mecanum`, `swerve`, `diff_drive`, `diff_gear`, `motor_composer`. |
| io/adc, buzzer, led, servo, ws2812, plotter | Small helpers: battery voltage, PWM buzzer, RGB LED, PWM servo, one WS2812 LED over SPI, and a serial plot stream of up to 10 floats. |

## To run it on your robot

- Build: the file tree shows no `CMakeLists.txt`. Add the `.cpp` files to your own build with the library root on the include path. Compile only modules whose CubeMX headers exist, for example `io/can` or `io/fdcan`.
- CAN: `CAN::config()` in `io/can/can.cpp` uses filter bank 0 for `hcan1` and 14 for any other bus, and routes all frames to FIFO0. `FDCAN` sets no filter, so set one in your project if you need it.
- DJI motors: pass ID (1 to 8), type and `ratio` to `RM_Motor`. The default ratio is 1.0; use `M3508_P19` or `M2006_P36` for stock gearboxes. `GM6020` takes N·m and `GM6020_V` takes volts, so match the motor's mode.
- Damiao motors: `can_id`, `master_id`, `pmax`, `vmax` and `tmax` in the `DM_Motor` constructor must match the values stored in the motor driver, or angle, speed and torque are scaled wrongly.
- IMU: give `BMI088` your SPI handle, both chip-select pins and the mounting matrix `r_ab`. Ranges are fixed at 6 g and 2000 deg/s in `io/bmi088/bmi088.cpp`; the gyro scale formula is wrong for ranges of 500 deg/s and below.
- Chassis: pass wheel radius, half length and half width in meters, plus the reverse flags, to `Mecanum` or `Swerve`. For swerve, call `init()` with the four steering zero angles, measured with all wheel motor shafts facing the same way.
- Supercapacitor: IDs 0x300 and 0x301, the byte layout and `CAPACITANCE = 4.5454f` in `motor/super_cap/` fit one specific capacitor board. Change them for yours.
- Referee and vision: compare the structs in `referee_protocol.hpp` with your season's protocol. The onboard computer must use the same frames as `io/vision/vision.hpp`. `RefereeCustomData` in `vt03.hpp` fits one custom controller.

## Worth reusing

- `referee/referee_protocol/referee_protocol.hpp`: 2025 referee IDs and packed structs. Needs only standard C++ headers.
- `referee/ui/`: operator screen elements and frame packing. Needs `referee_protocol.hpp` and `tools/crc`, no HAL.
- `motor/rm_motor/`: DJI motor scaling to N·m and rad. Needs only `tools/math_tools`; works with any CAN driver that supplies 8 bytes.
- `tools/swerve/` and `tools/mecanum/`: wheel math with no hardware calls. Need `tools/math_tools`. Only `Mecanum` also computes chassis speed from wheel speeds.
- `tools/mahony/`: 6-axis attitude filter that starts from the accelerometer. Needs only `<cmath>`; call it at the fixed `dt` you pass in.
- `tools/pid/`: PID with derivative on feedback, trapezoidal integral, output limits and angle wrap (`angular`). Needs `tools/math_tools`.

## Watch out

- Lost links: only `DBus`, `RM_Motor`, `DM_Motor` and `SuperCap` have `is_alive()` (100 ms), and nothing stops output for you. `Vision`, `PM02`, `VT02` and `VT03` keep their last values, so `Vision::control` can stay true after a cable drops.
- `BMI088::init()` loops forever if the sensor does not answer. The code has no gyro zero-offset calibration, and the accelerometer cannot correct yaw in `Mahony`, so expect yaw drift unless you subtract the gyro bias yourself.
- Kd differs between controllers: `PID` divides the derivative by `dt`, `FuzzyPID` does not. In `FuzzyPID`, an error or error rate at or beyond its scale gives zero membership, so the gain adjustment drops to zero.
- `PM02` and `VT03` copy the length stated in the frame, without checking it against the struct size. A longer message in a newer protocol would overwrite nearby memory. `VT02` checks a CRC without comparing the length to its 50-byte buffer.
- `vt02.hpp` and `vt03.hpp` define the same struct names, so one file cannot include both. They also read 0x0304 mouse axes in opposite byte order: `VT02` takes the high byte first, `VT03` the low byte first.
- `DiffDrive` turns clockwise for positive `w`; `Mecanum` and `Swerve` turn counterclockwise. `YawFeedward` compares the target with a slow filter (0.1), which works out to about 10 times the true acceleration on a steady ramp.
- `DM_Motor` gives `cmd_torque_` no starting value, so call `cmd(0)` before the first `write()`. It has an enable frame but no disable frame. M3508 IDs 5 to 8 and GM6020 IDs 1 to 4 share feedback IDs 0x205 to 0x208.
- No license is stated, so ask the team before reusing code. The readme installs from `TongjiSuperPower/sp_middleware`, not this repository; compare the two first. Most HAL return values are ignored, so failed sends go unnoticed.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
