# Code tour: RoboMaster C Board INS Example: quaternion EKF attitude, Wings of Dream, 2022

<!-- source: https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example -->
<!-- section: embedded/state-estimation -->
<!-- about: Type C board firmware that estimates attitude and x/y gyro bias from the BMI088 IMU with a quaternion EKF, chi-square rejection of motion acceleration and IMU heating. -->

FreeRTOS firmware for the RoboMaster Type C board (STM32F407) that reads the BMI088 IMU and estimates yaw, pitch, roll and x/y gyro bias with a quaternion EKF. It is a standalone demo: results stay in global variables, with no CAN or serial output and no motor control.

[Repository](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example) · WINGS OF DREAM (Harbin Engineering University) · 2022 · license: not stated · commit `4361e22` of 2022-08-13 · [README notes](../repos/wanghongxi2001-robomaster-c-board-ins-example.md)

## How it runs

1. `Src/main.c`: sets the 168 MHz clock, starts GPIO, DMA, SPI1 and TIM10, calls `DWT_Init(168)`, then repeats `BMI088_init(&hspi1, 1)` until it returns `BMI088_NO_ERROR`.
2. `Components/Devices/BMI088driver.c`: configures accel (6 g, 800 Hz) and gyro (2000 deg/s, 230 Hz bandwidth). `Calibrate_MPU_Offset` averages 6000 samples for gyro offsets and gravity norm, and retries if the board moved.
3. `Src/freertos.c`: creates one task, `INSTask` (normal priority, stack 1024 words). It calls `INS_Init()` once, then loops `INS_Task()` and `osDelay(1)`, so the rate is about 1 kHz.
4. `Application/ins_task.c`: `INS_Init` sets EKF noise with `IMU_QuaternionEKF_Init(10, 0.001, 10000000, 1, 0)`, sets up the heater PID and starts the TIM10 PWM.
5. `Application/ins_task.c`: each `INS_Task` measures `dt` with the DWT cycle counter, calls `BMI088_Read`, and applies the mounting correction `IMU_Param_Correction` (identity by default).
6. `Components/Algorithm/QuaternionEKF.c`: `IMU_QuaternionEKF_Update` takes gyro in rad/s and accel in m/s^2, builds matrix F, normalizes accel as the measurement, sets Q and R, and calls `Kalman_Filter_Update`.
7. `Components/kalman_filter.c`: runs the filter steps and calls the EKF hooks `User_Func0_f` to `User_Func3_f`. The EKF skips the standard gain and state update (`SkipEq3`, `SkipEq4`) and uses its own.
8. `Components/Algorithm/QuaternionEKF.c`: `IMU_QuaternionEKF_xhatUpdate` does the chi-square test. A fail means prediction only, but over 50 fails at rest force an update. An update scales the gain, limits the bias step and leaves `q3` uncorrected.
9. `Application/ins_task.c`: copies `q`, `Yaw`, `Pitch`, `Roll` (degrees) and `YawTotalAngle` into global `INS`, and computes gravity-free acceleration `MotionAccel_b` (body) and `MotionAccel_n` (earth).
10. `Application/ins_task.c`: every second pass `IMU_Temperature_Ctrl` runs a PID toward `RefTemp` = 40 C and writes the heater PWM through `TIM_Set_PWM` in `Bsp/bsp_PWM.c`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/README.md) | Chinese derivation of the EKF: state, process and measurement models, chi-square test, fading factor |
| [`Application/ins_task.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Application/ins_task.c) | Main application: IMU read, EKF call, frame transforms, motion acceleration, heater; unused quaternion helpers at the end |
| [`Application/ins_task.h`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Application/ins_task.h) | `INS_t` output struct, `IMU_Param_t` mounting correction, axis macros `X`, `Y`, `Z` |
| [`Components/Algorithm/QuaternionEKF.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Algorithm/QuaternionEKF.c) | The EKF: F, H, Q, R set-up, chi-square test, adaptive gain, bias limit, Euler angles |
| [`Components/Algorithm/QuaternionEKF.h`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Algorithm/QuaternionEKF.h) | `QEKF_INS_t`: all filter state, flags and tuning values; useful list for a debugger watch window |
| [`Components/kalman_filter.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/kalman_filter.c) | General Kalman filter on CMSIS-DSP matrices with user hooks; the header comment has a height-estimation example |
| [`Components/kalman_filter.h`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/kalman_filter.h) | `KalmanFilter_t`, matrix macros and the `user_malloc` choice |
| [`Components/Devices/BMI088driver.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Devices/BMI088driver.c) | BMI088 register set-up, boot calibration and `BMI088_Read` |
| [`Components/Devices/BMI088driver.h`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Devices/BMI088driver.h) | Sensitivities, fallback offsets per `INFANTRY_ID`, `IMU_Data_t`, error codes |
| [`Components/Devices/BMI088Middleware.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Devices/BMI088Middleware.c) | Chip-select pins and the one-byte SPI transfer; the hardware port layer |
| [`Bsp/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Bsp) | `bsp_dwt.c` cycle-counter timing and delays; `bsp_PWM.c` duty-cycle write |
| [`Components/Controller/controller.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/Controller/controller.c) | PID, fuzzy PID, feedforward, disturbance observer, tracking differentiator; this demo only uses the PID |
| [`Components/user_lib.c`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Components/user_lib.c) | Limits, deadbands, ramp, angle wrapping, least-squares derivative and smoothing |
| [`Src/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Src) | CubeMX code: `main.c`, `freertos.c`, `spi.c`, `tim.c`, `gpio.c`; `can.c` and `usart.c` are present but not started |
| [`Makefile`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/Makefile) | GCC build of `C_Board_Standard_Robot` (elf, hex, bin); has no flash target |
| [`std.jdebug`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/4361e22fc5c7fa26d2a136548c0f8c4e6f8ff1d2/std.jdebug) | Ozone debugger project named in the README |

