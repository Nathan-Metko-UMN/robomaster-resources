# Code tour: SC5.5 supercapacitor controller: STM32G474 buck-boost firmware (PnX, RM2025)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware and board files for the PnX RM2025 supercapacitor controller, which limits chassis input power with a 100 kHz buck-boost stage. -->

Bare-metal C++ firmware for the PnX STM32G474 supercapacitor board. It drives a four-switch buck-boost stage at 100 kHz to hold chassis input power at a limit received over CAN. The control loop is complete, but CAN feedback and automatic shutdown are switched off in this version.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource) · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2025 · license: GPL-3.0 · commit `62a4753` of 2025-10-23 · [README notes](../repos/hkustgz-robomaster-pnx-rm25-sc5-5-opensource.md)

## How it runs

1. `Core/MAIN/main.cpp`: `main()` sets a 100 MHz clock from the 8 MHz HSE and configures TIM8, the LED, FDCAN1 and a 1 kHz SysTick. It then calls `buckBoostController.Init()`, which starts the ADC, HRTIM and TIM8. All later work runs in interrupts.
2. `Core/BSP/bsp_hrtim.c`: `bsp_hrtim_init()` sets HRTIM timer A (PA8, PA9) and timer C (PB12, PB13) to period `0x3E80` (100 kHz) with 35 ns dead time. The master timer period triggers ADC1.
3. `Core/BSP/bsp_adc.c`: ADC1 samples 5 channels, one per trigger, with 8x oversampling. DMA1 channel 1 fills a 5-value buffer and raises an interrupt after each full set.
4. `Core/Entity/Multimeter.cpp`: `Calu()` runs in that interrupt. It converts raw counts to volts and amps with per-board linear fits, low-pass filters them, and computes input, DC-DC input and capacitor power.
5. `Core/MAIN/main.cpp`: `HAL_FDCAN_RxFifo0Callback()` passes frames with ID `0xC5` to `SuperCapSetPacket::Receive()`: byte 0 `cap_state_set`, byte 1 `fly_extra_set`, bytes 2 to 5 float `power_limit_set` in W.
6. `Core/Controller/BuckBoostController/BuckBoostController.cpp`: the TIM8 interrupt calls `Update()` at 50 kHz. It stays off for 50000 calls (1 s), then runs `NoBatteryCheck()`, clamps the limit to 10 to 205 W and updates the state machine.
7. `BuckBoostStateInit.cpp`: for 500 updates it computes a PWM value matching the present capacitor voltage. It then enables the outputs and burst mode and changes to `BuckBoostStatePowerLimited`.
8. `BuckBoostStatePowerLimited.cpp`: a PID on input power moves `m_pwm_set`. A lower value means a higher capacitor voltage. Above 20.5 A for 10 updates in a row it changes to the current-limited state.
9. `BuckBoostStateCurrentLimited.cpp`: a PID holds capacitor power at 20 A times capacitor voltage. It returns to power limiting after 10 updates in a row with input above limit minus 1 W (charging) or below limit plus 1 W (discharging).
10. `BuckBoostController.cpp` clamps `m_pwm_set` to the 2.5 V and 25.08 V fits, to 40 counts per update, then to 16000 to 29500. `bsp_hrtim_set()` in `bsp_hrtim.c` splits it into `buck_duty` (timer A) and `boost_duty` (timer C).

## Read in this order

| File | What is there |
|---|---|
| README.md (top level) | Chinese write-up: control theory, schematic and PCB choices, HRTIM and ADC setup, debug mode and curve fitting, tests, assembly order, version history. |
| `Core/MAIN/main.cpp` | Start here. Clock setup, start order and most interrupt handlers. This and all `Core/` paths below are inside the code folder, which has a Chinese name. |
| `Core/Controller/BuckBoostController/BuckBoostController.cpp` | Main control update, clamps, fault checks, voltage-to-PWM fits, CAN packing and unpacking. |
| `Core/Controller/BuckBoostController/BuckBoostController.hpp` | CAN packet structs `SuperCapSetStruct` and `SuperCapFdbStruct`, and the controller class. |
| `Core/Controller/BuckBoostController/BuckBoostStateInit.cpp` | Start-up state: matches PWM to capacitor voltage, then enables the outputs. |
| `Core/Controller/BuckBoostController/BuckBoostStatePowerLimited.cpp` | Normal running state: input power PID and overcurrent detection. |
| `Core/Controller/BuckBoostController/BuckBoostStateCurrentLimited.cpp` | 20 A limiting state for charge and discharge. |
| `Core/Controller/StateMachine.hpp` | Template state machine. `State.hpp` beside it is the state interface. |
| `Core/Entity/Multimeter.cpp` | ADC calibration for each board, filters and power calculation. |
| `Core/BSP/bsp_hrtim.c` | PWM timers, dead time, buck/boost mode split, burst mode, output on and off. |
| `Core/BSP/bsp_adc.c` | ADC1 channel order, sampling times and DMA setup. |
| `Core/BSP/bsp_can.c` | FDCAN1 on PA11 and PA12, classic CAN at 1 Mbit/s. |
| `Core/BSP/bsp_20k_tim.c` | TIM8 control loop timer. It runs at 50 kHz despite the file name. |
| `Core/Util/Pid.cpp` | PID class with output and integral limits. |
| RM25_SC.ioc and MDK-ARM/ (code folder) | STM32CubeMX configuration and Keil MDK files. |
| Engineering files folder (Chinese name) | Schematic and PCB project (`.epro`), BOM, Gerber files, and pick-and-place file. |

