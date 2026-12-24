# WEILAI_SuperCap_software: supercapacitor module firmware, Future (Qingdao University), 2026

<!-- source: https://github.com/www666www6661/WEILAI_SuperCap -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware from Qingdao University for a three-phase bidirectional buck-boost supercapacitor module, with a documented CAN protocol but no board files or build guide. -->

C firmware for a bidirectional three-phase four-switch buck-boost supercapacitor module that sits in parallel between the chassis and the referee system power output. By team Future of Qingdao University. The README covers only the power terms and the CAN protocol; no board files are included.

[Repository](https://github.com/www666www6661/WEILAI_SuperCap) · C · WEILAI (Qingdao University) · 2026 · license: CC BY-SA 4.0 · last change 2026-07-02

## What you need

- STM32G474 microcontroller on a three-phase four-switch buck-boost supercapacitor board (board design not in this repository)
- Supercapacitor bank on the B side (size and voltage not stated)
- External control board with Classic CAN, standard frames, 8 data bytes
- CMake (version not stated in the README)
- STM32CubeMX to open the `.ioc` project

## Build and run

1. The README gives no build or flash steps. The file list shows a CMake project: start from `CMakeLists.txt`, `CMakePresets.json` and `cmake/` to find the presets and toolchain.
2. Open `SuperCap_WEILAI.ioc` in STM32CubeMX to check pins, clocks and timers against your own board.
3. Connect the control board to the module's FDCAN1 bus. The bit rate is not in the README, so read it from the CubeMX project or the code.
4. Send standard frame `0x061` with 8 bytes: bit 0 of byte 0 is `enableCONV` (1 = converter allowed), and bytes 1-2 are `refereePowerLimit`. The other fields are reserved.
5. Read standard frame `0x051`, sent every 5 ms: byte 0 `PowerLimit`, bytes 1-2 `chassisPower`, 3-4 `refereePower`, 5-6 `SuperCapOutputMx`, 7 `OutPutCapability`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/www666www6661/WEILAI_SuperCap/blob/master/README.md) | Power definitions and both CAN frame layouts (Chinese) |
| `SuperCap_WEILAI.ioc` | STM32CubeMX project: pin, clock and peripheral setup |
| `CMakeLists.txt` | Main CMake build file |
| `CMakePresets.json` | CMake build presets |
| `cmake/` | CMake support files |
| `Core/` | Probably CubeMX-generated startup and peripheral code (judged by name) |
| `Src/` | Probably the application code (judged by name; contents not listed) |
| `bsp/` | Probably board support code (judged by name) |
| `cal/` | Purpose not documented; the name suggests calibration or calculation code |
| `Drivers/` | Probably the ST driver libraries (judged by name) |
| `STM32G474XX_FLASH.ld` | Linker script for the STM32G474 |

## Good to know

- Side A faces the chassis and referee system; side B is the capacitor. `refereePower` = side A voltage x referee current, and `chassisPower` = `refereePower` - side A voltage x side A module current. Chassis power is therefore an estimate.
- Maximum power available to the chassis = `SuperCapOutputMx` + the chassis power limit set by the referee system.
- `OutPutCapability` is available output power as a share of the theoretical maximum, not the capacitor charge level. It currently peaks near 65%; the team is looking for a way to scale it to 0-100% (raw 0-255).
- The README contradicts itself on transmit byte 0: the struct and field table say `PowerLimit`, the byte layout table says `errcode`. It also says error state is reported, but the struct has no error field. Check the code.
- Multi-byte fields are sent straight from a packed struct in memory, so they use the microcontroller's native byte order. The receiving board must decode them the same way.
- The CAN filter on RX FIFO0 accepts only `0x061` and rejects all other standard and extended frames. Transmission is timed in `TIM2_IRQHandler`, a 1 kHz interrupt divided by 5.
- Not in the README: units or scaling of the power fields, CAN bit rate, voltage and current ratings, protection limits, control loop design, calibration, test results, and what happens if `0x061` frames stop.
- Firmware only: no schematic, PCB or parts list, and no link to the matching hardware. To use it on another board, expect to check pins, sensing scale factors and protection limits first.
- No license is stated, so reuse terms are unclear; ask the team before reusing the code. Created 2025-09-30, last changed 2026-08-28.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