## To run it on your robot

- Mounting angle: `INS_Init` in `Application/ins_task.c` sets `IMU_Param.Yaw`, `.Pitch`, `.Roll` to 0 (degrees) and gyro `scale` to 1. Set these if the board is not aligned with the gimbal or chassis axes.
- Axis names: in `QuaternionEKF.c`, `Pitch` is rotation about body X and `Roll` is rotation about body Y. Check signs and names against your robot before closing a loop on them.
- Fallback offsets: `GxOFFSET`, `GyOFFSET`, `GzOFFSET` and `gNORM` in `BMI088driver.h` belong to the authors' boards. Measure your own and select them with `INFANTRY_ID`.
- Board wiring: SPI1 on PB3, PB4, PA7 (`Src/spi.c`); chip selects PA4 (accel) and PB0 (gyro) in `Inc/main.h`; heater on PF6, TIM10 channel 1 (`Src/tim.c`). Change these for another board.
- CPU clock: `DWT_Init(168)` in `Src/main.c` must match the core clock in MHz, or every `dt` in the EKF and PID is wrong.
- Filter tuning: the `IMU_QuaternionEKF_Init` arguments in `INS_Init`, plus `ChiSquareTestThreshold` = 1e-8 in `QuaternionEKF.c`. The test value depends on R, so retune the threshold when you change R.
- Heater: `RefTemp` = 40 C and the PID values (Kp 1000, Ki 20, max output 2000) are in `Application/ins_task.c`. PWM is 1 kHz with 2000 counts, set in `Src/tim.c`.
- Output: read global `INS` in another task, or add a CAN or UART sender. For those, add `can.c` or `usart.c` and the matching HAL driver (`stm32f4xx_hal_can.c` or `stm32f4xx_hal_uart.c`) to the Makefile and call the init functions in `main.c`.

## Worth reusing

- `QuaternionEKF.c/.h`: attitude filter with one update call (gyro rad/s, accel m/s^2, dt s). Needs `kalman_filter.c/.h` and CMSIS-DSP.
- `kalman_filter.c/.h`: general linear filter with hooks for an EKF and optional handling of sensors with different rates. Needs CMSIS-DSP and a heap; swap the `stm32f407xx.h` include for another chip.
- `BMI088driver.c/.h`, `BMI088reg.h`, `BMI088Middleware.c/.h`: BMI088 SPI driver with boot calibration. Needs STM32 HAL and `bsp_dwt.c`.
- `bsp_dwt.c/.h`: loop-time measurement, timeline and short delays (in seconds) from the Cortex-M cycle counter. Uses only CMSIS core registers, but `bsp_dwt.h` includes `main.h`.
- `controller.c/.h`: PID with optional integral limit, filters and derivative on measurement, plus feedforward, `LDOB_t` and `TD_t`. Needs `user_lib.c/.h` (includes `cmsis_os.h`), `bsp_dwt.c` and `arm_math.h`.
- `BodyFrameToEarthFrame` and `EarthFrameToBodyFrame` in `ins_task.c`: plain C vector rotation by a quaternion, no dependencies.

## Watch out

- Keep the robot still at power-on. Calibration takes at least 3 s and retries on motion or a gyro offset above 0.01 rad/s. After 10 s it silently uses stored offsets; the Makefile does not define `INFANTRY_ID`, so that is set 0.
- Calibration runs in `main.c` before the heater starts, so gyro offsets are taken at boot temperature, not at 40 C. `TempWhenCali` is stored but not used in the code shown.
- Yaw drifts. `GyroBias[2]` is always 0 and no magnetometer is read, so only the boot offset corrects the z gyro.
- The README describes a fading factor, but `INS_Init` passes `lambda` = 1, which turns it off. The accel low-pass inside the EKF is also off (`lpf` = 0).
- Heater PID passes `improve` = 0, so the integral limit of 300 is never applied and the integral can wind up. Only total output is limited, and there is no over-temperature or sensor-fault cutoff.
- Sensor faults are weakly handled: a missing BMI088 keeps `main` looping forever with no signal, SPI return codes are ignored, and a failed gyro register check retries forever and can index the error table at 255.
- `Fuzzy_Rule_Implementation` passes the value of `DWT_CNT` as a pointer (missing `&`); fix it before use. Zero every `PID_t` and `KalmanFilter_t` first, because the init functions do not clear the hook pointers.
- No license is stated. This tour did not see all code: parts of `kalman_filter.c`, `QuaternionEKF.c` (including the start of the chi-square step), `controller.c` and the end of the README were cut.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
