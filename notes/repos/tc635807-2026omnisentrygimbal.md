# 2026OmniSentryGimbal: gimbal board firmware for an omni wheel sentry, 2026 season

<!-- source: https://github.com/TC635807/2026OmniSentryGimbal -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 FreeRTOS firmware for a 2026 omni wheel sentry's gimbal board: yaw/pitch control, shooter, referee system decoding and a documented vision serial protocol. -->

STM32F407 firmware for the upper (gimbal) board of a 2026 RoboMaster sentry. It runs yaw/pitch control, IMU attitude, the shooter, referee system decoding and a serial link to the vision computer. The chassis board firmware is a separate repository. The team is not named.

[Repository](https://github.com/TC635807/2026OmniSentryGimbal) · C · 2026 · license: not stated · last change 2026-10-06

## What you need

- STM32F407IGHx main controller (C board) for the gimbal, plus a second C board for the chassis, linked by CAN
- BMI088 six-axis IMU
- DJI 6020 yaw motor, CAN ID 2, frame headers 0x1FF / 0x2FF
- LK pitch motor, CAN ID 1, frame header 0x141 (exact model not stated)
- Two DJI friction wheel motors, left ID 2 and right ID 1 (model not stated); DJI 3508 feeder wheel motor, ID 2, frame headers 0x200 / 0x1FF
- DBUS remote receiver on USART (18-byte frames)
- Onboard computer for vision or operator commands, over USART and USB
- CMake 3.22 or newer, Ninja, arm-none-eabi-gcc/g++ in PATH (STM32CubeCLT recommended)
- ST-LINK with STM32CubeProgrammer, or OpenOCD

## Build and run

1. Install CMake 3.22+, Ninja and the ARM GCC toolchain, and add the compiler to PATH. STM32CubeCLT includes the toolchain.
2. Configure with `cmake --preset Debug`.
3. Build with `cmake --build --preset Debug`. Replace `Debug` with `Release` in both commands for a release build.
4. Without presets: `cmake -B build/Debug -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake -DCMAKE_BUILD_TYPE=Debug`, then `cmake --build build/Debug`.
5. Flash `build/Debug/sentriomeni2026.elf` through ST-LINK with STM32CubeProgrammer or OpenOCD.
6. Test the vision link with `generate_gimbal_packet.py` (creates a gimbal-to-vision frame) and `generate_gimbal_packet_decode.py` (parses vision-to-gimbal data).
7. To change pins or peripherals, edit `2026sentriomeni.ioc` in STM32CubeMX. When regenerating, do not overwrite handwritten folders such as `Task/`, `Communication/` and `Algorithm/`.

## Where things are

| Path | What is there |
|---|---|
| [`Task/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Task) | FreeRTOS tasks: GimbalTask, FireTask (shooter), ImuTask, ControlCenterTask (remote/USB input to targets), UsbConnectTask, TestTask |
| [`Communication/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Communication) | DBUS, USART with DMA, USB and referee system protocol and decoding code |
| [`Communication_Summary.md`](https://github.com/TC635807/2026OmniSentryGimbal/blob/main/Communication_Summary.md) | Communication document; the README refers to it, and to the real robot, for board roles and full wiring |
| [`PID/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/PID) | Angle, speed and temperature PID code, including PidBase |
| [`Algorithm/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Algorithm) | CRC8/CRC16 and the FusionAHRS and MahonyAHRS attitude filters |
| [`BSP/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/BSP) | CAN abstraction, DWT microsecond timing and debug helpers |
| [`BMI088/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/BMI088) | IMU driver |
| [`Message_Bus/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Message_Bus) | Message passing between tasks |
| [`Chassis/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Chassis) | Definitions shared with the chassis board |
| [`Debug_vars/`](https://github.com/TC635807/2026OmniSentryGimbal/tree/main/Debug_vars) | Variables for live debugging and plotting on a PC |
| [`2026sentriomeni.ioc`](https://github.com/TC635807/2026OmniSentryGimbal/blob/main/2026sentriomeni.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`generate_gimbal_packet.py`](https://github.com/TC635807/2026OmniSentryGimbal/blob/main/generate_gimbal_packet.py) | Creates a test gimbal-to-vision frame; the matching decode script is next to it |

## Good to know

- This is only half of the sentry firmware. The chassis board code is at https://github.com/TC635807/2026OmniSentryChassis.
- Gimbal to vision: 43 bytes, little-endian, header 'S' 'P', then mode, quaternion (w,x,y,z), yaw, yaw rate, pitch, pitch rate, muzzle speed, shot count (uint16) and CRC16 over bytes 0-40.
- Vision to gimbal: 29 bytes, little-endian, header 'S' 'P', then mode, yaw with velocity and acceleration, pitch with velocity and acceleration, and CRC16 over bytes 0-26.
- The README does not give angle units, mode values, CRC16 parameters or baud rate. A separate protocol file in the top folder (Chinese file name) is described as the full definition.
- For another robot, check motor types, CAN IDs, pin setup and PID gains. The README gives no gains or tuning procedure.
- No test results are given: no control accuracy, loop rates, muzzle speed or match record.
- No license is stated for the team's own code, so ask the author before reuse. The README notes that ST and FreeRTOS libraries keep their own licenses.
- There is no CI, and the README says building and flashing must be verified locally. The repository was created and last changed on 2026-10-06.
- The README is in Chinese with a short English summary at the end.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
