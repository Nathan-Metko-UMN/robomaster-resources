# RP_Log_CBoard: RP_Log error logging ported to the RoboMaster C board (STM32F407)

<!-- source: https://github.com/Sering-Hong/RP_Log_CBoard -->
<!-- section: embedded/tools -->
<!-- about: Port of the RP_Log error logger to the RoboMaster C board: sends text logs by UART DMA to an STM32F103 board that timestamps them onto a TF card. -->

Port of the open-source RP_Log logger to the RoboMaster C board, by GitHub user Sering-Hong (team not stated). The C board sends text logs over UART; an external STM32F103 logger board adds RTC time and writes them to a TF card. The author reports it passed on real hardware as of 2026-11-11.

[Repository](https://github.com/Sering-Hong/RP_Log_CBoard) · C · license: MIT · last change 2026-11-11

## What you need

- RoboMaster Development Board Type C (STM32F407)
- RP_Log logger board (STM32F103); its hardware project is only in the upstream repository
- Logger firmware `TF_Log.elf` from https://github.com/20141228-EC/RP_Log
- TF card formatted as FAT32
- CR1220 coin cell for the logger board
- Crossed 4-wire cable between C board UART2 and logger VRTG port (not straight-through)
- Keil uVision (`UV4.exe`) with ARMCC 5.06u7
- Python for `tools/verify_log.py` (version not stated)
- Optional: mingw gcc for the PC simulation in `host_check/`

## Build and run

1. Get `TF_Log.elf` from the upstream RP_Log repository and flash it to the logger board. Insert a FAT32 TF card and a CR1220 cell.
2. Wire C board port UART2 (USART1 in software) to logger VRTG: pin 4 (5V) to V, pin 2 (TXD, PA9) to R, pin 3 (GND) to G. Pin 1 (RXD, PB7) to T is optional.
3. Disconnect motors and ESCs from the C board before flashing.
4. Open `CBoard_Project/MDK-ARM/My_C.uvprojx` in Keil, then build and flash. The output is `MDK-ARM/My_C/My_C.hex` inside `CBoard_Project/`.
5. Or build in PowerShell: `& '<Keil>\UV4\UV4.exe' -b CBoard_Project\MDK-ARM\My_C.uvprojx -t My_C -j0 -o build.log`. Check that `build.log` ends with `0 Error(s)`.
6. Power the C board. The test ends after about 5 s, then one `HB` line is sent every second.
7. Power off, move the card to a PC and run `python tools/verify_log.py "<card drive>/xxx.LOG"`. Exit code 0 and a printed `PASS` mean success.

## Where things are

| Path | What is there |
|---|---|
| `firmware/rp_log_port.c` | C board serial backend (with matching .h): static buffer plus DMA transmit |
| `firmware/RP_Log.c` | Upstream logging library (with matching .h) with critical-section patches marked in comments |
| `firmware/rp_log_test.c` | C board test program (with matching .h); does not drive motors, servos or PWM |
| `CBoard_Project/MDK-ARM/My_C.uvprojx` | Keil project, ready to build and flash |
| `tools/verify_log.py` | Pass/fail checker for serial captures or .LOG files from the card |
| [`host_check/`](https://github.com/Sering-Hong/RP_Log_CBoard/tree/main/host_check) | PC simulation, including `demo_readme_dma.c`, which reproduces the upstream DMA corruption |
| `firmware/RP_Log_LICENSE.txt` | Upstream MIT license text |

## Good to know

- A straight-through cable connects 5V to GND. Follow the pin table, not the connector order.
- Upstream `RP_Log_Work` hands a stack buffer to DMA, which garbles logs. The port copies each entry to a static buffer first.
- Upstream puts a failed send back at the end of the queue, which breaks log order. The port leaves entries in the queue while the UART is busy.
- The upstream ring buffer has no lock, so logging from several tasks may corrupt it. The port adds PRIMASK critical sections, which briefly mask interrupts.
- The optional RXD wire carries output from the logger's CH343 chip: anything a PC sends over Type-C is forwarded to the C board. Logging works without it.
- Time setting and coin-cell timekeeping are reported as verified. The README gives no baud rate, throughput, buffer size or maximum log rate.
- The README does not explain how to add the library to an existing robot project or show the logging calls. Read `firmware/rp_log_test.c` and `firmware/rp_log_port.c` for that.
- The build gives 13 warnings, which the author attributes to old template files. The port is based on upstream commit `3cb0b308`; check upstream for later fixes.
- New code and the upstream library are MIT. ST and FreeRTOS code in `Drivers/` and `Middlewares/` keeps its own licenses.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
