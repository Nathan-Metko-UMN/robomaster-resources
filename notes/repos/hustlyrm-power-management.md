# Power_management: STM32F042 + INA226 chassis power limiter, LangYa (HUST)

<!-- source: https://github.com/HUSTLYRM/Power_management -->
<!-- section: embedded/chassis-control -->
<!-- about: LangYa (HUST) firmware for an STM32F042 and INA226 module that measures chassis power and cuts it for 5 s when the buffer energy runs out. -->

Firmware for a small module that measures chassis power in real time and cuts chassis power for 5 s once a buffer-energy budget is used up. By LangYa, Huazhong University of Science and Technology. The README covers the limit settings, the reusable INA226 driver and the chip's boot setup, but not the hardware or wiring.

[Repository](https://github.com/HUSTLYRM/Power_management) · C · LANGYA (Huazhong University of Science and Technology) · license: not stated · last change 2026-07-11

## What you need

- STM32F042F6P6 microcontroller (main controller of the module)
- INA226 current/power monitor chip, read over I2C
- STM32 HAL library
- STM32CubeProgrammer, to change the option bytes
- J-Link debug probe (the README connects through J-Link)

## Build and run

1. In `UserTasks.h`, set the power limit `POWER_MAX` (given as 50.0f) and the buffer energy `BufferEnergyMax` (given as 60.0f).
2. Install STM32CubeProgrammer, choose the J-Link connection, press refresh next to the serial number box, then connect.
3. Open the `OB` (option bytes) page from the left sidebar and find `User Configuration`.
4. Clear the `BOOT_SEL` checkbox at the bottom of the list, and make sure `nBOOT0` and `nBOOT1` are both checked.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HUSTLYRM/Power_management/blob/main/README.md) | Chinese description, the two limit macros and the option-byte steps with screenshots |
| [`Embedded Project/`](https://github.com/HUSTLYRM/Power_management/tree/main/Embedded%20Project) | Firmware project; its contents were not listed for this note |
| [`photo/`](https://github.com/HUSTLYRM/Power_management/tree/main/photo) | Image folder; contents not listed, probably the README screenshots |

## Good to know

- Limit logic: above the set power, the module drains the buffer energy. At zero it cuts chassis power for 5 s, then restores power and resets the buffer.
- The option-byte change matters: this chip has no BOOT0 or BOOT1 pins brought out, and the README says the default boot mode does not start the firmware's main function correctly.
- The INA226 driver (`INA226.c`, `INA226.h`) covers init, current, power, bus and shunt voltage, reset, configuration and calibration registers, and manufacturer ID.
- The driver is meant to be reused: it ports to other STM32 chips through HAL, and to other devices if you replace the I2C send and receive functions.
- The README gives no units for the two macros. Watts and joules are the likely reading, but confirm in the code.
- The README does not mention reading limits from the referee system; it only describes changing them in the source code.
- No schematic, PCB, shunt resistor value, current rating or wiring is described, and no hardware folder appears at the top level. You may need to design your own board.
- The README does not say how to build or flash the firmware, which IDE to use, or give any measured accuracy or test results.
- No license is stated. The top level also holds an INA226 datasheet PDF. Repository created 2025-12-17, last changed 2026-07-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
