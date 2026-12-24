# STM32CubeMX V4.17.0: introduction, download and installation (blog tutorial, 2016)

<!-- source: https://bbs.robomaster.com/article/5278 -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner guide to installing STM32CubeMX V4.17.0, Java and the chip support packages, with advice on HAL versus the standard library; 2016 versions. -->

A 14-page beginner install guide for ST's STM32CubeMX code generator, written by an embedded blogger, not a RoboMaster team. The text describes versions from 31 October 2016 (the file is dated 2019), so version numbers, menus and links are old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201901/02/131945vjnq767e6j6jk637.attach/STM32CubeMX%E4%BB%8B%E7%BB%8D%E3%80%81%E4%B8%8B%E8%BD%BD%E4%B8%8E%E5%AE%89%E8%A3%85.pdf) · [Forum post](https://bbs.robomaster.com/article/5278) · 14 pages

## Key points

- Advice on learning order: beginners who want to understand the hardware should start with ST's older Standard Peripheral Library, because its code traces easily down to registers. HAL code is much harder to follow.
- People already fluent in the standard library are told to learn CubeMX, which the author says may become the mainstream STM32 tool.
- What the tool does: picks the chip, resolves pin conflicts, sets up the clock tree, configures peripherals and middleware, estimates power use, and generates C start-up projects for IAR, Keil or GCC.
- V4.17.0 needs a separate Java runtime, 1.7.0_45 or newer; the guide installs 1.8.0_112. Check ST's current manual before copying this step.
- Chip support packages can be installed three ways: online through Help > Install New Libraries, from a downloaded file with From Local in the same window, or by unzipping into the repository folder.
- The author finds unzipping the most convenient. Find the repository path under Help > Updater Settings, and keep the folder name the same as the one inside the archive.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | What CubeMX is, and HAL versus the standard library |
| 2-4 | Download sources for Java, CubeMX and chip packages |
| 4-6 | Java runtime installation |
| 6-10 | CubeMX installation on Windows, brief Linux and macOS notes |
| 10-13 | Three ways to install chip support packages |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
