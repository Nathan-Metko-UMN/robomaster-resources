# Code tour: PSP supercapacitor controller: STM32G474 buck-boost firmware, UBC Pacific Spirit, 2024

<!-- source: https://github.com/wele0612/PSP_supercapacitor -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware for a two-phase buck-boost supercapacitor module that holds a CAN-commanded chassis power limit, from UBC Pacific Spirit, 2024. -->

Bare-metal C firmware for an STM32G474 that charges and discharges a supercapacitor bank through a two-phase four-switch buck-boost converter to hold a chassis power limit received over CAN. The control loop, protections and CAN link are present, and the README says it was tested on a robot.

[Repository](https://github.com/wele0612/PSP_supercapacitor) · Pacific Spirit (University of British Columbia) · 2024 · license: GPL-3.0; documents CC BY-SA · commit `c9d1ae1` of 2026-03-28 · [README notes](../repos/wele0612-psp-supercapacitor.md)

## How it runs

1. `Core/Src/main.c`: sets the clock, starts GPIO, DMA, FDCAN2, HRTIM1, SPI3, UART4, ADC1 to ADC3 and the watchdog, calls `dcdc_init()`, starts all HRTIM counters, then calls `fdcan2_config()`.
2. `USER/Src/dcdc.c`, `dcdc_init()`: sets PA15 (`EN_11V7`) high, keeps the MOSFET drivers off, calibrates the ADCs, enables 8 PWM outputs, starts ADC and UART4 DMA, enables the HRTIM master interrupt and sets `CAP_READY`.
3. `Core/Src/hrtim.c`: master period 15542 counts, which matches the 350 kHz in `DT`. Each master period triggers ADC1 and ADC2 (`Core/Src/adc.c`), and DMA writes the samples into the `pwr_adc_t adc` struct.
4. `USER/Src/dcdc.c`, `dcdc_mainISR()`: the control step. Its caller is not shown; the enabled interrupt is `HRTIM1_Master_IRQn`, so look in `Core/Src/stm32g4xx_it.c`. `adc_value_conversion()` scales and low-pass filters the readings.
5. `USER/Src/dcdc.c`: allowed current = `power_limit` / `v_bus`; subtracting `i_motor` gives `target_current`. Positive charges the bank, negative discharges it. The target is 0 A for the first 100 ms after the converter turns on.
6. `USER/Src/dcdc.c`: `set_current` is clamped by `CAP_MAX_CURRENT` scaled by `v_cap`/`v_bus`, by a taper near `BAT_FULL_VOL` (23.5 V) when charging, and by a taper near 10 V when discharging. The ISR then refreshes the watchdog.
7. `USER/Src/dcdc.c`, `cap_state_machine()`: a bus or bank voltage fault drives `DRV_EN` (PB11) low; retry after 2 s (over-voltage) or 50 ms (bus under-voltage). `CAP_READY` becomes `CAP_ON` after 5 ms, then `update_pid()` integrates the current error.
8. `USER/Src/dcdc.c`, `dcdc_setduty()`: duty below 50 modulates HRTIM timers E and F (bus side, buck); duty of 50 or more modulates A and B (capacitor side, boost). `dcdc_setphase()` puts the two phases half a period apart.
9. `USER/Src/g474_fdcan.c`, `HAL_FDCAN_RxFifo0Callback()`: on a frame with ID 0x2C8, divides `power_target` by 100 and passes watts to `dcdc_update_power_limit()`, which clamps to 15 to 350 W.
10. `Core/Src/main.c` loop: every 10 ms `send_capinfo()` in `USER/Src/g474_fdcan.c` sends discharge capability, input power, energy percentage and state on ID 0x2C7. UART4 also streams `pwr_data_t` nonstop at 115200 baud.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/README.md) | Chinese guide with a short English part: ADC reference warning, fault checklist, board version history, build, flash and debug steps, links to the PCB project and video |
| [`USER/Inc/dcdc.h`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/USER/Inc/dcdc.h) | All tuning and safety constants, ADC reference, sensor calibration, ADC pin list, telemetry struct, `Cap_states` enum |
| [`USER/Src/dcdc.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/USER/Src/dcdc.c) | The whole converter control: start-up, ADC scaling, current limits, integral controller, PWM duty and phase, protection state machine |
| [`USER/Inc/cap_canmsg_protocal.h`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/USER/Inc/cap_canmsg_protocal.h) | CAN IDs and the two 8-byte message structs, `capcan_rx_t` and `capcan_tx_t` |
| [`USER/Src/g474_fdcan.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/USER/Src/g474_fdcan.c) | CAN filters, receive callback, transmit helper, status message |
| [`Core/Src/main.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/main.c) | Start-up order, clock setup, 10 ms status loop |
| [`Core/Src/stm32g4xx_it.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/stm32g4xx_it.c) | Interrupt handlers; text not included in the source read for this tour. Check here for the call to `dcdc_mainISR()` |
| [`Core/Src/hrtim.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/hrtim.c) | Generated HRTIM1 setup: master timer, timers A, B, E, F, dead time, PWM pins PA8 to PA11 and PC6 to PC9 |
| [`Core/Src/adc.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/adc.c) | Generated ADC setup: ADC1 and ADC2 triggered by HRTIM, ADC3 by software, with DMA |
| [`Core/Src/fdcan.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/fdcan.c) | Generated FDCAN2 setup: classic CAN, pins PB5 (RX) and PB6 (TX) |
| [`Core/Src/usart.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/usart.c) | UART4 telemetry port, PC10 (TX) and PC11 (RX), 115200 baud, circular transmit DMA |
| [`Core/Src/iwdg.c`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Core/Src/iwdg.c) | Independent watchdog setup, prescaler 4, reload 1024 |
| [`supercapv4.ioc`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/supercapv4.ioc) | STM32CubeMX project for changing pins and peripherals; not read for this tour |
| [`Makefile`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/Makefile) | GCC build, target name `supercapv4`, optimization `-Ofast` |
| [`flash.mk`](https://github.com/wele0612/PSP_supercapacitor/blob/c9d1ae10140be39df19c58a531328a05073dd129/flash.mk) | Build and download through OpenOCD, according to the README; not read for this tour |

## To run it on your robot

- `USER/Inc/dcdc.h`: set `V_REF` to the fitted reference chip: 3.00 V for REF3030 (current value) or 3.3 V for REF3033. It scales every voltage and current reading.
- `USER/Inc/dcdc.h`: set `BAT_FULL_VOL` (23.5 V), `BAT_OVP_THRE` (30.0 V) and `BAT_UVP_STARTUP_THRE` (10.0 V) for your capacitor bank. The last two also need to suit its voltage rating and usable range.
- `USER/Inc/dcdc.h`: measure and set `IMOTOR_CAL` (0.89), `ITOT_CAL` (0.98) and `INA181_REF` (1.25 V) for your board. The 20 A/V sensor scale and 11:1 voltage divider are written directly in `adc_value_conversion()` in `USER/Src/dcdc.c`.
- `USER/Inc/dcdc.h`: check `CAP_MAX_CURRENT` (13.8 A), `POWER_LIMIT_MINIMUM` (15 W) and `POWER_LIMIT_MAXIMUM` (350 W). The limit used before any CAN command is `power_limit` = 50 W in `USER/Src/dcdc.c`.
- `USER/Inc/dcdc.h`: `BUS_UVP_THRE` (18.0 V) and `BUS_OVP_THRE` (28.5 V) must fit your robot's supply voltage, including sag under load.
- Chassis controller: send `capcan_rx_t` with power in watts x 100 on ID 0x2C8 and read `capcan_tx_t` on 0x2C7. Change IDs in `USER/Inc/cap_canmsg_protocal.h`. Bit timing is in `Core/Src/fdcan.c` (1 Mbit/s if PCLK1 is 170 MHz).
- Changing switching frequency: update `DCDC_PERIOD` and `DT` in `USER/Inc/dcdc.h` and the master period 15542 in `Core/Src/hrtim.c` together, then retune the integral gain 30000 in `USER/Src/dcdc.c`.
- `flash.mk`: set project name, OpenOCD target (for example `stm32g4x`) and debugger interface (for example `stlink-v2`), as the README describes. Debugging in VS Code needs your own `launch.json`.

## Worth reusing

- `USER/Inc/cap_canmsg_protocal.h`: small CAN message definition for the chassis side. Depends only on `stdint.h`, but read the ID warning first.
- Current limit logic in `dcdc_mainISR()`, `USER/Src/dcdc.c`: turns a power limit into a charge or discharge current with tapers at full and low voltage. Needs bus voltage, bank voltage and motor current.
- `dcdc_setduty()` and `dcdc_setphase()` in `USER/Src/dcdc.c`: one 0 to 100 duty command across buck and boost for two phases. Depends on the HRTIM1 setup in `Core/Src/hrtim.c`.
- `cap_state_machine()` in `USER/Src/dcdc.c`: over-voltage and under-voltage handling with timed restart. Depends on `HAL_GetTick()` and the `DRV_EN` pin.
- `pwr_data_t` with `VOFA_TAIL` plus circular UART DMA: live plotting data with no CPU work per frame. Seven floats and a 4-byte tail, set up in `dcdc_init()` and `Core/Src/usart.c`.

## Watch out

- CAN IDs are swapped against the header comments. `cap_canmsg_protocal.h` says 0x2C7 goes to the module and 0x2C8 comes from it, but `g474_fdcan.c` receives on 0x2C8 and sends on 0x2C7.
- There is no CAN timeout: if the chassis controller stops sending, the last `power_limit` stays active. `referee_power` and the required values 0x2012 and 0x0712 in `rsvd1` and `rsvd2` are never checked.
- The README claims 1200 W (20 V, 60 A), but this firmware caps bank current at `CAP_MAX_CURRENT` = 13.8 A, about 324 W at 23.5 V, and clamps the commanded power limit to 350 W.
- Check before a restart with a charged bank: `pid_reset_to_voltage()` starts duty at 100 x `v_cap`/`v_bus`, but in `dcdc_setduty()` equal voltages are near 50. The start duty looks about twice too high. Test with a current-limited supply.
- `cap_state_machine()` checks voltages only. No over-current or temperature trip appears in the `USER` code, and HRTIM outputs A and B are set to take no action on a fault.
- `i_dcdc` is not measured: it is `i_tot` minus `i_motor`, and the direct sensor code is commented out. Errors in the two calibration factors go straight into the control loop.
- `base_power` is a `uint16_t` in watts x 100, so a slightly negative input current reads as about 655 W. `cap_energy_percentage` is plain percent and goes negative below 10 V.
- `dcdc.c` warns three times that it is made only for board REV.2. `Error_Handler()` disables interrupts and returns, so a failed init likely stalls at the next `HAL_Delay()` until the watchdog resets the chip. Code is GPL-3.0; documents are CC BY-SA.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
