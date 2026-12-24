# RM2023-SuperCapacitor: bidirectional supercapacitor controller, HKUST ENTERPRIZE, 2023

<!-- source: https://github.com/hkustenterprize/RM2023-SuperCapacitor -->
<!-- section: electrical/supercapacitors -->
<!-- about: KiCad boards and design notes for HKUST's 2023 STM32F334 bidirectional buck-boost supercapacitor controller and 11-cell bank, without firmware. -->

KiCad hardware for a digitally controlled supercapacitor module that buffers chassis power under the RoboMaster power limit, by HKUST ENTERPRIZE. Includes a two-board controller with Gerbers and BOMs and an 11-cell capacitor bank. The README explains the control design, but no firmware is included.

[Repository](https://github.com/hkustenterprize/RM2023-SuperCapacitor) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2023 · license: GPL-3.0 in the repo; the forum post says RoboMaster teams only, non-commercial · last change 2024-09-23

## What you need

- MCU: STM32F334 (HRTIM high-resolution timer)
- Gate driver: UCC27211 with isolated 12 V to 12 V DC-DC supplies and SMF10A TVS clamps
- Current sensing: INA186A1 with 13 kHz RC filter
- Inductor: 15 uH flat wire, 21 A saturation, 30 A temperature-rise rating
- Output capacitors: 4x 10 uF 100 V ceramic plus 3x 220 uF 50 V solid
- Capacitor bank: 11x 2.7 V 50 F cells in series, one BW6101 balancing chip per cell
- Referee system supercapacitor management module (CM01) between controller and bank
- KiCad for the boards, STM32CubeMX for the `.ioc` pin setup
- Sealed aluminum case with thermal adhesive for the lower board

## Build and run

1. Order the boards from `production/gerber.zip` in `cap_controller_hardware/upper` and `cap_controller_hardware/lower`; each folder also has BOM and position files. Upper: 4-layer FR4. Lower: aluminum substrate.
2. Export fabrication files for the capacitor bank yourself from `cap_array_hardware/`; only KiCad sources are supplied. It is a 4-layer board.
3. Write firmware, starting from `charger_JYC_RM2023_V1.2_control.ioc` and the README settings: 288 kHz PWM, timers A and B 180 degrees apart, ADC sampling at the middle of the high-side pulse.
4. Tune dead time on a current-limited bench supply: reduce it until the supply jumps to constant current, then add margin. The team's reference is about 110 counts rising and falling at divide-by-8.
5. Calibrate bias and gain of the voltage and current readings on every assembled board. The team stored these as compile-time macros tied to a hardware ID.
6. Wire power: left male XT30 to the referee power module Chassis port, left female XT30 to the chassis motors, right male XT30 to the capacitor bank through the CM01 module.
7. Wire signals: MX1.25 4-pin for SWD, GH1.25 2-pin for CAN on the chassis motor bus, optional GH1.25 4-pin I2C for an OLED debug screen.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/readme.md) | Full design document in Chinese: topology comparison, part sizing, HRTIM and ADC setup, control loops, faults, wiring, CAN structs |
| [`cap_controller_hardware/upper/charger_JYC_RM2023_V1.2_control.kicad_sch`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_controller_hardware/upper/charger_JYC_RM2023_V1.2_control.kicad_sch) | Control board schematic: MCU, gate drive, sensing, CAN |
| [`cap_controller_hardware/upper/Power.kicad_sch`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_controller_hardware/upper/Power.kicad_sch) | Additional schematic sheet in the control board folder, named Power |
| [`cap_controller_hardware/upper/charger_JYC_RM2023_V1.2_control.ioc`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_controller_hardware/upper/charger_JYC_RM2023_V1.2_control.ioc) | STM32CubeMX configuration for the MCU |
| [`cap_controller_hardware/upper/production/`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/tree/master/cap_controller_hardware/upper/production) | Control board Gerbers, BOM, positions, netlist |
| [`cap_controller_hardware/lower/charger_JYC_RM2023_V1.2_power.kicad_sch`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_controller_hardware/lower/charger_JYC_RM2023_V1.2_power.kicad_sch) | Power board schematic: MOSFETs, inductor, fuse, shunts |
| [`cap_controller_hardware/lower/production/`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/tree/master/cap_controller_hardware/lower/production) | Power board Gerbers, BOM, positions, netlist |
| [`cap_array_hardware/capArray_JYC_RM2023_V0.2.kicad_sch`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_array_hardware/capArray_JYC_RM2023_V0.2.kicad_sch) | Capacitor bank schematic with passive balancing |
| [`cap_array_hardware/capArray_JYC_RM2023_V0.2.kicad_pcb`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/blob/master/cap_array_hardware/capArray_JYC_RM2023_V0.2.kicad_pcb) | Capacitor bank layout |
| [`image/`](https://github.com/hkustenterprize/RM2023-SuperCapacitor/tree/master/image) | 30 image files |

## Good to know

- No firmware source is included. The README points to the successor, hkustenterprize/RM2024-SuperCapacitorController, as the continuation; the index lists that version as including firmware. This repository is archived.
- The module sits in parallel with the chassis motors, so the chassis can keep running if it shuts down and motor voltage stays near battery voltage. The chassis code must still limit power, or the robot can exceed the limit.
- Reported results: 97.8% peak efficiency, about 95% typical. Output ripple at 5 A is 25 mV in buck, about 50 mV in buck-boost and 32 mV in boost. The design current is 15 A.
- The bank measures 60 x 76 x 45 mm and is rated 29.15 V (2.65 V per cell) and 1931 J. Current is limited to 14.5 A because the referee management module is rated 15 A. Balancing burns excess energy in resistors.
- Control uses cascaded PID with voltage-ratio feedforward: power, voltage and current loops at 36 kHz, referee energy loop at 10 Hz. It uses about 60% of the STM32F334 core.
- CAN feedback goes to the chassis controller every 1 ms; referee power limit and energy buffer data return every 100 ms. The README gives the packed structs but no CAN IDs or units.
- Described protections cover overvoltage, short circuit, overtemperature, referee power loss and capacitor faults. They depend on firmware you must supply. The team once drove the output above 100 V while debugging.
- XT30 plugs can be forced in backwards, which happened at least twice. Connecting a charged bank in reverse causes heavy arcing and blows the lower board's TVS or fuse, which must then be replaced.
- The authors call the lower board oversized: heating was very low, so the paired MOSFETs and heatsink area could shrink. Light-load efficiency is low because of forced PWM. License is GPL-3.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
