# CDTP: small C packet protocols for UART, SPI and I2C links, by Yanzhen Zhu (AcmeTech)

<!-- source: https://github.com/ZhuYanzhen1/CDTP -->
<!-- section: electrical/communication -->
<!-- about: Portable C packet protocols for UART, SPI and I2C in three sizes: up to 3 bytes, up to 128 bytes, or unlimited; you supply single-byte send and receive. -->

Three portable C protocols that wrap data into packets for byte-wise links such as UART, SPI and I2C. You supply a function that sends one byte and pass in each received byte. It is a general communication library derived from one the author wrote at a RoboMaster high school camp, not code for a specific robot.

[Repository](https://github.com/ZhuYanzhen1/CDTP) · C · license: AGPL-3.0 · last change 2023-10-15

## What you need

- A C project with a link that can send and receive single bytes, such as UART, SPI or I2C
- For `sdtp`: low-end devices such as 8051 microcontrollers are the stated target
- For `mdtp`: mid to high-end devices such as STM32 are the stated target
- For `ldtp`: high-performance devices are the stated target
- Tested by the author under Windows 10 and Ubuntu 22.04 LTS

## Build and run

1. Pick the smallest version that fits your data: `sdtp` (up to 3 bytes), `mdtp` (up to 128 bytes) or `ldtp` (no length limit).
2. Copy `encrypt.c`, `encrypt.h`, `decrypt.c`, `decrypt.h`, `ioctrl.c` and `ioctrl.h` of that version into your project.
3. In `ioctrl.c`, write the body of `common_sendbyte` so that it sends one byte over your link.
4. Each time a byte arrives, call `common_receivebyte` from `decrypt.c` and pass it that byte.
5. Send a packet with the `xdtp_data_transmit` function from the encrypt files. The README uses `xdtp` as a general name, so check the exact name in the version you chose.
6. Handle received packets in the `xdtp_callback_handler` function in `ioctrl.c`, which is called when a full packet has arrived.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZhuYanzhen1/CDTP/blob/master/README.md) | English overview and porting steps |
| [`sdtp/`](https://github.com/ZhuYanzhen1/CDTP/tree/master/sdtp) | Small version, up to 3 bytes of data; has its own README |
| [`mdtp/`](https://github.com/ZhuYanzhen1/CDTP/tree/master/mdtp) | Medium version, up to 128 bytes of data; has its own README |
| [`ldtp/`](https://github.com/ZhuYanzhen1/CDTP/tree/master/ldtp) | Large version, no data length limit; has its own README |
| [`README_CN.md`](https://github.com/ZhuYanzhen1/CDTP/blob/master/README_CN.md) | Chinese overview; adds the target device class for each version |
| [`LICENSE`](https://github.com/ZhuYanzhen1/CDTP/blob/master/LICENSE) | AGPL-3.0 license text |

## Good to know

- The author advises using the smallest version that fits. Larger versions use more stack, spend longer in interrupts and are more likely to produce errors.
- The limits are worded differently: the English README says less than 3 and less than 128 bytes, the Chinese one says no more than 3 and no more than 128. Check the code before relying on the exact maximum.
- The main README does not describe the packet format, error checking or resending of lost data. Look in the README of each version or the source.
- No speed, error rate, memory use or interrupt time figures are given in the main README.
- The files are named encrypt and decrypt, but the main README describes only data transport and claims no security.
- The main README gives no build commands and names no example project for a specific board.
- The license is AGPL-3.0, a copyleft license. Read its source-sharing terms before putting this code in a robot codebase you want to keep private.
- The author calls it research code that may change often and disclaims fitness for any particular purpose. The last listed change is 2023-10-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
