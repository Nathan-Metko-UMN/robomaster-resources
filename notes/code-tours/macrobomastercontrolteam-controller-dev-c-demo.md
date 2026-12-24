# Code tour: Controller_Dev_C_Demo: 25 Type C board demos with GCC builds, McMaster RoboMaster, 2026

<!-- source: https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo -->
<!-- section: embedded/tutorials -->
<!-- about: 25 STM32F407 demo projects for the RoboMaster Type C board, from LED blink to a full robot, with English comments and GCC Makefiles; compiled but not tested on hardware. -->

25 separate C firmware projects for the RoboMaster Development Board Type C (STM32F407IGH6), from lighting an LED to a full robot. Each builds with GNU Make and ARM GCC or the original Keil project. The README says all 25 compile and link, but none was run on hardware.

[Repository](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo) · MAC RoboMaster (McMaster University) · 2026 · license: not stated · commit `0e84ecc` of 2026-11-11

## How it runs

1. Build: run `make` inside one demo folder. Teaching demos take their rules from `build_support/common.mk`; `20_standard_robot` has its own Makefile, startup file and linker script. Output is `build/<project>.elf`, `.bin`, `.hex` and `.map`.
2. Flash: building never flashes. With ST-Link and STM32CubeProgrammer, run the demo's `flash` target with `CONFIRM_FLASH=yes` and `PROGRAMMER=` set to the programmer path. It writes the BIN at `0x08000000`.
3. Boot: in the teaching demos `build_support/startup_stm32f407xx.s` calls `SystemInit`, sets up data and BSS, then enters `main`. Each `Src/main.c` runs `HAL_Init()`, `SystemClock_Config()` and the `MX_..._Init()` peripheral calls.
4. Demos 00 to 14b use no RTOS. The work sits in `main()` in `Src/main.c` or in an interrupt callback, such as `HAL_TIM_PeriodElapsedCallback` in `03_timer_led_blink/Src/main.c`.
5. Remote input: `09a_remote_control_dma/Src/main.c` sets up DMA and USART3, then calls `remote_control_init()`. `09b_remote_control_uart_output/Src/main.c` reads `get_remote_control_point()` and prints the values on USART1 every 1000 ms.
6. Motor output: `14a_can_motor_control/Src/main.c` calls `can_filter_init()`, then alternates `CAN_cmd_chassis` and `CAN_cmd_gimbal` with 2 ms delays. `14b_pwm_snail_motor_control/Src/main.c` drives Snail motors by PWM through `fric_on()`.
7. Demos 15 to 20 use FreeRTOS: `Src/main.c` calls `MX_FREERTOS_Init()` (in `freertos.c`, not shown), then `osKernelStart()`. After that only tasks and interrupts run.
8. Chassis: `17_chassis_control/Src/main.c` sets up CAN1, CAN2, SPI1, I2C3, USART3 and USART6, then calls `can_filter_init()`, `control_demo_adapters_init()`, `delay_init()`, `cali_param_init()` and `remote_control_init()` before the scheduler.
9. Gimbal: `19_gimbal_control/Src/main.c` follows the same order without the adapter call, and adds `MX_TIM1_Init()`. It includes `gimbal_task.h`, `INS_task.h`, `calibrate_task.h` and `detect_task.h`.
10. Full robot: `20_standard_robot/Src/main.c` also starts ADC1, ADC3, CRC, RNG, SPI2, I2C1, I2C2 and USART1, and includes headers for the chassis, gimbal, referee system, USB and voltage tasks. The task code was not shown for this tour.

## Read in this order

| File | What is there |
|---|---|
| `README` | Build commands, toolchain versions, flashing steps, and the list of what was and was not checked |
| [`build_support/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/build_support) | Shared `common.mk`, linker script, GCC startup file, `sysmem.c` heap code, FreeRTOS GCC port and CMSIS-DSP sources |
| [`00_cubemx_project_template/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/00_cubemx_project_template) | Empty CubeMX project: clock and GPIO setup only |
| 01_led_on/ to 04b_led_flow_pattern/ | LED demos: GPIO output, three kinds of delay, TIM1 interrupt, TIM5 PWM color control |
| 05a_buzzer/ and 05b_servo_motor/ | TIM4 channel 3 buzzer sweep, and TIM1/TIM8 servo pulses |
| 06_button_external_interrupt/ to 08_uart_transmit_receive/ | Button interrupt with 20 ms debounce; ADC supply voltage, chip temperature and board version; USART1 and USART6 send and receive |
| 09a_remote_control_dma/ and 09b_remote_control_uart_output/ | Remote control receive by DMA, then the same data printed over USART1 |
| 10_flash_read_write/ to 13_bmi088_spi/ | On-chip flash, IST8310 magnetometer on I2C3, OLED on I2C2, BMI088 IMU on SPI1 |
| 14a_can_motor_control/ and 14b_pwm_snail_motor_control/ | CAN motor commands (`CAN_receive.h`, `bsp_can.h`) and PWM Snail motors (`bsp_fric.h`) |
| [`15_freertos_led_tasks/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/15_freertos_led_tasks) | Smallest FreeRTOS example: red, green and blue LED tasks |
| 16_imu_temperature_control/ and 18_inertial_navigation/ | IMU temperature control, then inertial navigation, both under FreeRTOS |
| [`17_chassis_control/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/17_chassis_control) | Chassis demo. Control code in `application/`, board drivers in `bsp/boards/`, algorithm, controller and device code in `components/` |
| [`19_gimbal_control/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/19_gimbal_control) | Gimbal demo with the same folder layout as the chassis demo |
| [`20_standard_robot/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/20_standard_robot) | Complete robot firmware: 48 files directly in `application/`, plus `Scripts/`, `.vscode/` and its own build files |
| [`20_standard_robot/.archify/`](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo/tree/0e84ecce57c43a139ea65907cf67388b3a2bd63e/20_standard_robot/.archify) | Architecture folders for 9 robot setups, such as `infantry_2026_omni`, `infantry_2023_swerve`, `hero_2025_mecanum` and `sentry_2026_omni`; contents not shown |

