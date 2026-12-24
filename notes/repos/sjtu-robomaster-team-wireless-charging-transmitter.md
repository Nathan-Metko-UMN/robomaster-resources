# Wireless charging transmitter firmware (STM32G474, LCC-S), SJTU Jiaolong, RM2026

<!-- source: https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter -->
<!-- section: electrical/wireless-charging -->
<!-- about: STM32G474 firmware for an RM2026 wireless charging transmitter with a Qi-based feedback link and foreign object detection; no hardware files or receiver code. -->

Firmware for the transmitter side of a wireless charger that feeds a robot's supercapacitor bank, by Shanghai Jiao Tong University for the 2026 season. It drives an H-bridge, decodes power feedback sent back through the coils and checks for foreign objects. Transmitter code only.

[Repository](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter) · C · Jiaoloong (Shanghai Jiao Tong University) · 2026 · license: not stated · last change 2026-08-01

## What you need

- STM32G474CE microcontroller (170 MHz core clock)
- H-bridge inverter board with an LCC-S resonant network and transmitter coil (design not included)
- INA240A2 current sense amplifier, gain 50 V/V, output biased at 1.5 V
- Analog circuit on the transmitter coil voltage: divider, follower, filter and bias into an ADC pin
- Matching receiver: passive rectifier, MOSFET-switched capacitors for signaling, buck-boost stage and supercapacitor bank (not included)
- arm-none-eabi GCC with CMake, or Keil MDK-ARM
- STM32CubeMX to edit `Transmitter.ioc`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/README.md) | Chinese design notes: power stage, link protocol, ADC timing, decoder |
| [`User/config.h`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/config.h) | Project configuration header; check it first when adapting to other hardware |
| [`User/control.cpp`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/control.cpp) | Control code |
| [`User/h_bridge_driver.cpp`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/h_bridge_driver.cpp) | H-bridge driver |
| [`User/wpt_management.cpp`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/wpt_management.cpp) | Wireless power transfer management |
| [`User/power_management.cpp`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/power_management.cpp) | Power management |
| [`User/load_modulation/`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/tree/Dev/User/load_modulation) | Signal level sampler, bit and frame decoder, and the task around them |
| [`User/adc_sample.cpp`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/User/adc_sample.cpp) | ADC sampling |
| [`User/motor/`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/tree/Dev/User/motor) | Motor and CAN task code; the README does not explain its purpose |
| [`Transmitter.ioc`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/Transmitter.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`MDK-ARM/Transmitter.uvprojx`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/MDK-ARM/Transmitter.uvprojx) | Keil project |
| [`CubeMonitor/Transmitter.json`](https://github.com/SJTU-RoboMaster-Team/wireless_charging_transmitter/blob/Dev/CubeMonitor/Transmitter.json) | Configuration file in the CubeMonitor folder |

## Good to know

- Reported efficiency is about 84% at 120 W. Coil size, air gap and input voltage are not given.
- Known problem: below 2.4 W about 40% of data frames are bad, because ripple on the signal is no longer small next to the signal itself. Above 2.4 W the team had seen no bad frames.
- The transmitter sends a 5 ms ping every 200 ms and extends it if a receiver answers. If received and transmitted power differ too much within 2 ms, it assumes a foreign object, shuts off and waits for the next ping.
- The link is based on Qi load modulation: 2000 bps, 20-bit frames sent at 20 Hz, with a Manchester-like code. The receiver reports its measured buck-boost input power.
- Decoding samples at 200 kHz, about 100 samples per bit, then filters and normalizes the signal, since its swing drops from about 1 V to 0.2 V at low power. Two Schmitt triggers replaced a single one, which misread levels because of voltage ripple.
- Power control has two loops: the receiver's buck-boost sets the target power, and the transmitter compares reported with local power and adjusts the H-bridge phase shift. The control loop runs at a provisional 25 kHz.
- The README describes changing the switching frequency in its hardware sections but phase-shift control in its software sections. The master timer is set to 200 kHz. Check the code for the method in use.
- No schematics, PCB files, coil data or receiver firmware are in the file list, so you must design that hardware and write the receiver side yourself.
- The README gives no build, flash or tuning steps. CMake and Keil project files are both present. No license is stated for the team's code, so ask the team about reuse terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
