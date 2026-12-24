# Code tour: Swerve-drive infantry firmware for four boards, South China Tiger (SCUT), RM2021

<!-- source: https://github.com/scutrobotlab/RM2010_AGVinfantry -->
<!-- section: embedded/robot-code -->
<!-- about: Code tour of the RM2021 swerve infantry firmware from South China Tiger: gimbal, wheel and power, steering, and servo boards, with CAN IDs, tasks, gains and porting notes. -->

Four Keil projects run one swerve infantry: gimbal, wheel and power, and steering boards on STM32F4 with FreeRTOS, plus an STM32F1 servo board. It looks like finished match code with leftover test parts. This tour saw 52 of 200 text files; swerve, power, gimbal and shooter classes were not among them.

[Repository](https://github.com/scutrobotlab/RM2010_AGVinfantry) · SouthChinaTiger (South China University of Technology) · 2021 · license: Apache-2.0 · commit `ee299b0` of 2021-08-25 · [README notes](../repos/scutrobotlab-rm2010-agvinfantry.md)

## How it runs

1. Start-up: each STM32F4 `Core/Src/main.c` sets up peripherals, calls `System_Resource_Init()`, then starts FreeRTOS. `StartDefaultTask` calls `System_Tasks_Init()` and ends itself. The source of both `System_` functions was not shown.
2. Operator input: `21AGVinfantryGimbal/USP/Application/Service_Communication.cpp` queues DR16 remote data from USART2. `CheakState()` in `Infantry_Funtion.cpp` turns switches, keys and mouse into modes in the global `Infantry`.
3. Gimbal targets: `DataUpdate()` in `Infantry_Funtion.cpp` fills `x_pitchYaw`, `y_pitchYaw` and the drive inputs. With S1 in the middle, holding right mouse selects vision mode `MINI_PC_P`, which checks `PackFromVisionUnion`.
4. Gimbal feedback: `Service_Communication.cpp` in the gimbal project updates `FriMotor[0..2]` and `pitchyawMotor[0..1]` from CAN. Gains come from `Infantry_Config.cpp`.
5. Gimbal to chassis: the README says the gimbal sends target speed and state flags down. `21AGVinfantryChassis/USP/Application/Service_Communication.cpp` takes them on CAN1 as 0x111 (`writeMovingTarget`) and 0x101 (`writeResetMessage`).
6. Wheels: `Device_AGVcontrol` in `21AGVinfantryChassis/USP/Application/Service_Devices.cpp` waits 2000 ms, then calls `auto_infantry.AGVControl()` every 1 ms. Wheel feedback arrives on CAN2 in `Wheel[0..3]`.
7. Power: `Device_Sensors` in the same `Service_Devices.cpp` runs every 10 ms. It updates `SourceManage` from `ADCReadBuff`, takes allowed charge power from `PowerCtrl`, and sets supercapacitor charging through DAC channel 1.
8. Referee system: `Recv_Referee` in the chassis `Service_Devices.cpp` unpacks data; `Device_Referee_UI` draws the operator UI. Power limit, barrel heat and muzzle speed reach the gimbal on CAN2 as 0x221 and 0x220.
9. Steering: per the README, the wheel board sends target speed to `21AGVInfantryCan`, which takes it on CAN1 as 0x112 (reset: 0x102). `Device_Control` in its `Service_Devices.cpp` runs `AGVControl()` every 1 ms for four steering motors.
10. Servos: `AGV_alive()` in `21AGVinfantryrescue/Core/Src/main.c` starts after 2 s and loops forever. It pulses four servo outputs in turn for 55 ms each, then waits about 1.6 s. The README says this holds the servos upright.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/README.md) | Chinese README: which project goes on which board, and what each does. Its diagrams were not visible here. |
| [`21AGVinfantryGimbal/USP/Application/Infantry_Config.h`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryGimbal/USP/Application/Infantry_Config.h) | `S_Infantry`: mode flags and input values on the gimbal board. Read this first. |
| [`21AGVinfantryGimbal/USP/Application/Infantry_Funtion.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryGimbal/USP/Application/Infantry_Funtion.cpp) | Operator controls: switch, key and mouse mapping, vision fire logic, quick turn. |
| [`21AGVinfantryGimbal/USP/Application/Infantry_Config.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryGimbal/USP/Application/Infantry_Config.cpp) | PID gains for friction wheels, feeder wheel, pitch, yaw and the `Chassis` object, plus start-up modes. |
| [`21AGVinfantryGimbal/USP/Application/Service_Communication.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryGimbal/USP/Application/Service_Communication.cpp) | Gimbal CAN filters, motor IDs, data from the chassis board, DR16 input. |
| [`21AGVinfantryChassis/USP/Application/Service_Devices.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryChassis/USP/Application/Service_Devices.cpp) | Chassis tasks: wheel control, power and supercapacitor, referee system, operator UI. |
| [`21AGVinfantryChassis/USP/Application/Service_Communication.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryChassis/USP/Application/Service_Communication.cpp) | Wheel motor IDs on CAN2 and messages from the gimbal on CAN1. |
| [`21AGVInfantryCan/USP/Application/Service_Devices.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVInfantryCan/USP/Application/Service_Devices.cpp) | Steering task and the two-loop PID gains for four steering motors. |
| [`21AGVInfantryCan/USP/Application/Service_Communication.cpp`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVInfantryCan/USP/Application/Service_Communication.cpp) | Steering motor IDs on CAN2 and target messages on CAN1. |
| [`21AGVInfantryCan/USP/Moudle/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVInfantryCan/USP/Moudle) | Six robot-specific files (folder name is misspelled in the repository). Contents not shown; look here for `Chassis_AGV` and the steering angles. |
| [`21AGVinfantryrescue/Core/Src/main.c`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryrescue/Core/Src/main.c) | Servo board logic: four pulse values and `AGV_alive()`. |
| [`21AGVinfantryGimbal/SRML/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryGimbal/SRML) | The lab's shared library. The README names this copy as the one to paste into the other projects if they fail to compile. |
| [`21AGVinfantryChassis/SRML/Drivers/Components/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryChassis/SRML/Drivers/Components) | Peripheral drivers such as `drv_can.c`, `drv_flash.c` and `drv_i2c.c`, with usage notes in the headers. |
| [`21AGVinfantryChassis/USP/srml_config.h`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/ee299b0c1a2dc09302a69494d4cf8109104db325/21AGVinfantryChassis/USP/srml_config.h) | Switches that turn library modules on or off. Each STM32F4 project has its own copy. |

## To run it on your robot

- Clock: all three STM32F4 projects assume a 25 MHz crystal (`PLLM = 25`, `PLLN = 336`, for 168 MHz). If your board differs, change `SystemClock_Config()` in each `Core/Src/main.c`, or CAN and UART timing will be wrong.
- Steering angles: the README warns that the team's two chassis have different steering angles. Edit them in `21AGVInfantryCan`, following the code comments. The file holding them was not shown; start with `Chassis_AGV` and `USP/Moudle/`.
- Gimbal motor IDs, gimbal `Service_Communication.cpp`: CAN1 has feeder wheel 0x201 (C610), friction wheels 0x202 and 0x203 (C620), pitch GM6020 0x205. CAN2 has yaw GM6020 0x206.
- Chassis motor IDs: wheels are 0x201 to 0x204 on CAN2 of the chassis board; steering motors are 0x205 to 0x208 on CAN2 of the Can board. Change both the filters and the `switch` cases in each `Service_Communication.cpp`.
- Board messages: 0x111 and 0x101 to the chassis board, 0x112 and 0x102 to the Can board, 0x221 and 0x220 to the gimbal. Keep these IDs and byte layouts the same on both ends.
- Gains: retune `Shoot_Init()` and `Pitch_Yaw_Init()` in the gimbal `Infantry_Config.cpp`, including the start-up target `Pitch_Yaw.pitchAngle.Target = 8769`. Steering gains are in `Device_Control` in the Can board `Service_Devices.cpp`.
- Power hardware: the chassis `Core/Src/main.c` sets up ADC1 channels 0, 1, 2, 3, 5, 6 and 7 with DMA, and DAC channel 1 for charging. Match these to your current sensing and supercapacitor board.
- Servos: set `pwm_alive_1` to `pwm_alive_4` (1040, 900, 960, 1050) in `21AGVinfantryrescue/Core/Src/main.c`. The comment says these values are for the swerve chassis with suspension.

## Worth reusing

- `drv_can.c` and `drv_can.h`: CAN start, filter setup and send functions with one receive callback per bus. Need only STM32 HAL.
- `drv_i2c.c` and `drv_i2c.h`: software I2C on two pins of one GPIO port, with register read and write helpers. Need STM32 HAL; timing is a tuned busy loop. It writes `MODER`, which STM32F1 lacks.
- `Device_Referee_UI` in the chassis `Service_Devices.cpp`: example operator UI with supercapacitor level, spinning, auto-aim and radar station hints. Needs SRML `referee_Classdef` and the robot's state flags.
- `logicJudge()` in `Infantry_Funtion.cpp`: small key toggle that flips a state once per press. No dependencies.
- Queue-based CAN send tasks `Task_CAN1Transmit` and `Task_CAN2Transmit` in `Service_Communication.cpp`. Need FreeRTOS, `drv_can` and the `COB_TypeDef` queues.

## Watch out

- The CAN send tasks loop without a delay while all mailboxes are full, at `PrioritySuperHigh`. A disconnected bus could starve lower-priority tasks.
- The gimbal watchdog is off: `MX_IWDG_Init()` is commented out in `21AGVinfantryGimbal/Core/Src/main.c`. No handling for a lost remote signal appears in the files shown.
- With S1 down, moving S2 up toggles firing and it stays on after S2 returns to the middle. This code does not check that the friction wheels are running. S2 down toggles the friction wheels.
- Vision codes are bare numbers in `Infantry_Funtion.cpp`: `flag == 37` leaves aiming to the mouse, `shootMode == 76` permits firing. With `Infantry.mode == 1`, left mouse fires without vision permission.
- `flash_erase_address()` in `drv_flash.c` describes `len` as a word count but uses it as the number of sectors. Its own example asks to erase 3 sectors starting at sector 11, the last one listed.
- The Can board `main.c` writes PB0 and PC0 to PC4, but its `MX_GPIO_Init()` sets up only PB6 and PB7. Check whether those pins are configured elsewhere before relying on them.
- Names mislead: the repository says RM2010 but the projects are for 2021, and the README says STM32F407 while the index lists STM32F405. Check the chip setting in each Keil project.
- The repository is listed as Apache-2.0, but SRML headers say all rights reserved and the STM32F4 `main.c` files carry ST's SLA0044 terms. Check these notices before redistributing.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
