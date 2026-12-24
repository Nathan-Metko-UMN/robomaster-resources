# Serial, DMA and RTOS: common problems

Firmware problems on STM32 robot boards: UART, DMA, SPI, live plotting, Keil, CubeMX and FreeRTOS. If data is missing, check the wiring, cable and USB-serial adapter before you change code.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [UART and referee data](#uart-and-referee-data) · [Tasks and runaway robots](#tasks-and-runaway-robots) · [Live plotting and tuning](#live-plotting-and-tuning) · [Keil errors](#keil-errors) · [Compiler 6 and C++](#compiler-6-and-c) · [SPI, DMA and SD card](#spi-dma-and-sd-card) · [Toolchain and learning](#toolchain-and-learning)

## UART and referee data

**Referee system data loses packets, fails CRC or arrives with several frames stuck together.**  
Do not treat one UART idle interrupt as one frame: frames can arrive joined, and on 2018 firmware 2.0.3.33 a frame could pause midway. Receive by DMA with both the idle and DMA full interrupts and copy the bytes into a circular queue. Then rebuild frames from the 0xA5 start byte, data_length, CRC8 and CRC16. You can port the unpacking and CRC code from the official RoboMaster source. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/4475), [2](https://bbs.robomaster.com/article/4157)</sub>

**No data or garbage on a UART. How do I check that the board really sends and receives?**  
Use a USB-serial adapter (CH340, CP2102, FT232): GND to GND, board TX to adapter RX, board RX to adapter TX, same baud rate. A wrong connection gives no error and the port still opens. If you see garbage, switch the terminal to hex display for raw bytes, or change the text encoding. With no adapter, check the RXNE and TC flags in the debugger. <sub>tested; 2016 to 2022 · threads [1](https://bbs.robomaster.com/article/9042), [2](https://bbs.robomaster.com/article/7181), [3](https://bbs.robomaster.com/article/2527), [4](https://bbs.robomaster.com/article/2523)</sub>

**Auto-aim data vanishes or comes and goes, but the control board's TX LED is lit.**  
If the RX LED on the USB-serial adapter stays dark, swap the adapter or its cable first. Two teams fixed this fault by replacing the adapter; one was a CH340. Serial cables also work loose, so secure and protect the connector and carry a spare adapter. <sub>tested; 2021 · thread [1](https://bbs.robomaster.com/article/8393)</sub>

**Serial data from the control board reaches the Linux onboard computer seconds late.**  
Old bytes are probably piling up in the receive buffer, so you read stale data. Call ioctl(fd, FIONREAD, &bytes) to get the number of waiting bytes, read one frame, call it again, then read away what is left. Limit that last read to the size of your array. <sub>2018 · thread [1](https://bbs.robomaster.com/article/4571)</sub>

**How do I send many UART packets without blocking or mixing data from several FreeRTOS tasks?**  
Use one send function per link. If the port is busy, queue the packet and send it from the transmit-complete interrupt or a timer. Tasks that write bytes into one shared FIFO can mix data, so give each packet its own buffer, queue only its address and let one send task wait on the queue. A 21-byte frame takes about 1.82 ms at 115200 baud, so blocking sends are costly. <sub>2024 · thread [1](https://bbs.robomaster.com/article/9686)</sub>

**The robot runs normally only while a serial cable is plugged in.**  
Suspect your serial code before the board. Disable the UART interrupt and test again with the cable unplugged. In the reported case the robot ran normally once the serial code was commented out. The exact root cause was not found. <sub>2018 · thread [1](https://bbs.robomaster.com/article/4139)</sub>

## Tasks and runaway robots

**The robot spins or drives off and ignores the remote. How do we prevent it?**  
Add offline detection for every CAN and serial device, check that received values are plausible, and stop motor output when a device goes offline. Add a watchdog for program crashes and secure the wiring. Usual causes are an offline gyro, bad remote values, loose wires or crashed code. For tests, use an emergency stop, a wireless relay that cuts the power, or a tether. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5866)</sub>

**One FreeRTOS task keeps getting preempted. How should we set priorities?**  
Give the important tasks higher priority. Then look for tasks that use a lot of CPU time and optimize them: a DJI engineer said most RoboMaster robot tasks need little CPU time, so a starved task points to a heavy one elsewhere. <sub>staff; 2020 · thread [1](https://bbs.robomaster.com/article/6909)</sub>

## Live plotting and tuning

**How can I plot and change STM32 variables live through the debug probe?**  
VarScope (github.com/Wheat-001/VarScope) plots with DAPLink, CMSIS-DAP or ST-Link; it needs an .elf with debug info and OpenOCD. Link Scope (gitee.com/skythinker/link-scope) also edits values and supports J-Link, but samples at about 100 Hz and cannot run with the IDE. HSS_DataVisualizer (GitHub: DigitalAllianceStudio) edits too, via J-Link: V9 did 10 variables at 1 kHz, OB about 5 at 50 Hz. <sub>tested; 2019 to 2026 · threads [1](https://bbs.robomaster.com/article/1883433), [2](https://bbs.robomaster.com/article/814519), [3](https://bbs.robomaster.com/article/8780), [4](https://bbs.robomaster.com/article/5737)</sub>

**How can I flash or tune a moving robot without a debug cable?**  
For Keil, use a wireless DAPLink. Ozone supports DAPLink only in V3.24 32-bit, which often freezes, so use a J-Link type probe there. HKUST's open design (github.com/hkustenterprize/RM2025-Wireless-JLink) costs about 30 yuan, range 5-10 m; its 4-wire SWD pin order is reversed. You can also run J-Link GDB Server on a small Linux board (tested: J-Link V9 with RK3506; V11 and newer did not work in 2025). <sub>tested; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/814519), [2](https://bbs.robomaster.com/article/779451), [3](https://bbs.robomaster.com/article/4477)</sub>

**Which serial tool can plot variables as waveforms?**  
Several users recommend VOFA. Serial Debug Assistant from the Microsoft Store also works: send text lines as name=value followed by \r\n and it plots them, but plotting needs the paid version. A transparent wireless serial module lets you do this on a moving robot. <sub>2018 to 2022 · threads [1](https://bbs.robomaster.com/article/8780), [2](https://bbs.robomaster.com/article/7597), [3](https://bbs.robomaster.com/article/7791), [4](https://bbs.robomaster.com/article/4477)</sub>

## Keil errors

**Keil says no J-Link was detected, but I use an ST-Link.**  
The project is still set to J-Link. Select ST-Link in the project's Debug options and make sure its driver is installed. If the error stays, open the Utilities tab: the flash programmer can be set separately there. Changing it in Utilities fixed the reported case. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/8784)</sub>

**Keil gives a flash download error or does not build the official infantry code.**  
In the download settings, select the 1 MB flash algorithm. If it is not in the Add list, the device pack is missing it. If downloads start and then fail, update Keil MDK: going from 5.14 to 5.36 fixed one case. For build errors, tick C99 Mode or add --c99 to Misc Controls. Constant beeping after flashing is gimbal calibration, not a fault. <sub>tested; 2016 to 2021 · threads [1](https://bbs.robomaster.com/article/8632), [2](https://bbs.robomaster.com/article/2520)</sub>

**Keil builds of an STM32H7 project take 20 s or more. How do I speed them up?**  
Switch the compiler from V5 to ARMCLANG V6. On one DM-MC02 (STM32H723) project the build went from over 20 s to under 2 s. If V6.16 gives build errors, try adding -xc -std=c99 to the compiler options; newer projects may not need it. Projects with FreeRTOS need extra adaptation for V6. <sub>2024 · thread [1](https://bbs.robomaster.com/article/54137)</sub>

## Compiler 6 and C++

**Arm Compiler 6 reports __weak errors in the STM32 HAL.**  
Add #define __weak __attribute__((weak)) to a user code section of main.h. The library files include main.h, so this covers all uses. Do not edit the HAL files, because CubeMX overwrites changes made outside user code sections. <sub>2018 · thread [1](https://bbs.robomaster.com/article/3878)</sub>

**Interrupts are never entered after I switch a CubeMX project to C++. How do I get full C++11 in Keil?**  
Wrap the contents of stm32f4xx_it.c in extern "C" { }, with the opening and closing parts in user code sections so CubeMX keeps them. The startup file looks for C symbol names, and C++ changes them. For full C++11 in Keil, use Arm Compiler 6 (MDK 5.20 or newer), turn off Use MicroLIB and choose a GNU mode such as gnu99 for C files. <sub>2017 to 2018 · thread [1](https://bbs.robomaster.com/article/3878)</sub>

## SPI, DMA and SD card

**IMU processing got slower on an STM32H723 after I moved the SPI read to DMA.**  
Check two things: whether chip select switches in step with the DMA transfer, since a delay adds waiting time, and where the DMA buffers are. The developer had to place them in the RAM at 0x24000000, which they said runs at only 200 MHz. Measure before and after each change. This was the developer's analysis, not a proven fix. <sub>2024 · thread [1](https://bbs.robomaster.com/article/18269)</sub>

**Can I log referee system data to an SD card from the type C board?**  
Yes. Connect an SD card module to the free SPI2 port and port an SD driver plus FATFS. This worked in bare-metal code with Kingston 8, 16 and 32 GB cards. Start with plain SPI: two other users were still stuck with DMA, one of them with FreeRTOS. Generating FATFS in CubeMX and replacing the diskio.c functions was suggested but not tested. <sub>tested; 2023 · thread [1](https://bbs.robomaster.com/article/9344)</sub>

## Toolchain and learning

**Should we use HAL or the Standard Peripheral Library?**  
Use HAL for team code: CubeMX generates it, it ports easily, and ST no longer updates the standard library. H7 chips such as the one on the DM-MC02 have no standard library at all. HAL is larger and slower, so use LL next to it where speed or size matters. Some users still advise learning the standard library first, because it is closer to the registers. <sub>2017 to 2024 · threads [1](https://bbs.robomaster.com/article/9267), [2](https://bbs.robomaster.com/article/54137), [3](https://bbs.robomaster.com/article/3554)</sub>

**How can I write, build and debug STM32 code in VS Code instead of Keil?**  
Easiest start: the EIDE plugin plus CubeMX. If EIDE reports missing headers, add the new folder under Project Resources. With no Keil at all, use CubeMX, Makefile or CMake, arm-gcc, OpenOCD and cortex-debug. GCC is free and cross-platform, but its output is larger. Some users find debugging better in Keil and use VS Code only as the editor. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/54963), [2](https://bbs.robomaster.com/article/9343), [3](https://bbs.robomaster.com/article/6464)</sub>

**Is there a documented open-source framework that new members can learn from?**  
Hunan University's basic_framework: gitee.com/hnuyuelurm/basic_framework. It has bsp, module and application layers, a document for each module and setup guides. It builds without Keil on Linux, Windows and macOS. The example is an infantry robot with one or two boards. To adapt it to a new robot, edit the macros in application/robot_def.h. <sub>2023 · threads [1](https://bbs.robomaster.com/article/9272), [2](https://bbs.robomaster.com/article/9267), [3](https://bbs.robomaster.com/article/9426), [4](https://bbs.robomaster.com/article/9384)</sub>
