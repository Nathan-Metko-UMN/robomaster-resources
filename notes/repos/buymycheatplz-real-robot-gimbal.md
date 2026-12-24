# Real_Robot_Gimbal: two-axis gimbal and shooter firmware for STM32F405

<!-- source: https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F405 FreeRTOS firmware for a GM6020 and DM4310 gimbal with M3508 friction wheels and an M2006 feeder wheel, including tuning notes and logs. -->

STM32F405 firmware that runs a two-axis gimbal, two friction wheels and a feeder wheel from a D-BUS remote. Each stick push moves pitch or yaw by one 30-degree step. Gimbal gains can be tuned live over UART. It has been tuned on a real mechanism, with logs included. Robot type, team and season are not stated.

[Repository](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal) · C · license: not stated · last change 2026-09-13

## What you need

- STM32F405RGTx main controller
- GM6020 for pitch (CAN1, ID 2)
- DM4310, current-control version, for yaw (CAN2, ID 1)
- 2x M3508 with C620 ESC for friction wheels (CAN1, IDs 2 and 3)
- M2006 with C610 ESC for the feeder wheel (CAN2, ID 5, 1:36 gearbox)
- BMI088 IMU on SPI1 with data-ready interrupts
- DJI DR16 receiver and DT7 remote on USART2
- Keil MDK and STM32CubeMX (versions not stated); STM32 HAL, FreeRTOS with CMSIS-RTOS2
- VOFA serial plotter on UART4 at 115200 baud

## Build and run

1. Open `Real_Robot_Gimbal.ioc` in STM32CubeMX and check that the chip is STM32F405RGTx. Avoid reassigning the existing DMA streams and interrupt pins.
2. Open `MDK-ARM/Real_Robot_Gimbal.uvprojx` in Keil MDK to build. SWD is on PA13 and PA14.
3. In `Tasks/Inc/config.h`, confirm motor directions, IMU mounting axes, PID gains and output limits.
4. For the first test, suspend the mechanism or remove the load, and temporarily set KI, KD and gravity feedforward to 0.
5. Check that encoder feedback and target move in the same direction, then raise KP, KI and KD gradually.
6. Put remote switches S1 and S2 in position 1 (stop) before connecting the remote.
7. Connect VOFA to UART4 (PC10 TX, PC11 RX) and compare target and actual angles.
8. Tune live with newline-terminated commands such as `PITCH_KP_SPD=80`. Values are lost on reset, so copy good ones into `config.h`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/blob/main/README.md) | Tuning history, wiring and pin tables, task list, safety behavior (Chinese) |
| `Tasks/Inc/config.h` | All robot-specific settings: gains, limits, directions, IMU axes, debug switches |
| `Tasks/Src/pid_calc.c` | Pitch and yaw control loops |
| `Tasks/Src/launch.c` | Friction wheel and feeder wheel control |
| `Tasks/Src/data_process.c` | Attitude estimation, remote input and tuning command handling |
| `Tasks/Src/vofa.c` | Eight-channel plot output and UART4 command reception |
| `Tasks/README.md` | Full plot channel map, command list and debug macros |
| [`Hardware_Drivers/`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/tree/main/Hardware_Drivers) | CAN motor, D-BUS and BMI088 drivers, with their own README |
| [`Real_Robot_Gimbal.ioc`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/blob/main/Real_Robot_Gimbal.ioc) | STM32CubeMX pin and peripheral configuration |
| [`3508.csv`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/blob/main/3508.csv) | Friction wheel step data used to identify the motor model |
| [`pitch.csv`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/blob/main/pitch.csv) | Pitch data showing the oscillation and step overshoot |
| [`identify_fliter.mat`](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal/blob/main/identify_fliter.mat) | MATLAB identification data; a matching `.mldatx` file is beside it |

## Good to know

- Pitch shook at about 3.3 to 3.6 Hz whatever the gains. The author blames a startup boost that forced small commands to +/-8000 output; it was removed and the speed-loop integral separation cut from 70 to 5.
- KD multiplies the error change per 1 ms tick and is not divided by dt. Gains from a controller that uses a per-second derivative must be multiplied by about 1000.
- Friction wheels: the old gains took 210 ms for a 0 to 6000 rpm step with 5.4% overshoot. The README lists about 130 to 145 ms now; its worst-case simulation gives 136 ms to within 1%.
- Feeder wheel: a single shot turns 40 degrees in 85 to 130 ms, down from 275 to 320 ms. Continuous fire runs at about 20 Hz using a phase-locked angle loop.
- Pitch may still need work: logged steps to -30 and back to 0 degrees peaked near -43.8 and +24.8 degrees. The README gives no later pitch step result.
- DM4310 command slots are little-endian, unlike DJI motors. Sending 20 in the wrong byte order was read as 5120 and caused violent oscillation. Current commands are now limited to +/-20.
- For another robot, redo motor signs, IMU axes, pitch limits (now -139 to -64 degrees IMU pitch), the gravity curve and all gains. The code names the physical pitch axis `Roll`. The README warns against full-power loaded tests with the defaults.
- Outputs stop on remote loss or failsafe. Motors count as offline after 10 ms without CAN feedback, and 3 failed CAN sends or bus-off latch zero output until 10 zero frames succeed.
- No license is stated. The README describes no auto-aim, referee system link, barrel heat limiting or chassis control, and gives no flashing steps beyond the SWD pins.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
