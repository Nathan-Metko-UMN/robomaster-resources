# W25QXX: LibXR C++ driver for Winbond W25Qxx SPI NOR flash (xrobot-org)

<!-- source: https://github.com/xrobot-org/W25QXX -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ driver for Winbond W25Qxx SPI NOR flash (2 to 128 MB) with a key-value database in the last 128 KB; only the first 16 MB is directly addressable. -->

A single-header C++ template driver from xrobot-org for Winbond W25Qxx SPI NOR flash chips from 2 MB to 128 MB. It gives other LibXR/XRobot modules raw flash access and a key-value database stored at the end of the chip. It is not tied to one robot type.

[Repository](https://github.com/xrobot-org/W25QXX) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (the only listed software dependency; no version given)
- One Winbond W25Qxx SPI NOR flash chip, 2 MB to 128 MB
- One SPI bus with TX and RX buffers of at least 260 bytes at the default settings
- One output GPIO for chip select, active low
- XRobot command-line tool `xrobot`, if you add the module with the documented command

## Build and run

1. Add an instance to your XRobot project: `xrobot instance add xrobot-org/W25QXX`.
2. In the generated YAML entry, set `spi` and `cs` to the names your board support package registered with `XR_REGISTER`. The README example uses `spi2` and `flash_cs`.
3. Keep `template_args` at 128 (`BUFFER_SIZE`, the read chunk in bytes) or change it.
4. For STM32 projects made with CodeGenerator, raise `SPI.<instance>.tx_buffer_size` and `rx_buffer_size` from the default 32 bytes to at least 260, or `BUFFER_SIZE + 5` if that is larger.
5. In your code, take a `W25QXX<...>&` reference and call `GetFlash()` for the whole chip or `GetDatabase()` for key-value storage.
6. To give another module the database, pass a member call in its configuration, for example `database: w25qxx_0.GetDatabase()` for BMI088.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/W25QXX/blob/master/README.md) | Chinese and English documentation: behavior, API, constructor, YAML example, buffer sizes |
| [`W25QXX.hpp`](https://github.com/xrobot-org/W25QXX/blob/master/W25QXX.hpp) | The driver; the only C++ file in the top-level listing |
| [`CMakeLists.txt`](https://github.com/xrobot-org/W25QXX/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/xrobot-org/W25QXX/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already has full English text beside the Chinese, so no translation is needed.
- Startup can hang: if the JEDEC ID gives no known capacity, the constructor logs `W25QXX init failed` and retries every 50 ms until it succeeds. A missing or miswired chip blocks construction.
- Commands use 3-byte addresses, so only the first 16 MB of 32, 64 and 128 MB chips is directly reachable.
- The database uses the last 128 KB of the chip, or the whole chip if it is smaller. The whole-chip view from `GetFlash()` covers the same area, so your own writes there can damage the database.
- The README does not explain how the database window at the end of the chip is reached on parts larger than 16 MB, given the 3-byte address limit. Check `W25QXX.hpp` before using one.
- One instance is not thread-safe: SPI transfers share internal buffers, so callers must add their own lock.
- Erase sizes must be multiples of 4 KB; the driver picks 64, 32 or 4 KB blocks by address alignment. Writes have 1-byte granularity and are split at 256-byte pages.
- The driver sets the SPI bus itself to clock polarity low and first-edge sampling. Check this if other devices share the bus.
- The README gives no speed measurements, tested boards, LibXR version or standalone build steps. The license is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
