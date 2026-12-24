# Code tour: Wuyi University IMCA RM2025 supercapacitor controller firmware (STM32G474, FMAC loop)

<!-- source: https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware for a four-switch buck-boost supercapacitor board, with a 100 kHz FMAC current loop, 50 kHz power loop and CAN control. -->

Bare-metal firmware for an STM32G474 four-switch buck-boost board. It moves power between the 24 V bus and the supercapacitor bank to hold battery power at a limit received over CAN. The main version looks complete; the op-amp and DAC version described in the README is not in the source shown.

[Repository](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC) · IMCA (Wuyi University) · 2025 · license: GPL-3.0 · commit `1908d68` of 2026-04-01 · [README notes](../repos/wuhuzzk-rm2025-supercapcontroller-g4-fmac.md)

## How it runs

1. `Core/Src/main.c` sets up peripherals and two PIDs, calibrates five ADCs and starts them with DMA, starts the HRTIM counters, CAN and `TIM1`, sets the watchdog reload to 200, then loops on `Scheduler_run()`.
2. `Core/Src/hrtim.c` sets PWM to 100 kHz (period 54400). Master compare 4 triggers the ADCs: capacitor current every cycle, battery and chassis current every 2nd, bus and capacitor voltage every 8th.
3. `Core/MyCore/scheduler.c`: `Start_task()` (1 ms) needs 5 checks with the bus between 20 and 28 V, starts the converter, holds a 0.10 A target for a self-test, then sets `PID_State` to 1 and `state_core` to `0xA1`.
4. `Core/IMCALib/CanBusTask.c`: frame `0x107` brings buffer mode, power limit, buffer energy, a command and a byte sum. Frame `0x108` returns capacitor voltage x10, capacitor, chassis and battery power, and a state code.
5. `Core/MyCore/Control_buck_boost.c`: `PowerlimitUpdata()` (100 ms) turns the CAN limit into `Power_Limit`. It corrects for buffer energy around 60 J and tapers charging over the last 1.5 V before the full voltage.
6. Power loop, 50 kHz `TIM1` interrupt (`scheduler.c`, `Control_buck_boost.c`): convert ADC values, run `Danger_tag()`, then `Power_Loop_Pid()` sets `cap_I_arm` = (limit - chassis power + PID) / capacitor voltage, clamped to -24..16 A.
7. Current loop, 100 kHz ADC5 callback (`scheduler.c`): `I_Loop_Fmac()` in `Control_buck_boost.c` divides the current error by 32 and `Fmac_write_data()` in `Fmac_user.c` feeds it to the FMAC hardware filter.
8. `Core/MyCore/Fmac_user.c`: the FMAC output callback maps the result to 0..27 V, divides by bus voltage and calls `Duty_calcuate_V3_Q15()` in `Control_buck_boost.c`, which writes master compares 1 to 3 for both half bridges.
9. `Cap_V_Limit()` (1 ms, `scheduler.c`) lowers the full voltage by 2.3 V while the chassis draws or returns high power, to leave room for braking energy. It then raises it again in 0.1 V steps.
10. Faults: `Danger_tag()` in `Control_buck_boost.c` calls `DC_DC_stop()`; `Start_task()` then restarts. In `scheduler.c`, `average1S()`, `UVLO()` and `Stop_cnt_task()` (over 2 stops in 500 ms) stop `wdg_flash` so the watchdog resets the chip.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/README.md) | Chinese design notes: part choices, gate driver failures, loop layout, tuning method |
| [`Core/MyCore/Control_buck_boost.h`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/Control_buck_boost.h) | Main data structs `cap_data` and `sample_FloatData`, plus the lists of CAN state codes and command codes |
| [`Core/MyCore/Control_buck_boost.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/Control_buck_boost.c) | ADC scaling, duty calculation, power loop, power limit logic, start, stop and fault checks |
| [`Core/MyCore/scheduler.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/scheduler.c) | Task table, start-up sequence, watchdog logic, and the timer and ADC callbacks that run both loops |
| [`Core/MyCore/Fmac_user.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/Fmac_user.c) | FMAC filter setup, input write, and the output callback that updates the PWM |
| [`Core/MyCore/Fmac_user.h`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/Fmac_user.h) | Filter coefficients `fmac_B0` to `fmac_A2`, `post_shift` and FMAC buffer sizes |
| [`Core/IMCALib/CanBusTask.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/IMCALib/CanBusTask.c) | CAN filter, receive parsing, command handling and the status frame |
| [`Core/IMCALib/CanBusTask.h`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/IMCALib/CanBusTask.h) | CAN IDs: `0x107` receive, `0x108` send |
| [`Core/IMCALib/Pid.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/IMCALib/Pid.c) | Incremental PID with separate upper and lower limits, and clamp helpers |
| [`Core/Src/main.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/Src/main.c) | Start-up order, PID gains, and the two commented lines that disable auto-start |
| [`Core/Src/hrtim.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/Src/hrtim.c) | PWM period, dead time, ADC triggers and output pins PA8 to PA11 |
| [`Core/Src/adc.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/Src/adc.c) | ADC1 to ADC5 setup with oversampling (the middle of this file was not shown) |
| [`Core/MyCore/uart_data_handle.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/uart_data_handle.c) | Text commands on `USART3`, such as `BT+Stop=*` and `BT+limit=45*`, and the debug data senders |
| [`Core/MyCore/Anotc.c`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Core/MyCore/Anotc.c) | Debug frames with checksums for the Anotc PC program, sent through a FIFO on `USART1` at 15 Mbit/s |
| [`Matlab-Tool/C2nd.m`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/1908d68ed5500c1513111b13af4cce7488d30a84/Matlab-Tool/C2nd.m) | Turns a 2-pole 2-zero z-domain filter into the Q1.15 `#define` lines for `Fmac_user.h` |
| [`Hardware/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/1908d68ed5500c1513111b13af4cce7488d30a84/Hardware) | One `.eprj` board design file with a partly Chinese name (contents not shown) |

## To run it on your robot

- CAN IDs are `CAN1_CAP_RECEIVE_ID` (`0x107`) and `CAN1_CAP_SEND_ID` (`0x108`) in `Core/IMCALib/CanBusTask.h`. The bus is classic CAN at 1 Mbit/s on PB8 and PB9, set in `Core/Src/fdcan.c`.
- Your main controller must send byte 0 mode, 1 limit in W, 2 buffer energy in J, 3 command, 4 parameter, 7 sum of bytes 0 to 6. `CanBusTask.c` raises limits below 15 W to 15 and replaces limits above 130 W with 45.
- Use buffer modes 1 (conservative), 2 (balanced, default) or 3 (aggressive), as handled in `PowerlimitUpdata()`. The mode list in the `CanBusTask.c` comment is different and does not match the code.
- Current scaling in `Control_buck_boost.c` assumes gain 20 and shunts of 10 mOhm (battery), 5 mOhm (chassis) and 2 mOhm (capacitor). Battery and chassis also have fixed gain and offset corrections: recalibrate them for each board.
- Capacitor bank: full voltage defaults to 23.5 V in `Cap_full_voltage_value` and `Cap_full_voltage_Dset` (`Control_buck_boost.c`). CAN command `0xD4` with value `0x02` raises it to 25.6 V for a 25.8 V bank.
- To retune for another inductor, bank or PWM frequency, set `Uart_Enfor` to 2 in `scheduler.c` to log current, design a filter in Matlab, run `C2nd.m` and paste its output into `Fmac_user.h`. The 32 A error and 13.5 V output scales are fixed in C.
- The PWM period 54400 is set for the master and both timers in `Core/Src/hrtim.c` (also as `0xd480`) and as `Period_M` in `Control_buck_boost.c`. Dead time is 30 counts, about 22 ns, in `hrtim.c`. Check it against your MOSFETs and gate drivers.
- Power PID gains (0.05, 0.00055, 0) and the +/-15 W output limit are in `Core/Src/main.c`. The 20 to 28 V start window is in `Start_task()` in `scheduler.c`. Current limits are in `Power_Loop_Pid()`.

## Worth reusing

- `Fmac_user.c`, `Fmac_user.h` and `C2nd.m`: a digital filter current loop on the STM32G4 FMAC. Needs the ST HAL and an FMAC read DMA channel; the output callback is tied to this board's duty code.
- `Duty_calcuate_V3_Q15()` and `HrtimerAB_UpdataForDuty_Q15()` in `Control_buck_boost.c`: center-aligned four-switch duty in integer math. Needs the output setup in `hrtim.c`.
- The CAN protocol in `CanBusTask.c` and the code lists in `Control_buck_boost.h`: a ready 8-byte command and status format for a supercapacitor board.
- `scheduler.c` functions `Scheduler_run()`, `Scheduler_stop()`, `Scheduler_continue()` and `Scheduler_set_RateTime()`: a small task table that only needs `HAL_GetTick()`.
- `Core/MyCore/FIFO.c` and `FIFO.h`: a general byte and element FIFO under the MIT license. It locks by disabling interrupts, and unlocking always enables them again.

## Watch out

- Two trips in `Danger_tag()` cannot fire with this scaling: bus overvoltage is set above 36 V but the reading tops out near 33.3 V, and battery overcurrent is set above 16 A but the sensor range is 8.25 A.
- There is no capacitor overvoltage trip. Tapering limits battery power only, and never below 2 W. `Error_Handler()` in `main.c` does not turn off the PWM outputs; it relies on the watchdog.
- The current loop self-test cannot fail. In `I_loop_test_run()` the test `DCDC_start_step >= 6 || DCDC_start_step < 10` is always true, so the check of `i_loop_cnt` is never reached.
- Do not use CAN command `0xD1` as is. It stores 0 to 100 in `Power_buffer_percent`, which the code uses as a fraction (default 0.966), so the limit can jump to the CAN limit plus 20 W. `BT+bufferper` drops decimals.
- In `CanBusTask.c`, buffer mode, power limit and buffer energy are stored before the sum check. A corrupt frame can still change the power limit; only commands are blocked.
- Clamp calls cast 8-bit and 16-bit variables to 32-bit pointers (`cmd_val`, `cap_Volt_temp`, `hot_t`), so they read and may write neighboring memory. Fix this in `CanBusTask.c` and `PowerlimitUpdata()`.
- The converter starts by itself at power-up. With a debugger attached, `Start_task()` stops it until a power cycle. If it is not running normally for about 10 s, `average1S()` lets the watchdog reset the chip.
- License is GPL-3.0. Some includes, such as `fmac_user.h`, do not match file name case and fail on Linux. The file list has no Keil `.uvprojx`, only an EIDE project (`MDK-ARM/.eide/eide.json`) and the CubeMX `.ioc`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