## To run it on your robot

- CAN motors: `14a_can_motor_control` sends commands through `CAN_receive`. That code and the `application/` folders of 17, 19 and 20 were not shown, so check motor IDs, bus (CAN1 or CAN2) and motor type there first.
- Robot-specific values: demos 17, 19 and 20 are listed as using 2026 omni infantry code. PID gains, gear ratios, wheel size and gimbal limits were not in the source shown; look in their `application/` folders.
- Sensor pins are set in `Inc/main.h`. In 17 to 19: BMI088 chip selects PA4 (accelerometer) and PB0 (gyro), interrupts PC4 and PC5; IST8310 reset PG6 and data ready PG3.
- Clock: `SystemClock_Config()` in every `Src/main.c` uses the external crystal with PLLM 6, PLLN 168, PLLP 2. A board with another crystal needs new values. `05a_buzzer` also assumes an 84 MHz timer clock.
- Another MCU: change `build_support/STM32F407IGHx_FLASH.ld` (1 MiB flash, 128 KiB SRAM, 64 KiB CCM), `startup_stm32f407xx.s` and `common.mk`. `20_standard_robot` keeps its own Makefile, startup file and linker script.
- Servo travel: `05b_servo_motor/Src/main.c` commands pulses of 500 and 2000 us on every channel. Set these to the safe range of your servo and linkage.
- New source files: add them to that demo's Makefile by hand, also after regenerating a CubeMX project. Source lists do not update themselves.
- FreeRTOS heap is `configTOTAL_HEAP_SIZE` in `Inc/FreeRTOSConfig.h`: 15360 bytes in 15 and 16, 24576 bytes in 17 to 20. Raise it if you add tasks.

## Worth reusing

- `build_support/`: GCC build kit for STM32F407 projects made in Keil. Needs ARM GCC and GNU Make; keep the folder next to the demos.
- `remote_control` code from `09a_remote_control_dma/`: remote receiver over USART3 with DMA. Needs the matching `bsp/boards/` files and CubeMX USART and DMA setup.
- BMI088 driver from `13_bmi088_spi/component/devices/`: `BMI088_init()` and `BMI088_read(gyro, accel, &temp)`. Needs SPI1 and the pin names in `Inc/main.h`.
- IST8310 driver from `11_ist8310_magnetometer/`: `ist8310_init()` and `ist8310_read_mag()`. Needs I2C3 and the reset and data-ready pins.
- `bsp_flash` from `10_flash_read_write/bsp/boards/`: erase, read and write helpers for on-chip flash. The demo sets up no peripheral except GPIO.
- `bsp_can` and `CAN_receive` from `14a_can_motor_control/`: CAN filter setup and motor commands. Needs CAN1 and CAN2 from CubeMX.

## Watch out

- `14a_can_motor_control/Src/main.c` sends fixed commands of 4000 (chassis) and 10000 (gimbal) as soon as it boots, with no remote or stop switch. Disconnect or secure motors first.
- `14b_pwm_snail_motor_control/Src/main.c`: if switch `s[0]` is up at boot, it calls `fric_on(2000)` until stick `ch[1]` passes 600 or the switch moves. `main.c` has no check for a lost remote signal.
- `09b_remote_control_uart_output/Src/main.c` prints wrong labels: `mouse.z` is passed but has no format field, so `press_l` shows `mouse.z`, `press_r` shows `press_l`, and `key` shows `press_r`. The real key value is never printed.
- `05b_servo_motor/Src/main.c` starts TIM1 channel 1 twice and never starts channel 4, although it sets a pulse for channel 4. Expect no servo signal there.
- `02_led_blink/Src/main.c`: `user_delay_us()` is an empty counting loop. The default `-O2` build may remove it, so do not trust its timing.
- `10_flash_read_write/Src/main.c` erases and rewrites flash sector 11 on every boot. Any data stored there is lost, and repeated resets wear the flash.
- `Error_Handler()` is empty in every `main.c` shown, so a failed peripheral setup goes unnoticed. The README also warns of a possible USB buffer overflow to fix before using the full robot.
- No repository license was found. ST file headers name BSD 3-Clause or SLA0044, depending on the demo. The three larger robot demos link `AHRS.lib`, a prebuilt library. The PDF tutorial is in Chinese.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
