# Code tour: RM2024 supercapacitor controller firmware and boards, ENTERPRIZE (HKUST), 2024

<!-- source: https://github.com/hkustenterprize/RM2024-SuperCapacitorController -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32F334 firmware and KiCad boards for a CAN-controlled supercapacitor DC-DC converter, with per-board calibration, by ENTERPRIZE (HKUST), season 2024. -->

Bare-metal C++ firmware for an STM32F334R8 that runs a two-half-bridge DC-DC converter between the robot's power bus (A side) and a supercapacitor bank (B side), commanded over CAN. KiCad files for a control board and a power board are included. It looks like finished, tuned firmware with some test code left in.

[Repository](https://github.com/hkustenterprize/RM2024-SuperCapacitorController) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2024 · license: GPL-3.0 · commit `788cea1` of 2026-10-02 · [README notes](../repos/hkustenterprize-rm2024-supercapacitorcontroller.md)

## How it runs

1. `Core/Src/main.c`: sets the clocks, runs the CubeMX `MX_*_Init()` calls (GPIO, DMA, CAN, HRTIM1, ADC1/2, USART2, TIM1/2/16), then calls `systemStart()`. There is no RTOS.
2. `Core/Src/SuperCap.cpp`: `SuperCap::init()` starts the buzzer, compares the ID in the flash option bytes with `HARDWARE_ID`, then starts CAN, `PowerManager::init()` and the watchdog. `loop()` only reloads the watchdog.
3. `Core/Src/hrtim.c`: HRTIM1 timers A and B drive the MOSFETs on PA8 to PA11, half a period apart. Period is 16000 counts, about 288 kHz at a 72 MHz system clock. Compare 2 of each timer triggers one ADC.
4. `Core/Src/adc.c`: ADC1 reads A-side current, referee current and A-side voltage. ADC2 reads capacitor current, B-side voltage and the thermal sensor. DMA fills circular buffers with 8 samples per channel.
5. `Core/Src/PowerManager.cpp`: `HRTIM1_Master_IRQHandler` runs every 8 PWM periods (about 36 kHz). It sums the ADC buffers, calls `updateAndCalibrate()`, `handleShortCircuit()`, then `updateVIP()` for the control step.
6. `Core/Src/PowerManager.cpp`: `updateAndCalibrate()` applies gain and bias from `Core/Inc/calibration.hpp`, filters currents with alpha 0.5, and computes chassis current as referee current minus A-side current.
7. `Core/Src/PowerManager.cpp`: incremental PIDs exist for B-side voltage, A-side current, referee power and referee energy. The body of `updateVIP()` was in a part of the file not shown, so how they are chained was not checked.
8. `Core/Src/Communication.cpp`: `CAN_RX0_IRQHandler` takes ID `0x061`: enable and restart bits, referee power limit (clamped 30 to 250) and energy buffer (clamped 0 to 300), then calls `PowerManager::updateEnergy()`.
9. `Core/Src/PowerManager.cpp`: `TIM2_IRQHandler` runs at 1 kHz and calls `updateStatus()`, `ErrorChecker::handleErrorState()` and `Communication::feedbackPowerData()`.
10. `Core/Src/Communication.cpp`: `feedbackPowerData()` sends ID `0x051`: error byte (bit 7 set when output is off), chassis power as a float, chassis power limit, and capacitor energy scaled 0 to 255.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/readme.md) | File list, build command and KiCanvas links to the schematics and PCBs. In Chinese. The hardware connection section is empty. |
| [`Core/Inc/Config.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Inc/Config.hpp) | Main limits: 28.8 V capacitor maximum, 22.5 A `I_LIMIT`, short-circuit and low-battery thresholds, ADC sample counts. |
| [`Core/Src/SuperCap.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/SuperCap.cpp) | Start-up order, board ID check, watchdog setup, idle loop. |
| [`Core/Inc/PowerManager.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Inc/PowerManager.hpp) | Error bit definitions and the shared structs `ProcessedData`, `ControlData` and `Status`. Notes the current sign conventions. |
| [`Core/Src/PowerManager.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/PowerManager.cpp) | The core: sampling, error checks, PID gains, control loop, test code and the two main interrupts. The middle of this file was not available for this tour. |
| [`Core/Src/Communication.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/Communication.cpp) | CAN frame layouts, filter, receive interrupt and register-level transmit. |
| [`Core/Src/IncrementalPID.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/IncrementalPID.cpp) | Incremental PID with separate proportional gains on target and measurement. |
| [`Core/Inc/calibration.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Inc/calibration.hpp) | Per-board gain and bias tables selected by `HARDWARE_ID`, plus the `CALIBRATION_MODE` switch. |
| [`Calibration/cal.xlsx`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Calibration/cal.xlsx) | Spreadsheet for calculating calibration values. Contents not checked. |
| [`Core/Src/hrtim.c`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/hrtim.c) | PWM period, dead time, phase shift and ADC trigger setup. |
| [`Core/Src/adc.c`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Src/adc.c) | ADC channel order, sampling time and DMA. |
| [`Core/Inc/Buzzer.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Core/Inc/Buzzer.hpp) | Tone functions on TIM1 channel 2N (PB0). |
| [`RM2024-SuperCap-F3-V0.2.ioc`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/RM2024-SuperCap-F3-V0.2.ioc) | STM32CubeMX project for pins and peripherals. |
| [`Makefile`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/788cea19e0d23143bde9135edfee34ae0c167976/Makefile) | GCC build, includes `SuperCap-F3.mk`. Output is `RM2024-SuperCap-F3-V1R.elf`. |
| [`hardware/SuperCap2024_Control_V1.1R_F3_ISOPWR/`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/tree/788cea19e0d23143bde9135edfee34ae0c167976/hardware/SuperCap2024_Control_V1.1R_F3_ISOPWR) | KiCad project for the control board, with `bom.csv`. |
| [`hardware/SuperCap2024_Power_V1.2R/`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/tree/788cea19e0d23143bde9135edfee34ae0c167976/hardware/SuperCap2024_Power_V1.2R) | KiCad project for the power board. No BOM file is listed. |

