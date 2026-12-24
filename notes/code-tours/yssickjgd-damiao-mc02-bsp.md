# Code tour: damiao_mc02_bsp: DM-MC02 (STM32H7) board support package, drivers and examples

<!-- source: https://github.com/yssickjgd/damiao_mc02_bsp -->
<!-- section: embedded/drivers -->
<!-- about: STM32H7 board support package for the Damiao DM-MC02 with drivers, filters, DJI and Damiao motor classes, a full test, an empty starter project and a gyro mouse demo. -->

Bare-metal C++ board support package for the Damiao DM-MC02 main controller (STM32H7). It holds three STM32CubeMX/CLion projects: a full test, an empty starter and a gyro mouse. It covers drivers, filters and motor classes; there is no robot-level code such as chassis or gimbal control.

[Repository](https://github.com/yssickjgd/damiao_mc02_bsp) · license: not stated · commit `30ff296` of 2026-08-17 · [README notes](../repos/yssickjgd-damiao-mc02-bsp.md)

## How it runs

1. `dm02_test/Core/Src/main.c`: enables the I-cache, sets clocks, runs the CubeMX `MX_*_Init()` calls (3 FDCAN, 6 UART, SPI2, SPI6, OCTOSPI2, ADC1, timers, `IWDG1`), then calls `Task_Init()` once and `Task_Loop()` forever.
2. `Task_Init()` in `dm02_test/User_File/4_Task/tsk_config_and_callback.cpp` registers callbacks through `USB_Init`, `SPI_Init`, `CAN_Init` and `OSPI_Init`, starts ADC1 and TIM4 to TIM8, sets up devices, PID and Kalman, then sets `init_finished`.
3. There is no RTOS in the task file. `HAL_TIM_PeriodElapsedCallback()` there maps TIM4 to 10 us, TIM8 to 125 us, TIM7 to 1 ms, TIM6 to 1 s and TIM5 to 3600 s tasks. `Task_Loop()` only delays 1 ms.
4. IMU path, same task file: BMI088 pin interrupts call `BSP_BMI088.EXTI_Flag_Callback()`, SPI2 completion calls `SPI_RxCpltCallback()`, and the 10 us, 125 us and 128 ms tasks call the IMU calculation functions in `BSP/BMI088/`.
5. CAN receive: `HAL_FDCAN_RxFifo0Callback()` in `Driver/CAN/drv_can.cpp` (mouse project copy shown) empties FIFO0, stamps the time and calls the registered callback. `CAN1_Callback()` in the task file passes ID `0x206` to `motor`.
6. `Task1ms_Callback()` in the task file sets the `Class_Motor_DJI_GM6020` target angle to `1.0f * PI`, runs its angle and speed PID, then runs a 2-state Kalman filter on motor angle and speed.
7. The same 1 ms task sends 23 floats (raw and processed IMU data, quaternion, Euler angles, temperature, timing) to the Vofa+ PC plotter over USB virtual serial through `Class_Vofa_USB` in `2_Device/Plotter/Vofa/`.
8. The 1 ms task ends with `TIM_1ms_CAN_PeriodElapsedCallback()`, which sends motor frame `0x1fe` on `hfdcan1` in the `drv_can.cpp` copy shown, and `TIM_1ms_IWDG_PeriodElapsedCallback()`, which feeds the watchdog.
9. Tuning input: `Serial_USB_Call_Back()` in the task file reads `q00`, `q11`, `r00` and `r11` from Vofa+ and writes them into the Kalman `Matrix_Q` and `Matrix_R` while running.
10. Mouse demo: `Task1ms_Callback()` in `dm02_mouse_test/User_File/4_Task/tsk_config_and_callback.cpp` scales two gyro axes by 15, uses the board key as left click and sends the report with `USBD_HID_SendReport()`.

## Read in this order

| File | What is there |
|---|---|
| `README.md` | Chinese readme: the three projects, tool versions (CLion 2025.2, arm-none-eabi-gcc 13.3.1, OpenOCD 0.12.0) and the IMU heater warning |
| [`dm02_test/User_File/4_Task/tsk_config_and_callback.cpp`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/4_Task/tsk_config_and_callback.cpp) | Start here: all setup, callbacks and timed tasks of the full example |
| [`dm02_test_pure/User_File/4_Task/tsk_config_and_callback.cpp`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test_pure/User_File/4_Task/tsk_config_and_callback.cpp) | Same structure with empty tasks; only the timestamp, timers and watchdog run. Base for your own code |
| [`dm02_test/Core/Inc/main.h`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/Core/Inc/main.h) | Named pins: power outputs, BMI088, W25Q64 flash, WS2812 LED, servo PWM, buzzer, key, SBUS |
| [`dm02_test/Core/Src/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/Core/Src) | CubeMX peripheral setup; `fdcan.c` has the CAN pins and bit timing, `adc.c` the battery voltage input |
| [`dm02_test/User_File/1_Middleware/Driver/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/1_Middleware/Driver) | Wrappers for ADC, CAN, OSPI, SPI, UART, USB and the watchdog |
| [`dm02_test/User_File/1_Middleware/System/Timestamp/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/1_Middleware/System/Timestamp) | `SYS_Timestamp` time base on TIM5 and the delay functions |
| [`dm02_test/User_File/1_Middleware/Algorithm/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/1_Middleware/Algorithm) | Math library: matrix, quaternion, PID, slope, queue, state machine (`FSM`), frequency filter, Kalman and EKF |
| [`dm02_test/User_File/2_Device/BSP/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/2_Device/BSP) | Onboard parts: BMI088 IMU, buzzer, key, switched power outputs, W25Q64JV flash, WS2812 LED |
| [`dm02_test/User_File/2_Device/Motor/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/2_Device/Motor) | `Motor_DJI` and `Motor_DM` (Damiao) motor classes; the example task uses only `Class_Motor_DJI_GM6020` |
| [`dm02_test/User_File/2_Device/Plotter/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/2_Device/Plotter) | Senders for the Vofa+ and Serialplot PC plotting tools |
| [`dm02_test/User_File/2_Device/Powermeter/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_File/2_Device/Powermeter) | Power meter readers for UART and CAN; not called by the example task |
| [`dm02_test/User_Config/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_test/User_Config) | Flashing configuration, including `daplink.cfg` and `stlink.cfg` for OpenOCD |
| [`dm02_mouse_test/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/dm02_mouse_test) | Gyro mouse demo: the board acts as a USB HID mouse; no motor or plotter folders |
| [`data/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/data) | Offline IMU calibration: `accel_process.py`, `gyro_process.py` and `accel_calib_raw/calibration.m` with raw recordings |
| [`ref/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/30ff2965d55afbcad500027b0e1e5031ea6f93b8/ref) | Board documents collected by the author and linked from the readme; the index lists schematic and pinout PDFs |

## To run it on your robot

- Motor type and ID: change the `motor` class, `motor.Init(&hfdcan1, Motor_DJI_ID_0x206, ...)` and the matching `case (0x206)` in `CAN1_Callback()`, all in `4_Task/tsk_config_and_callback.cpp`.
- CAN transmit list: the `drv_can.cpp` copy shown sends only `0x1fe` on `hfdcan1`. Add a `CAN_Transmit_Data()` call in `TIM_1ms_CAN_PeriodElapsedCallback()` for each other motor group or bus you use. Check the copy in your project.
- More buses: the example calls `CAN_Init()` only for `hfdcan1`. Add calls with callbacks for `hfdcan2` and `hfdcan3` in `Task_Init()`. Pins in `fdcan.c`: PD0/PD1, PB5/PB6 and PD12/PD13 (RX/TX).
- CAN speed: `fdcan.c` uses classic frames, prescaler 3, segments 29 and 10. This gives 1 Mbit/s only if the FDCAN clock is 120 MHz (24 MHz crystal with the PLL settings in `main.c`). The crystal value is not in the source shown.
- Gains: `motor.PID_Angle.Init(12.0f, ...)` and `motor.PID_Omega.Init(0.03f, 5.0f, ...)` in `Task_Init()` are for the author's single GM6020. Retune them for your load.
- Kalman model: `A[0][1] = 0.001f` is the 1 ms step, and the `Q` and `R` values are hand-tuned in `Task_Init()`. Change them if the task period or sensor changes.
- Power outputs: `BSP_Power.Init()` leaves both 24 V outputs and the 5 V output off. Pass `true` for the ones you need, or call `Set_DC24_0()`, `Set_DC24_1()` or `Set_DC5()` from `bsp_power.h`.
- IMU calibration belongs to one board. Record your own data and rerun the scripts in `data/`, which use 9.7947 m/s^2 for gravity. Where the firmware stores the results is not in the source shown; look in `2_Device/BSP/BMI088/`.

## Worth reusing

- `dm02_test_pure/`: a ready starter project with every peripheral configured and empty timed tasks. Needs the DM-MC02 board and the readme's toolchain.
- `alg_filter_kalman.h` and `alg_filter_ekf.h`: header-only templates sized by state, input and measurement. They depend only on `alg_matrix.h` and what it includes.
- `drv_can.cpp`: FDCAN setup, receive callbacks and bus-off restart for three buses. Depends on the STM32H7 HAL, `SYS_Timestamp` and the global `init_finished`.
- `dvc_powermeter.cpp/.h`: current, voltage and power over UART or CAN with a 100 ms online check. Depends on `drv_uart.h` and `drv_can.h`.
- `bsp_power.h`: switches the 24 V and 5 V outputs and reads battery voltage. Depends on `drv_adc.h` and the pin names in `main.h`.
- `data/accel_process.py`: fits accelerometer scale, cross-axis and offset terms (6 or 9 matrix terms). Needs numpy, pandas, scipy and `accel_calib.csv`.

## Watch out

- The motor can move at power-up: `dm02_test` commands a GM6020 with ID `0x206` on CAN1 to angle PI from the first 1 ms task, with no arm switch or remote control check. Secure or unplug it before flashing.
- The IMU heater is wired to 24 V and is off by default. The readme says to confirm IMU data in Vofa+ first, then change `BMI088_Accel.Init(false)` to `true` in `bsp_bmi088.cpp`.
- The watchdog is set up before `Task_Init()` but fed only in `Task1ms_Callback()`, after `init_finished` is true. Long start-up code or a blocked 1 ms task can reset the board. The timeout is not in the source shown.
- `Class_Filter_Kalman` predict does not copy the prior into `Vector_X`, so predict steps without an update do not accumulate. `Class_Filter_EKF` does copy it.
- `Class_Powermeter_UART` never checks `Checksum`, and it counts a frame as online before testing the header, so bad data can still show as `Powermeter_Status_ENABLE`.
- `calibration.m` reads columns `I10` to `I12` as acceleration, but the current `Vofa_USB.Set_Data(23, ...)` call sends raw acceleration as the first three values. Fix the column names for new recordings.
- The three projects each carry their own copy of the libraries, so a fix must be made three times. Some comments are wrong: the GM6020 object is labelled as a 3508, and `dvc_powermeter.cpp` has the Vofa file header.
- No license is stated; user files carry a USTC-RoboWalker copyright. This tour is from part of the source: the motor, BMI088, PID, UART, USB and timer files were not shown, so read them before relying on them.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
