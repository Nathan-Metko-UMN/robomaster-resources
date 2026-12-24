# STM32F1 bootloader tutorial: updating firmware from a TF card over SDIO (2016)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2016 tutorial on writing an STM32F1 bootloader that updates firmware from a BIN file on a TF card, using SDIO, FatFs and Keil. -->

A 13-page beginner tutorial dated January 2016, shared through a RoboMaster post. It shows how to write an STM32F1 bootloader that reads a BIN file from a TF (microSD) card and flashes it. No team is stated. It uses the old standard peripheral library and Keil MDK, so newer chips need changes.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112932mz0euhx2x8ut8mle.attach/%E6%89%8B%E6%8A%8A%E6%89%8B%E6%95%99%E4%BD%A0%E5%86%99STM32%E7%9A%84bootloader%28SDIO%E8%AF%BB%E5%8F%96TF%E6%9B%B4%E6%96%B0Bootloader%29.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 13 pages · Not stated

## Key points

- The bootloader is a full program with its own main function and vector table. It copies the new BIN file to a fixed flash address, sets the vector table and main stack pointer, then jumps to the new program's reset vector.
- Hardware limit: the author says only STM32 parts with 100 or more pins have SDIO. The example chip is a VCT6 with flash from 0x08000000 to 0x08040000 (256 KB).
- The TF card must be formatted as FAT32 with an allocation unit size of 2048. The SDIO interrupt handler also has to be added to stm32f10x_it.c.
- File access uses FatFs 9. Only ff.c and the disk I/O file go into the project, and you write the disk I/O layer yourself. The bootloader opens APP.bin in the card's root directory as read-only.
- Flash rules: unlock the flash and erase the target page before writing. Each write is at least 16 bits and fills two byte addresses, so keep write addresses even.
- A BIN file is raw program data with no addresses, while a HEX file carries addresses and must be converted as it is written. The first 32 bits of the BIN are the main stack pointer and the next 32 bits are the reset vector.
- Check the bootloader's size in the Keil map file before placing the application. The author's ends near 0x08004C48, so the application starts at 0x08010000 with size 0x30000, which leaves a wide margin.
- The application project needs two changes in Keil: set IROM1 to the new start and size, and add a post-build fromelf command that turns the AXF file into APP.bin. If you rename the BIN, change the name in the bootloader too.
- The text describes no checksum, version check or fallback if an update fails. Add these before using the method on a competition robot.

## Where to look

| Pages | Topic |
|---|---|
| 1 | What a bootloader does and the basic principle |
| 2-3 | SDIO wiring, TF card format, interrupt handler |
| 4-6 | FatFs 9 porting and the file calls used |
| 7-8 | Flash erase and write rules, library functions |
| 9-10 | Bootloader flow, BIN versus HEX, checking size in the map file |
| 11-12 | Application project settings and BIN generation in Keil |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
