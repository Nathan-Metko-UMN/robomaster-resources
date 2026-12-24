# Code tour: withSolitude/26_robomaster: hero and infantry firmware, RM2026, team not known

<!-- source: https://github.com/withSolitude/26_robomaster -->
<!-- section: embedded/robot-code -->
<!-- about: RM2026 STM32 firmware for a two-board hero and an infantry, in five layers based on USTC's framework, with Damiao gimbal motors, an IMU filter and jam clearing. -->

C++ firmware on STM32 HAL, no RTOS started in `main.c`. The hero uses an STM32F4 chassis board and an STM32H7 gimbal board; the infantry folder holds one STM32H7 project. The README offers it for reference only and lists unfinished parts. This tour saw 49 of 242 text files, mostly start-up and board drivers.

[Repository](https://github.com/withSolitude/26_robomaster) · 2026 · license: not stated · commit `cbf2279` of 2026-05-17 · [README notes](../repos/withsolitude-26-robomaster.md)

## How it runs

1. Hero chassis start: `hero/c_board_chassis/Core/Src/main.c` sets up clocks, CAN1, CAN2, IWDG, SPI1, timers, six UARTs, USB, ADC1 and I2C3, then calls `Task_Init()` once and `Task_Loop()` forever.
2. Hero gimbal start: `hero/dm_mc02_gimbal/Core/Src/main.c` turns on the instruction cache, sets up FDCAN1 to FDCAN3, UARTs, SPI2, SPI6, OCTOSPI2 and timers, then calls the same two functions.
3. Task layer: `User_File/5_Task/tsk_config_and_callback.h` declares `Task_Init` and `Task_Loop`. The README says this layer also holds peripheral callbacks and timer scheduling. The implementation was not shown.
4. Referee path (README): the hero chassis board receives referee system data and sends it to the gimbal board. Look in `2_Device/Referee/` and `3_Robot/Slave_Connection_With_Master/`. The message layout was not shown.
5. IMU read: in `hero/dm_mc02_gimbal/User_File/2_Device/BSP/BMI088/bsp_bmi088.cpp`, `EXTI_Flag_Callback` marks data ready and `TIM_10us_Calculate_PeriodElapsedCallback` starts one SPI read at a time.
6. Attitude: `TIM_125us_Calculate_PeriodElapsedCallback` in that file runs a quaternion EKF; the accelerometer corrects only if its chi-square value is 5.0 or less. Not shown: whether the gimbal loop uses this IMU or the Damiao one.
7. Whole-robot control (README): the hero gimbal board controls the entire robot. `Class_Robot` in `hero/dm_mc02_gimbal/User_File/4_Interaction/` joins the state machines and control logic.
8. Gimbal output (README): Damiao motors run in MIT mode, with an IMU position outer loop, a motor speed inner loop, gravity compensation and rate feedforward. See `3_Robot/Gimbal/`.
9. Chassis output (README): force feedforward plus a wheel speed loop, with leg joint motors, track drive, and a limit on predicted power. See `3_Robot/Chassis/`.
10. Shooter output (README): a state machine detects a jam and reverses the feeder wheel to protect the motor and structure. See `3_Robot/Shoot/`.

## Read in this order

| File | What is there |
|---|---|
| [`hero/dm_mc02_gimbal/Core/Src/main.c`](https://github.com/withSolitude/26_robomaster/blob/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/Core/Src/main.c) | Start-up order of the board that controls the whole hero |
| [`hero/dm_mc02_gimbal/User_File/5_Task/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/5_Task) | `Task_Init`, `Task_Loop`, and per the README the callbacks and timer scheduling; read this next |
| [`hero/dm_mc02_gimbal/User_File/4_Interaction/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/4_Interaction) | `Class_Robot`: top-level state machines and control logic (README) |
| [`hero/dm_mc02_gimbal/User_File/3_Robot/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/3_Robot) | Chassis, Gimbal, Shoot, and the link between the two boards |
| [`hero/dm_mc02_gimbal/User_File/2_Device/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/2_Device) | DJI and Damiao motors, DR16 receiver, video link input, referee system, aimbot link, Damiao IMU, VOFA plots |
| [`hero/dm_mc02_gimbal/User_File/2_Device/BSP/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/2_Device/BSP) | On-board parts: BMI088 IMU, buzzer, key, power outputs, W25Q64JV flash, WS2812 LED |
| [`hero/dm_mc02_gimbal/User_File/1_Middleware/2_Algorithm/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/1_Middleware/2_Algorithm) | PID, slope, FSM, RLS, queue, matrix, quaternion, EKF, Kalman and frequency filters |
| [`hero/dm_mc02_gimbal/User_File/1_Middleware/1_Driver/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/User_File/1_Middleware/1_Driver) | Wrappers for CAN, UART, SPI, OSPI, USB, ADC and watchdog |
| [`hero/dm_mc02_gimbal/Core/Inc/main.h`](https://github.com/withSolitude/26_robomaster/blob/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/dm_mc02_gimbal/Core/Inc/main.h) | Pin names of the STM32H7 board |
| [`hero/c_board_chassis/Core/Src/main.c`](https://github.com/withSolitude/26_robomaster/blob/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/c_board_chassis/Core/Src/main.c) | Start-up order of the hero's lower board |
| [`hero/c_board_chassis/User_File/2_Device/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/c_board_chassis/User_File/2_Device) | Lower board devices: referee system, two supercapacitor versions, power meter, motors, IMUs |
| [`hero/c_board_chassis/User_File/3_Robot/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/hero/c_board_chassis/User_File/3_Robot) | Lower board folders for Chassis, Gimbal, Shoot and the board link (contents not shown) |
| [`infantry/dm_hc02_chassis/User_File/`](https://github.com/withSolitude/26_robomaster/tree/cbf22790a4abf7465e19b87905d00be4a380a0e6/infantry/dm_hc02_chassis/User_File) | Infantry project, moved over from the hero and trimmed; has its own Chassis, Gimbal, Shoot and Supercap folders |

## To run it on your robot

- IMU calibration: replace `ACCEL_AFFINE_DATA`, `ACCEL_BIAS_DATA` and `GYRO_ZERO_OFFSET` in `2_Device/BSP/BMI088/bsp_bmi088.h`. They were measured for a sensor heated to 50 C.
- STM32H7 pins: check `Core/Inc/main.h` against your board. It sets BMI088 chip selects on PC0 and PC3, 24 V switches on PC13 and PC14, the 5 V switch on PC15 and battery voltage on PC4.
- STM32H7 CAN wiring: `Core/Src/fdcan.c` uses PD0/PD1 for FDCAN1, PB5/PB6 for FDCAN2 and PD12/PD13 for FDCAN3. All three use classic 8-byte frames.
- STM32F4 CAN wiring: `hero/c_board_chassis/Core/Src/can.c` uses PD0/PD1 for CAN1 and PB5/PB6 for CAN2. Check its bit timing if your APB1 clock differs.
- Battery voltage: `Get_Power_Voltage()` in `2_Device/BSP/Power/bsp_power.h` assumes a 16-bit ADC, a 3.3 V reference and an 11:1 divider.
- Motor IDs, gear ratios, wheel sizes and gains were not in the files shown. Look first in `3_Robot/Chassis/`, `3_Robot/Gimbal/`, `3_Robot/Shoot/` and the `Init` calls in `5_Task/`.

## Worth reusing

- `Class_BMI088` in `2_Device/BSP/BMI088/`: IMU reads and quaternion EKF with outlier rejection. Needs the repo's matrix, quaternion, EKF, SPI and timestamp code, plus 10 us, 125 us and 128 ms timer calls.
- `Class_WS2812` in `2_Device/BSP/WS2812/`: drives one RGB status LED over SPI6. Needs only `drv_spi.h` and a 10 ms call.
- `Class_Buzzer` in `2_Device/BSP/Buzzer/`: tone and loudness on TIM12 channel 2, with a note frequency table. Needs a 1 MHz timer count and `alg_basic.h`.
- `Class_Power` in `2_Device/BSP/Power/`: switches two 24 V outputs and one 5 V output and reads battery voltage. Needs `drv_adc.h` and the pin names in `main.h`.
- Jam-clearing state machine in `3_Robot/Shoot/` (described in the README, code not shown). Expect it to depend on the motor and `FSM` classes.

## Watch out

- No license is stated, and many files carry a USTC-RoboWalker copyright line. Ask before you reuse code outside the team.
- The watchdog is off on both STM32H7 projects: `MX_IWDG1_Init()` is commented out in `main.c`. The STM32F4 chassis board does start its watchdog.
- `drv_djiboarda.cpp` in the hero chassis project is written for DJI board A, but the project's CAN2 pins differ from those in `drv_djiboarda.h` and `gpio.c` sets up none of its LED or 24 V pins. Do not call `BSP_Init` unchecked.
- `Class_W25Q64JV::Init` loops forever if the flash chip never returns ID `0x001740ef`. If your start-up calls it, a missing chip stops the robot from starting.
- Flash writes look broken in `bsp_w25q64jv.h`: `Set_Write_Enable` sets `Busy_Flag`, then `Auto_Polling_With_Timeout` returns at once because it is set. Write enable is then never confirmed. Test before use.
- The hero and infantry `bsp_bmi088.h` hold identical IMU calibration numbers, so at least one robot probably runs values measured on another board.
- README limits: RLS power fitting never ran on the robot for lack of a power meter; slope compensation and automatic step climbing are only suggestions; shooter logic needs work.
- The README prefers the infantry leg joint control (Damiao MIT mode or its one-to-four mode) over position-speed mode. For the rest, it says to read the hero code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
