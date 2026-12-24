# GY-H1: six-axis IMU module with CAN, USB and UART output (ICM42688-P, GD32F303)

<!-- source: https://github.com/Q1anWan/GY-H1 -->
<!-- section: electrical/sensors -->
<!-- about: Schematic, fabrication files and firmware for a six-axis ICM42688-P IMU board that sends EKF quaternions or raw data over CAN, USB or UART at up to 1 kHz. -->

A small IMU board that sends orientation quaternions or raw gyro and accelerometer data to a robot's main controller. The README says it opens the schematic, fabrication files, firmware source and a PC setup app with source. Published by GitHub user Q1anWan; team not stated. Latest logged firmware is V1.3.0 (2023-08-31).

[Repository](https://github.com/Q1anWan/GY-H1) · C · license: not stated · last change 2023-08-30

## What you need

- GY-H1 board, built from the published fabrication files
- IMU: ICM42688-P, with vibration-isolation island and temperature compensation circuit
- MCU: GD32F303CET6, overclocked to 288 MHz
- Keil5 for the firmware project
- RT-Thread (per the library index) and the ARM CMSIS-DSP sources included under `Code/DSP`
- PC setup app `GY-H1_Assistance_V1.1.exe`, written in Python 3.11.0
- GH1.25 connectors for UART and CAN, USB-C for the virtual serial port
- Optional: 3D-printed fixture for six-position accelerometer calibration

## Build and run

1. Build the board from the files in the repository. Check the CAN connector first: PCB V1.1 files (silkscreen V1.0) put H on the left and L on the right, opposite to RoboMaster boards.
2. Connect by USB-C (virtual serial port) or by the TTL UART at 864000 bit/s.
3. Open `GY-H1_Assistance_V1.1.exe` to set output type, rate and interface, and to calibrate gyro and accelerometer offsets. Set output type and rate back by hand after calibrating.
4. Or configure by 4-byte commands: `30 01 00 1A` enters configuration mode, `30 02 01 11` selects CAN, `30 02 02 F3` selects quaternions, `30 03 00 8B` sets 1 kHz, `30 01 01 44` exits and restarts.
5. Or use the Key button (nearest the board edge): hold 3 s for output selection, then short presses switch it. Steady green is USB, steady blue is CAN. Settings save and the board restarts after 5 s without a press.
6. To set the CAN ID by button, short-press in CAN mode to enter ID setting, then press once per ID step, up to 9. In use, the LED blinks ID + 1 times.
7. On the robot, read CAN at 1 Mbit/s, standard frames, DLC 8. For ID 1, `0x310` carries quaternion floats A and B, `0x311` C and D. For ID 3, commands go to `0x332`: byte 0 = 1 restart, 2 reset quaternion, 3 send offsets.
8. On UART or USB, parse by header byte: `0x40` quaternion (18 bytes), `0x41` raw data (14 bytes), `0x42` offsets (14 bytes). The last byte is CRC-8/MAXIM; code and table are in the README.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Q1anWan/GY-H1/blob/main/README.md) | Full protocol tables, button and LED behavior, flash layout, CRC-8 code and change log (Chinese) |
| [`Code/Algorithm/main.cpp`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/main.cpp) | Main source file of the application code |
| [`Code/Algorithm/IMU.cpp`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/IMU.cpp) | IMU source file |
| [`Code/Algorithm/QuaternionEKF.c`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/QuaternionEKF.c) | Extended Kalman filter for orientation, used since V1.3.0 |
| [`Code/Algorithm/kalman_filter.c`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/kalman_filter.c) | Kalman filter source that accompanies the EKF |
| [`Code/Algorithm/MsgThread.cpp`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/MsgThread.cpp) | Message thread source |
| [`Code/Algorithm/Controller.cpp`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/Controller.cpp) | Controller source |
| [`Code/Algorithm/QCSLite.cpp`](https://github.com/Q1anWan/GY-H1/blob/main/Code/Algorithm/QCSLite.cpp) | Source file by name only; its purpose is not explained in the README |
| [`Code/DSP/`](https://github.com/Q1anWan/GY-H1/tree/main/Code/DSP) | ARM CMSIS-DSP library, which accounts for many of the 696 files in `Code` |
| [`Document/`](https://github.com/Q1anWan/GY-H1/tree/main/Document) | 8 files, not itemized in the listing seen for this note |
| [`Upper/`](https://github.com/Q1anWan/GY-H1/tree/main/Upper) | 5 files; the folder name suggests the PC setup app |

## Good to know

- CAN H and L are swapped versus RoboMaster boards on PCB V1.1 files. The README's fix is to fit a vertical GH1.25 2-pin connector in place of the horizontal one.
- The README's CAN ID formula, `0x300+(ID<<8)`, conflicts with its examples: ID 1 is `0x310` and ID 2 is `0x320`, which matches `ID<<4`. Check the firmware or a bus capture before writing a driver.
- The command that requests the offsets once appears as `30 00 03 BF` in the text but `30 00 04 BF` in the table. The table lists `30 00 03 3C` as output off.
- CAN and USB-C output cannot run together. The UART port keeps sending in either mode. Output rates are 1 kHz, 500 Hz, 250 Hz and 125 Hz.
- Raw data is not offset-corrected. Corrected value = raw + offset/1000, except accelerometer Z, which uses 800 for a wider range. Offsets can be requested over UART, USB or CAN.
- V1.3.0 replaced the Mahony filter with an EKF from WangHongxi2001/RoboMaster-C-Board-INS-Example. The README's signal chain section still describes Mahony at 1 kHz.
- The author measured robot plate vibration at 120 to 150 Hz. The sensor samples at 1000 Hz through a 536 Hz anti-alias filter and a 111 Hz low-pass filter. No drift or accuracy figures are given.
- Avoid firmware before V1.2, which fixed a CAN bug that crashed the system. V1.2.2 also removed an extra 100 us delay caused by a sensor configuration error.
- No license is stated, so ask the author about reuse terms. The README gives no steps for building or flashing the firmware, and the last repository change was in August 2023.

## Known problems and fixes

- **OverflowError in the PC tool when writing accelerometer calibration data to the module.** The ICM-42688 Z axis offset is out of the normal range, from bad calibration or a poor chip. Owner's advice: after soldering, leave it powered for at least 24 h so the drift settles, then calibrate again. For AHRS use this offset is not important. ([issue 2](https://github.com/Q1anWan/GY-H1/issues/2))
- **Can CAN and the USB serial port be used at the same time?** No. To save cost the design supports only CAN+UART or USB+UART. If you need CAN and a PC link together, connect a USB to TTL adapter to the module's UART. ([issue 1](https://github.com/Q1anWan/GY-H1/issues/1))
- **Why is the heater NMOS on the high side of the heating resistor, which limits heating power?** The owner says the heater layout was limited by the board shape, and that high heating power is not needed to hold the working temperature. ([issue 3](https://github.com/Q1anWan/GY-H1/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
