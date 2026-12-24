# SX1281: driver module for Semtech SX1281/SX1280 2.4 GHz radios (XRobot/LibXR)

<!-- source: https://github.com/xrobot-org/SX1281 -->
<!-- section: electrical/communication -->
<!-- about: Polled C++ SPI driver for Semtech SX1281/SX1280 2.4 GHz radios in LoRa, GFSK or FLRC mode, packaged as an XRobot module that needs LibXR. -->

C++ driver from xrobot-org that sends and receives packets through a Semtech SX1281 or SX1280 2.4 GHz transceiver over SPI, in LoRa, GFSK or FLRC mode. It is a reusable XRobot module, not tied to a robot type. The README documents the full API but names no team or season.

[Repository](https://github.com/xrobot-org/SX1281) · C++ · license: Apache-2.0 · last change 2026-12-18

## What you need

- One Semtech SX1281 or SX1280 transceiver on SPI (bus runs at up to 18 MHz)
- Output GPIOs: NSS, NRESET, TXEN (transmit amplifier enable), RXEN (receive amplifier enable)
- Input GPIOs: BUSY, DIO1
- Optional DCDCEN output GPIO; without it the driver selects the chip's LDO
- LibXR library (no version given)
- `xrobot` command-line tool, for adding the module to an XRobot project

## Build and run

1. Register the SPI bus and radio GPIOs in your board support package with `XR_REGISTER`.
2. Add an instance with `xrobot instance add xrobot-org/SX1281`.
3. In the YAML config, set `spi`, `nss`, `busy`, `nreset`, `dio1`, `txen` and `rxen` to your registered names. `dcdcen` is an optional constructor argument.
4. In the application or module that uses the radio, take `SX1281&` as a constructor dependency and reference the instance id, for example `sx1281_0`.
5. Fill an `SX1281::Config` (modulation, frequency, power, sync word) and call `Start(config)`. It blocks for about 22 ms and returns `OK` or `FAILED`.
6. Call `Poll()` regularly from your loop. Use `Receive(buffer)` to fetch packets (0 means none, -1 means a bad packet) and `Send(data, size)` to transmit.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/SX1281/blob/master/README.md) | Chinese and English text: API, constructor, config fields, YAML and C++ examples |
| [`SX1281.hpp`](https://github.com/xrobot-org/SX1281/blob/master/SX1281.hpp) | Main module header, by its name; start here |
| [`sx1281_impl.hpp`](https://github.com/xrobot-org/SX1281/blob/master/sx1281_impl.hpp) | Driver implementation, judging by the name |
| [`sx1281_modem.hpp`](https://github.com/xrobot-org/SX1281/blob/master/sx1281_modem.hpp) | Modem or modulation code, judging by the name |
| [`sx1281_bus.hpp`](https://github.com/xrobot-org/SX1281/blob/master/sx1281_bus.hpp) | SPI bus layer, judging by the name |
| [`sx1281_bus_impl.hpp`](https://github.com/xrobot-org/SX1281/blob/master/sx1281_bus_impl.hpp) | Implementation of the bus layer, judging by the name |
| [`sx1281_regs.hpp`](https://github.com/xrobot-org/SX1281/blob/master/sx1281_regs.hpp) | Chip register definitions, judging by the name |
| [`CMakeLists.txt`](https://github.com/xrobot-org/SX1281/blob/master/CMakeLists.txt) | CMake build file |

## Good to know

- The README already has complete English text beside the Chinese, so no translation is needed.
- Modulation settings are fixed: LoRa SF8, 812.5 kHz, CR 4/5, up to 255 bytes; GFSK 2 Mb/s, up to 255 bytes; FLRC 1.3 Mb/s without FEC, up to 127 bytes.
- There are no threads, semaphores or interrupt callbacks. One caller context must make every call, and DIO1 is read by level, so reception and recovery depend on how often you call `Poll()`.
- Defaults: LoRa, 2404 MHz, 13 dBm (range -18 to 13), CRC seed `0xFFFF`, sync word `"XRSW"`. The sync word and CRC seed apply only to GFSK and FLRC; FLRC should avoid the sync words in datasheet errata 16.4.
- Stall recovery re-enters receive after 100 ms without a packet and resets the radio after 2000 ms; both times are configurable. The reset does not block, but the radio cannot send or receive for about 22 ms.
- In GFSK and FLRC, the driver also re-enters receive if a preamble has no sync word after 2 ms, a workaround for datasheet errata 16.1.
- `Send()` returns before transmission ends and gives `BUSY` if the last packet is still on air. `Tune()` changes frequency at runtime but drops any packet not yet fetched.
- The README gives no range, latency or packet-loss results, no tested boards or radio modules, and no standalone build steps. No separate examples or tests folder is listed.
- Licensed under Apache-2.0. The repository was created 2026-05-13 and last changed 2026-12-18.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
