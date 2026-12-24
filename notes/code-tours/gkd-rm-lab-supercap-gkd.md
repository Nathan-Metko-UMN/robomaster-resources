# Code tour: SuperCap_GKD: supercapacitor controller firmware and KiCad boards, GKD, RM2025

<!-- source: https://github.com/GKD-RM-Lab/SuperCap_GKD -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32F334 firmware and KiCad boards for a CAN-controlled supercapacitor module, based on HKUST's design, with per-board calibration and a bring-up guide. -->

C++ firmware for an STM32F334R8 that runs a bidirectional DC-DC converter between the 24 V chassis bus (A side) and a supercapacitor bank (B side). It is based on HKUST's open design. Control, fault handling and CAN are present, and the README says the design has been verified.

[Repository](https://github.com/GKD-RM-Lab/SuperCap_GKD) · GKD (Southwest University) · 2025 · license: GPL-3.0 · commit `20c0525` of 2025-03-24 · [README notes](../repos/gkd-rm-lab-supercap-gkd.md)

## How it runs

1. `Core/Src/main.c` sets up the clocks, GPIO, DMA, CAN, HRTIM, both ADCs, USART2 and TIM1/2/16, then calls `systemStart()`, which never returns.
2. `Core/Src/SuperCap.cpp`: `init()` waits 200 ms, starts the buzzer and compares the ID in the flash option bytes with `HARDWARE_ID`. On a mismatch it sounds 1000 Hz and halts; with `CALIBRATION_MODE` defined it writes the new ID first.
3. On a match, `SuperCap.cpp` calls `Communication::init()`, waits 600 ms, calls `PowerManager::init()` and starts the watchdog. The main loop then only feeds the watchdog every 1 ms.
4. `Core/Src/adc.c` and `hrtim.c`: HRTIM compare events trigger ADC1 (A current, referee current, A voltage) and ADC2 (B current, B voltage, thermistor). DMA fills buffers of 8 samples per channel.
5. `Core/Src/PowerManager.cpp`: `HRTIM1_Master_IRQHandler` runs once every 8 PWM periods. It sums the samples, and `updateAndCalibrate()` turns them into volts, amps and watts. Chassis current = referee current minus A side current.
6. The same interrupt calls `ErrorChecker::handleShortCircuit()`, then `updateVIP()`, the voltage, current and power loop. The body of `updateVIP()` is in a part of `PowerManager.cpp` that was not visible for this tour.
7. `Core/Src/IncrementalPID.cpp` supplies the PID steps for four controllers: capacitor voltage, A side current, referee power and referee energy. The result is a B/A voltage ratio passed to `updatePWM()`, which drives the two half-bridges.
8. `Core/Src/Communication.cpp`: `CAN_RX0_IRQHandler` takes frame `0x061` from the robot's main controller, stores the power limit and energy buffer, handles enable and restart bits, then calls `PowerManager::updateEnergy()`.
9. `TIM2_IRQHandler` in `PowerManager.cpp` (1 kHz with a 72 MHz clock) calls `updateStatus()`, `ErrorChecker::handleErrorState()` and `Communication::feedbackPowerData()`, which sends status frame `0x051`.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/readme.md) | Chinese guide: power-up order, calibration, toolchain setup, known faults, gate-driver waveforms |
| [`Core/Inc/Config.hpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Inc/Config.hpp) | Limits: capacitor voltage, current, short circuit, low battery, default referee power, ADC sample counts |
| [`Core/Inc/calibration.hpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Inc/calibration.hpp) | `CALIBRATION_MODE` and `IGNORE_CAPACITOR_ERROR` switches; gain and bias per board, chosen by `HARDWARE_ID` |
| [`Core/Src/SuperCap.cpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/SuperCap.cpp) | Start-up order, hardware ID check and writing, watchdog, main loop |
| [`Core/Inc/PowerManager.hpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Inc/PowerManager.hpp) | Error code bits, current sign conventions, and the `ProcessedData`, `ControlData` and `Status` structures |
| [`Core/Src/PowerManager.cpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/PowerManager.cpp) | Main file: sampling, PID gains, error checks, control loop, `Test` helpers, HRTIM and TIM2 interrupts |
| [`Core/Src/Communication.cpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/Communication.cpp) | CAN frame layouts, receive filter and interrupt, feedback transmission |
| [`Core/Src/IncrementalPID.cpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/IncrementalPID.cpp) | Incremental PID with separate proportional gains on target and measurement |
| [`Core/Src/hrtim.c`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/hrtim.c) | PWM period, dead time, half-period shift between bridges, ADC trigger points |
| [`Core/Src/adc.c`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Src/adc.c) | ADC channel order and DMA setup |
| [`Core/Inc/main.h`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Inc/main.h) | Pin names for sensing, MOSFET gates and buzzer |
| [`Core/Inc/Buzzer.hpp`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Core/Inc/Buzzer.hpp) | Tone functions on TIM1 channel 2N |
| [`Calibration/cal.xlsx`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Calibration/cal.xlsx) | Spreadsheet for working out calibration values |
| [`Makefile`](https://github.com/GKD-RM-Lab/SuperCap_GKD/blob/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/Makefile) | GCC build; passes `HARDWARE_ID` to the compiler and includes `SuperCap-F3.mk` |
| [`hardware/SuperCap2024_Control_V1.1R_F3_ISOPWR/`](https://github.com/GKD-RM-Lab/SuperCap_GKD/tree/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/hardware/SuperCap2024_Control_V1.1R_F3_ISOPWR) | KiCad project for the control board, with `bom.csv` |
| [`hardware/SuperCap2024_Power_V1.2R/`](https://github.com/GKD-RM-Lab/SuperCap_GKD/tree/20c05256bd7c6d651a86f5a877d91c390a7b4fa1/hardware/SuperCap2024_Power_V1.2R) | KiCad project for the power board; no BOM file is listed |

## To run it on your robot

- `Core/Inc/calibration.hpp`: add a gain and bias block per board; 101, 102 and 201-205 are GKD's. Calibrate voltages, then referee current with output off, then A and B currents with output on; see the commented `updatePWM(1)` in `PowerManager.cpp`.
- Build with `make -j HARDWARE_ID=xxx`. Flash once with `CALIBRATION_MODE` defined so the ID is written to the option bytes, then power-cycle. The ID is stored in one byte, so keep it at 255 or below.
- `Core/Inc/Config.hpp`: set `MAX_CAP_VOLTAGE` (22.3 V; 28.8 V is commented out) for your capacitor bank. Review `I_LIMIT` (22.5), `SHORT_CIRCUIT_CURRENT` (15.5 A) and `LOW_BATTERY_VOLTAGE` (20.92 V).
- Main controller must send CAN ID `0x061`, 8 bytes: byte 0 bit 0 enable, bit 1 restart; bytes 1-2 power limit (`uint16_t`, clamped to 30-250); bytes 3-4 energy buffer (`uint16_t`, clamped to 0-300); bytes 5-7 reserved.
- Main controller reads CAN ID `0x051`, 8 bytes: byte 0 error bits (bit 7 = output off); bytes 1-4 chassis power (`float`); bytes 5-6 power limit (`uint16_t`); byte 7 capacitor energy, 0-255. Layout is in `Communication.cpp`.
- `Core/Src/can.c`: prescaler 4 with 9 time quanta gives 1 Mbit/s from a 36 MHz APB1 clock, on PB8/PB9. IDs `0x061` and `0x051` are hard-coded in `Communication.cpp`; check them against other devices on the bus.
- `PowerManager.cpp`: retune `pidCurrentA`, `pidVoltageB`, `pidPowerReferee` and `pidEnergyReferee` if you change the inductor, MOSFETs or capacitor bank. A comment puts the current loop response at about 5 to 10 ms.
- For another PCB, change the pins in `Core/Inc/main.h`, the channel order in `adc.c` and the matching buffer offsets of `adcVA`, `adcIA` and the others in `PowerManager.cpp`. Dead time is set in `hrtim.c`.

## Worth reusing

- `IncrementalPID.cpp` and `.hpp`: small PID class with a data-only update for smooth switching between loops. Needs only `configASSERT` from `Config.hpp`.
- `Communication.cpp` frame structures `RxData` and `TxData`: copy them into the main controller code to talk to this module. They need packed structs and matching byte order.
- `hrtim.c` setup: two half-bridges half a period apart, with dead time and ADC triggers. Needs an STM32F334 and the ST HAL.
- `Buzzer.hpp` and `Buzzer.cpp`: tones with a duration, stopped by a timer interrupt. Needs TIM1 with a repetition counter and the prescaler set in `tim.c`.
- Bring-up order in `readme.md`: check supplies (24 V, 10.2 V, 3.3 V), calibrate voltage, then current, test the loops with a bench supply and electronic load, then CAN.
- The two KiCad projects under `hardware`, as a base for your own boards. Only the control board has a BOM file.

## Watch out

- `CALIBRATION_MODE` is defined by default in `calibration.hpp`, and it compiles out the checks in `handleShortCircuit()`. The README also says debug mode can open the output with only the module connected. Comment it out before normal use.
- `IGNORE_CAPACITOR_ERROR` is also defined by default. The README says to remove it when fitting the module to a robot, if needed.
- Never short the capacitor bank. The README reports that touching two multimeter probes together while measuring it destroyed the tips.
- Control board assembly: R16 and R19 on the back must be soldered by hand or the sampling path is open. Empty C35 and C48 on the front are normal.
- Sources include `Calibration.hpp` but the file is `calibration.hpp`, so the build fails on a case-sensitive system such as Linux until one is renamed. `SuperCap.cpp` also has a stray backtick after `#include "main.h"`.
- In the CAN handler, output turns on only when the enable bit goes from 0 to 1, and a power limit above 250 turns it off. Send 0 first, then 1. Whether `PowerManager::init()` also enables output was not visible.
- Template ID -1 in `calibration.hpp` cannot pass the start-up check, because one stored byte is compared with a 32-bit -1. Use a real ID for a new board.
- The README names OpenOCD `0.10.0-15` and says version 12 has a bug with this chip. It also lists a `CMakeLists.txt` that is not in the file listing. The license is GPL-3.0.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
