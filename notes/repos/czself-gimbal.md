# czself/gimbal: STM32F407 two-axis gimbal firmware with BMI088 and two GM6020 motors

<!-- source: https://github.com/czself/gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F407 firmware in C for a two-axis gimbal with BMI088 attitude feedback, two GM6020 motors on CAN, cascaded PID, VOFA+ tuning and a yaw drift debug log. -->

C firmware for a yaw and pitch gimbal: an STM32F407 reads a BMI088 IMU, estimates attitude, and drives two GM6020 motors over CAN with cascaded angle and speed PID. Published by GitHub user czself; no team, season or robot type is stated. The README covers gimbal control only and mentions no shooter, chassis or referee system code.

[Repository](https://github.com/czself/gimbal) · C · license: not stated · last change 2026-12-21

## What you need

- STM32F407IGH6 board (Cortex-M4F) with a 12 MHz external crystal, run at 168 MHz
- BMI088 IMU on SPI1
- 2 GM6020 motors on CAN1 at 1 Mbps: pitch ID 1, yaw ID 5
- CMSIS-DAP debug probe with SWD (configured VID/PID faed:4870, 500 kHz)
- Serial link on USART6 at 921600 baud: TX PG14, RX PG9
- GNU Make and GNU Arm Embedded toolchain (version not given)
- OpenOCD (version not given)
- VOFA+ on a PC for plotting and tuning
- OpenMV camera, only for the separate face detection example

## Build and run

1. Install GNU Make and the GNU Arm toolchain so `arm-none-eabi-gcc`, `arm-none-eabi-objcopy` and `arm-none-eabi-size` run from a terminal.
2. Get the code: `git clone https://github.com/czself/gimbal.git`, then `cd gimbal`.
3. Build with `make -j`. Output is `build/demo1_imu.elf`, `.hex` and `.bin`. Use `make clean` to remove it.
4. Install OpenOCD and edit `openocd.cfg` if your debug probe is not the configured CMSIS-DAP unit.
5. Before power-up, secure the mechanism and check that motor IDs, directions and output limits match your hardware.
6. Run `make flash`. It writes, verifies and resets the board, and gimbal control starts right after the reset.
7. Connect VOFA+ to USART6 at 921600 baud. Channels are listed in `vofa+.csv`; tuning commands are in `Core/Src/main.c`.
8. Optional: run `openmv/face_detect/main.py` in the OpenMV MicroPython environment. It is not part of the Make build.

## Where things are

| Path | What is there |
|---|---|
| `Core/Src/main.c` | Initialization, 5 ms control loop, serial tuning commands |
| `modules/gimbal/motor/gimbal.c` | GM6020 motor module: CAN feedback and motor index mapping |
| `modules/gimbal/pid/pid.c` | Cascaded PID implementation |
| `modules/imu/bmi088/bsp_bmi088.c` | BMI088 driver |
| `modules/imu/ahrs/ahrs.c` | Attitude estimation (AHRS) |
| `modules/imu/vofa` | VOFA+ send and receive protocol |
| [`DEBUG_LOG.md`](https://github.com/czself/gimbal/blob/main/DEBUG_LOG.md) | Debug history: yaw drift, motor ID mapping, CAN send and receive |
| [`vofa+.csv`](https://github.com/czself/gimbal/blob/main/vofa%2B.csv) | VOFA+ channel table |
| [`Makefile`](https://github.com/czself/gimbal/blob/main/Makefile) | Build and flash targets |
| [`openocd.cfg`](https://github.com/czself/gimbal/blob/main/openocd.cfg) | Debug probe and SWD settings |
| `openmv/face_detect/main.py` | Standalone OpenMV face detection example |

## Good to know

- Control chain: IMU attitude and CAN motor feedback feed an angle loop and a speed loop for each axis. The main loop has a 5 ms target period set in code (200 Hz); the README gives no measured timing.
- Bring-up check 1: at rest, watch the attitude angles and gyro readings. Then turn the mechanism slightly and confirm axis directions and feedback signs.
- Bring-up check 2: compare target angle, feedback angle and speed response in VOFA+, and watch steady-state error and output limiting.
- If the yaw angle changes at rest, the README points to `modules/imu/ahrs/ahrs.c` and `DEBUG_LOG.md`, and says to look at gyro zero bias, the integral term and the attitude output.
- If CAN frames arrive but a motor does not move, trace feedback ID `0x209` to the motor index in `modules/gimbal/motor/gimbal.c`, then check that PID output reaches the correct axis.
- If you change the board, debug probe or motor IDs, check and update the matching initialization code.
- The README gives no measured results (tracking error, step response, drift rate) and no PID gains. It describes no auto-aim link; the OpenMV face detection script is a separate example.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- An extra top-level folder with a Chinese name holds reference documents for the board, motors and camera.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