## To run it on your robot

- Add a `HARDWARE_ID` block with measured gains and biases for each board in `Core/Inc/calibration.hpp`, then build with `make -j HARDWARE_ID=xxx`. Existing IDs are 101, 102 and 201 to 205.
- Check current signs in `Core/Inc/calibration.hpp`. Referee and A-side gains are negative for boards 101 and 102 but positive for 201 to 205. Positive must mean referee system to A side, and A side to B side.
- Set `MAX_CAP_VOLTAGE` (28.8 V), `I_LIMIT` (22.5 A) and `LOW_BATTERY_VOLTAGE` (20.92 V) in `Core/Inc/Config.hpp` to suit your capacitor bank, power stage and battery.
- Make the robot's main controller send CAN ID `0x061` with 8 bytes and read `0x051`, using the packed structs in `Core/Src/Communication.cpp`. `Core/Src/can.c` sets 1 Mbit/s at a 72 MHz system clock.
- Retune `pidVoltageB`, `pidCurrentA`, `pidPowerReferee` and `pidEnergyReferee` in `Core/Src/PowerManager.cpp` if the inductors, capacitors or PWM frequency change.
- For another STM32, such as the G474 the README suggests, redo HRTIM and ADC setup by hand. `Core/Src/Communication.cpp` also writes bxCAN registers directly, so it needs a rewrite for a chip with FDCAN.
- For a different power stage, review the PWM period (16000) and dead time (60 counts) in `Core/Src/hrtim.c`. A new period also changes the 8000 phase shift, the 8000-128 ADC trigger and `HRTIM_PERIOD` in `Core/Inc/Config.hpp`.

## Worth reusing

- `Core/Src/IncrementalPID.cpp` and its header: small PID class. Needs only `configASSERT` from `Config.hpp`. Check the derivative sign first.
- `RxData` and `TxData` in `Core/Src/Communication.cpp`: a compact 8-byte CAN protocol between main controller and supercapacitor board.
- HRTIM and ADC setup in `Core/Src/hrtim.c` and `Core/Src/adc.c`: phase-shifted half-bridges with PWM-triggered sampling. STM32F334 only.
- `Core/Inc/Buzzer.hpp` and `Core/Src/Buzzer.cpp`: tones with a set duration that stop by interrupt. Need a timer with a repetition counter and a 50 kHz tick.
- The option-byte board ID check in `Core/Src/SuperCap.cpp`: stops firmware with the wrong calibration from running. Uses the STM32F3 HAL flash functions.
- The two KiCad projects under `hardware/`, as a reference for a separate control board and power board.

## Watch out

- If the stored board ID differs from `HARDWARE_ID`, the firmware buzzes and halts. First run a build with `CALIBRATION_MODE` defined to write the ID, then turn it off, because it also compiles out the check in `handleShortCircuit()`.
- The ID is stored as one byte. The template ID -1 is compared as a 32-bit value, so a build with it should never pass the check. Use an ID from 0 to 255.
- HRTIM fault inputs are off in `Core/Src/hrtim.c`, so the firmware's short-circuit check relies on the control interrupt. It trips only when a side is below 4.0 V and above 15.5 A.
- `IGNORE_CAPACITOR_ERROR` is defined by default in `Core/Inc/calibration.hpp`. The code that uses it was not in the part of the source read for this tour.
- The CAN handler sets `enableOutput` true only when `enableDCDC` goes from 0 to 1, and its stored last value starts as true, so send 0 first. A power limit above 250 or repeated short circuits set it false. Code not shown may also change it.
- In `IncrementalPID::update()` the derivative term is added, while derivative on measurement is normally subtracted. The shipped gains were tuned with this sign, so do not copy them into another PID.
- Code includes `Calibration.hpp` but the file is `calibration.hpp`, so a build on Linux fails until one is renamed. The README also lists `CMakeLists.txt`, which is absent.
- The README says `STM32F334R8Tx_SuperCap_FLASH.ld` is the linker script in use, but `Makefile` sets `STM32F334R8Tx_FLASH.ld`. Check `SuperCap-F3.mk` and the placement of the `.BUFFER` section before flashing.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