## To run it on your robot

- Calibration, `Multimeter.cpp`: every board needs its own slope and offset for 2 voltages and 3 currents. Only the `V5_P` set is active. The older commented sets have slopes about 8 times larger, so they do not suit the present 8x oversampled readings.
- Voltage fits, `BuckBoostController.cpp`: refit the constants in `MinVoltageSetToPWMSet()` and `MaxVoltageSetToPWMSet()` if the power stage changes. `debug_flag = true` with `debug_pwm_set` gives a fixed PWM value for measuring.
- Capacitor bank, `BuckBoostController.cpp`: set `m_max_voltage_set` (25.08 V in `Init()`) and `m_min_voltage_set` (2.5 V), and check the fixed 16000 to 29500 PWM clamp against them.
- CAN link: the receive ID `0xC5` is in `main.cpp`. The feedback ID `0x00` is in the `SuperCapFdbPacket` constructor. Your chassis controller must send `power_limit_set` as a 4-byte float in W at bytes 2 to 5.
- Power range, `BuckBoostController.cpp`: the limit is clamped to 10 to 205 W, and the value before any CAN frame is 44 W.
- Current limit: trip level 20.5 A in `BuckBoostStatePowerLimited.cpp`, target 20 A in `BuckBoostStateCurrentLimited.cpp`. `m_max_current_set` (14 A) in the controller header is not used.
- Gains: power loop `kp` 0.52, `ki` 0.00006, `kd` 0.05, `maxOut` 40 in `BuckBoostStatePowerLimited.cpp`. Current loop `kp` 0.5, `kd` 0.001, `maxOut` 5 in `BuckBoostStateCurrentLimited.cpp`.
- Board changes: PWM pins and dead time (14 units of 2.5 ns) are in `bsp_hrtim.c`, ADC pins PA0 to PA3 and PB1 in `bsp_adc.c`, the LED on PC13 in `bsp_led.c`, and the 8 MHz clock source setup in `main.cpp`.

## Worth reusing

- `bsp_hrtim.c`: four-switch buck-boost PWM with mode split and burst mode. Needs an STM32G4 with HRTIM and the ST LL drivers.
- `StateMachine.hpp` and `State.hpp`: small template state machine with enter, execute and exit calls. No hardware dependency.
- `bsp_adc.c`: ADC1 scan triggered by HRTIM, with oversampling and DMA. Needs the ST LL drivers; fix the DMA address offset for your memory layout.
- `Pid.cpp` and `Pid.hpp`: position PID with integral and output limits. Needs `Math.hpp`, which includes `stm32g474xx.h`; swap that on other chips. Do not use `PID_DELTA` mode: it never updates the error.
- `math_first_order_filter.h`: header-only first-order low-pass filter. The update period is hard-coded in steps of 0.0005 s.
- Hardware files: schematic, PCB, BOM, Gerber and placement data for the board, usable apart from the firmware.

## Watch out

- Automatic shutdown is off. `debug_check_flag` is `true`, so `NoBatteryCheck()` only lights the LED on low voltage, reverse energy or `cap_state_set == 0`. The CAN off command does not stop the converter.
- If you set `debug_check_flag` to `false`, a trip disables the outputs, but only `BuckBoostStateInit` and debug mode call `bsp_hrtim_on()`. The state machine does not return to that state, so the outputs stay off until a reset.
- No CAN feedback is sent. The line that sets `supercap_fdb_packet.m_send_flag` is commented out. If you restore it, note that nothing clears the flag, so SysTick would send every 1 ms.
- `Update()` forces `m_pwm_set` to at least 16000. By the file's own fit that is about 21.6 V on the capacitors at 24 V input, below the 25.08 V setting, and `bsp_hrtim_set()` never reaches its other two modes.
- `Error_Handler()` disables interrupts and loops without turning off the PWM outputs, and a failed CAN read calls it. No watchdog or HRTIM fault input is set up. There is also no CAN timeout: the last power limit stays in force.
- `bsp_adc1_DMA_init()` adds `0x10018000` to the buffer address. This appears to need the controller object in CCM SRAM at `0x10000000`. With another linker layout, DMA writes to a wrong address.
- Time constants do not match the real rates. TIM8 runs at 50 kHz (20 us), but the energy sums use 0.00004 s. A full ADC set arrives every 50 us (5 triggers at 100 kHz), but the filters assume 0.0005 s. Recheck both before tuning.
- License is GPL-3.0. The October 2025 firmware is bench-tested only. The file list shows `SCG4.uvoptx` but no `SCG4.uvprojx`. `BuckBoostController.hpp` includes `bsp_HRTIM.h`, but the file is `bsp_hrtim.h`, so case-sensitive systems fail.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
