# Code tour: Development-Board-C-Examples: STM32 lessons for the RoboMaster Type C board (DJI)

<!-- source: https://github.com/RoboMaster/Development-Board-C-Examples -->
<!-- section: embedded/tutorials -->
<!-- about: DJI's numbered STM32 example projects for the RoboMaster Type C board, from blinking an LED to CAN motors, IMU attitude, chassis, gimbal and full robot firmware. -->

Numbered Keil and STM32CubeMX projects for DJI's STM32F4-based Type C board, from an empty project (0) to full robot firmware (20). Each folder is a separate program. Only 47 of 254 text files were read; the chassis, gimbal, CAN driver and referee system sources were not among them. Part of `INS_task.c` was cut too.

[Repository](https://github.com/RoboMaster/Development-Board-C-Examples) · DJI RoboMaster (official) · license: not stated · commit `59d12b1` of 2022-09-03 · [README notes](../repos/robomaster-development-board-c-examples.md)

## How it runs

1. Lessons 0 to 14 have no RTOS: `main()` in each `Src/main.c` calls `HAL_Init()`, `SystemClock_Config()` and the `MX_..._Init()` functions, then loops or waits for interrupts.
2. Lessons 15 to 20 use FreeRTOS 10.0.1: `Src/main.c` sets up peripherals, calls `MX_FREERTOS_Init()` (in `freertos.c`, not shown), then `osKernelStart()`. The tick is 1000 Hz (`Inc/FreeRTOSConfig.h`).
3. `20.standard_robot/Src/main.c` starts ADC, CAN, I2C, SPI, timers and USARTs, then calls `can_filter_init()`, `delay_init()`, `cali_param_init()`, `remote_control_init()` and `usart1_tx_dma_init()`.
4. The same `main.c` includes headers for the calibration, chassis, detect, gimbal, INS, LED, OLED, referee system USART, USB and voltage tasks. Their priorities and periods were not visible.
5. Attitude, start: `INS_task()` in `17.chassis_task/application/INS_task.c` retries `BMI088_init()`, then `ist8310_init()`, every 100 ms until each succeeds. It then sets up the heater PID, `AHRS_init()` and SPI1 DMA.
6. Attitude, read: on a data ready flag, `imu_cmd_spi_dma()` in `INS_task.c` starts one SPI1 DMA read: gyro, accelerometer or temperature. `DMA2_Stream2_IRQHandler()` marks it done, starts the next, and raises a software interrupt after gyro data.
7. Attitude, compute: `INS_task()` waits on `ulTaskNotifyTake()`, applies mounting matrices and offsets in `imu_cali_slove()`, low-pass filters acceleration, then calls `AHRS_update()` and `get_angle()`.
8. Attitude, output: other code reads pointers from `get_INS_angle_point()` (yaw, pitch, roll in rad), `get_gyro_data_point()` (rad/s) and `get_accel_data_point()` (m/s2), declared in `INS_task.h`.
9. IMU heater: `imu_temp_control()` in `INS_task.c` heats at full PWM until the target has been exceeded for over 200 samples, then switches to PID through `imu_pwm_set()`.

## Read in this order

| File | What is there |
|---|---|
| `README.md` | Tool versions and lesson list: MDK-ARM V5, STM32CubeMX 5.2.1, STM32Cube FW_F4 V1.21.1, FreeRTOS 10.0.1. |
| PDF tutorial linked from the README (Chinese file name) | The Chinese embedded software tutorial that goes with the lessons. Not read for this tour. |
| 1.light_led/ to 4.homework_flow_led/ | LED on PH10 (blue), PH11 (green), PH12 (red): GPIO, delays, `TIM1` interrupt, then `TIM5` PWM colour fades. |
| [`5.servo_motor/Src/main.c`](https://github.com/RoboMaster/Development-Board-C-Examples/blob/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/5.servo_motor/Src/main.c) | Servo PWM on `TIM1` and `TIM8`: compare value switches between 500 and 2000 every 1000 ms. |
| 6.key_exit/ and 7.ADC_24V_power/ | Button interrupt with 20 ms debounce; battery voltage, chip temperature and hardware version readings. |
| [`8.USART_receive_and_send/Src/main.c`](https://github.com/RoboMaster/Development-Board-C-Examples/blob/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/8.USART_receive_and_send/Src/main.c) | `USART1` and `USART6` receive and idle interrupts, plus a repeated test string. |
| 9.remote_control_dma/ and 9.remote_control_printf_pc/ | Remote control reception on `USART3` with DMA; the second project prints the values on `USART1` once per second. |
| 10.flash_read_and_write/ to 12.oled/ | Flash sector 11 erase and write, IST8310 magnetometer on `I2C3`, OLED on `I2C2`. |
| [`13.spi_bmi088/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/13.spi_bmi088) | Simplest BMI088 read: `BMI088_read()` every 10 ms over SPI1. Driver in `component/devices/`. |
| 14.CAN/ and 14.PWM_SNAIL/ | CAN motor commands `CAN_cmd_chassis()` and `CAN_cmd_gimbal()`; PWM motor control with `fric_on()` from the remote. |
| 15.freeRTOS_LED/ and 16.imu_temperature_control_task/ | First RTOS projects: three LED tasks, then IMU heater control. |
| [`18.ins_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/18.ins_task) | Attitude estimation as a separate project, without chassis or gimbal code. Read before 17, 19 and 20. |
| [`17.chassis_task/application/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/17.chassis_task/application) | Chassis lesson. `INS_task.c` and `INS_task.h` here are the only application files read for this tour. |
| [`19.gimbal_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/19.gimbal_task) | Gimbal lesson. Adds `TIM1` and a trigger button input on PI7 (`BUTTON_TRIG_Pin`). |
| [`20.standard_robot/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/59d12b1adcd321dbf1f9e9166aef5eb95ab657bf/20.standard_robot) | Full robot: `application/` (39 files), `bsp/boards/` (32 files), `components/` for algorithm, controller, devices and support. |

## To run it on your robot

- Board mounting: edit `BMI088_BOARD_INSTALL_SPIN_MATRIX` and `IST8310_BOARD_INSTALL_SPIN_MATRIX` in `INS_task.c`. The BMI088 matrix maps output X to sensor Y and output Y to minus sensor X.
- Pins: sensor pins are defined in `Inc/main.h`, e.g. BMI088 chip selects PA4 (accelerometer) and PB0 (gyro), interrupts PC4 and PC5; IST8310 reset PG6 and data ready PG3. Change them in CubeMX.
- IMU heater: gains are in `INS_task.h`: `TEMPERATURE_PID_KP` 1600, `TEMPERATURE_PID_KI` 0.2, `TEMPERATURE_PID_KD` 0, output limit 4500 PWM counts. The target comes from `get_control_temperature()`.
- Update rate: `timing_time` in `INS_task.c` is fixed at 0.001 s. Change it if the gyro data rate changes, and recompute the low-pass coefficients in `fliter_num`.
- Clock: `SystemClock_Config()` uses the external crystal with PLLM 6, PLLN 168, PLLP 2. Another board needs values that match its crystal.
- Motor IDs, gear ratios, wheel sizes and chassis or gimbal gains were not in the files read. Start looking in `CAN_receive`, `chassis_task` and `gimbal_task` in the `application/` folders.

## Worth reusing

- `INS_task.c/h`: interrupt and DMA driven attitude task. Needs the BMI088 and IST8310 drivers, `pid.h`, `ahrs.h`, `bsp_spi.h`, `bsp_imu_pwm.h`, FreeRTOS and the calibration and detect tasks.
- `13.spi_bmi088/component/devices/`: BMI088 driver with a simple `BMI088_init()` and `BMI088_read()` interface. The lesson uses SPI1 and has no RTOS.
- `9.remote_control_dma/`: remote control receiver. Other code reads the data through `get_remote_control_point()`. Needs `USART3` and DMA.
- `usart_printf()` in `9.remote_control_printf_pc/Src/main.c`: formatted debug output on `USART1` by DMA. Needs `bsp_usart.h`; its buffer is 256 bytes with no length check.
- `10.flash_read_and_write/bsp/boards/`: flash helpers `flash_erase_address()`, `flash_read()` and `flash_write_single_address()`.

## Watch out

- `14.CAN/Src/main.c` sends 4000 to four chassis motors and 10000 to the gimbal group as soon as it boots, with no remote control or stop condition. Lift the robot or unplug motors first.
- `14.PWM_SNAIL/Src/main.c`: if switch `s[0]` is up at boot, it outputs `fric_on(2000)` until the switch moves or stick `ch[1]` goes above 600. Keep the switch out of the up position unless you want this.
- `5.servo_motor` and `14.PWM_SNAIL` start `TIM1` channel 1 twice and never start channel 4 in `main.c`, so the fourth `TIM1` output is not enabled there.
- `9.remote_control_printf_pc/Src/main.c` passes `mouse.z` without a matching format field. `press_l` shows `mouse.z`, `press_r` shows the left button, `key` shows the right button, and key data is never printed.
- The magnetometer is not read in `17.chassis_task/application/INS_task.c`: the `ist8310_read_mag()` call is commented out, so do not expect a compass heading. `ist8310_init()` must still succeed or the attitude loop never starts.
- `Error_Handler()` is empty in every `main.c` shown. A failed clock or peripheral set-up is not reported and the program carries on.
- `10.flash_read_and_write` erases flash sector 11 at every boot. Do not run it on a board that keeps data there.
- No repository license is stated. `main.c` headers cite ST terms: BSD 3-Clause in lessons 0 to 12 and 14, SLA0044 in 13 and 15 to 20. `INS_task.c` has a DJI copyright line. The README link for lesson 12 opens lesson 11.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
