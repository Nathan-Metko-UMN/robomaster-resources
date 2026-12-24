# XTARK Wireless High-Speed DAP Debugger User Manual V2.0, August 2024

<!-- source: https://github.com/L-Turing/Code_Embedded -->
<!-- section: electrical/debug-tools -->
<!-- about: User manual for the XTARK ESP32-S3 wireless CMSIS-DAP debugger: pairing, channels, SWD wiring, power warnings and Keil setup. -->

Vendor manual from Yantai-based XTARK for a paired wireless CMSIS-DAP debug probe with virtual serial port, built on an ESP32-S3 module. It is a commercial product guide, not a RoboMaster team document; the copy sits in the L-Turing/Code_Embedded repository.

[Chinese PDF](https://raw.githubusercontent.com/L-Turing/Code_Embedded/main/%E5%A1%94%E5%85%8B%20l%20%E6%97%A0%E7%BA%BF%E9%AB%98%E9%80%9FDAP%E8%B0%83%E8%AF%95%E4%B8%8B%E8%BD%BD%E5%99%A8%E6%89%8B%E5%86%8CV2.0.0.pdf) · [Repo](https://github.com/L-Turing/Code_Embedded) · 11 pages

## Key points

- Purpose: flash and debug a moving or hard-to-reach robot without a cable, and read logs or change parameters over the wireless serial port. The maker claims a range of about 30 m, and a speed about twice a common wired full-speed HID DAP and close to a wired ST-Link V2.
- The two units are identical; buttons set each one as wired, wireless transmitter or wireless receiver. A single unit also works as a wired probe at about twice the wireless download speed. Factory default is normally wired mode.
- Supports SWD, JTAG, hardware and software reset, and a virtual serial port. Works with Keil MDK, IAR and OpenOCD on Windows, Linux and Mac, with no driver needed on Windows 10 or later.
- Version limits the manual stresses heavily: use MDK 5.29 or later, or IAR 8.32 or later. The probe will not work with older versions.
- Set mode: hold button A until the light is yellow, then tap B to step through modes. Tap A to exit without saving, or hold A until yellow flashes and then tap A to store the mode in flash.
- Pairing: power up the transmitter while holding B until the light turns purple, then power up the receiver holding B. They become host (blue) and slave (green); power-cycle both before use.
- Channel: hold B until the light flashes, then tap B to choose. Green means WiFi channels 1-5, red 6-10, blue 11-13. Save with a long press of A, then a tap. Set both units to the same channel and power-cycle them.
- Several pairs can run at once if each uses its own channel, which matters when a team debugs multiple robots in one room.
- SWD wiring needs only GND, CLK, DIO and 3.3 V; the target may label the signals TCK and TMS. The receiver can power the target or be powered by it, at 5 V or 3.3 V.
- Damage warnings for the maker's OpenCTR controller: a reversed cable can destroy the probe (black is GND, red is 5 V). When using the probe wired, disconnect the red 5 V wire, because the probe cannot supply enough power for the board.
- V2.0 hardware changes: an ESP32-S3 module replaces the bare chip for better radio performance, black PCB cover plates are stronger, and bottom buttons replace side buttons that broke under force. Old and new units pair with each other.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Hardware changes in V2.0 and product overview |
| 4 | Features and use cases |
| 5 | Connector diagram, IDE version limits, mode setting |
| 6 | Pairing, channel setting, general SWD wiring |
| 6-8 | OpenCTR controller wiring and power warnings |
| 8-10 | Keil MDK setup: probe choice, target detection, reset, flash algorithm |
| 11 | FAQ: multiple units, supported chips, Linux |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
