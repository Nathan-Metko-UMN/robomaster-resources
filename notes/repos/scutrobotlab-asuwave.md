# asuwave: browser-based variable plotter and editor for STM32 boards, SCUTRobotLab

<!-- source: https://github.com/scutrobotlab/asuwave -->
<!-- section: tools/debugging -->
<!-- about: PC program in Go and Vue that plots up to 10 STM32 global variables and edits them over UART from a web browser, by SCUTRobotLab. -->

PC debugging tool by SouthChinaTiger (South China University of Technology). It plots and edits global variables of a running STM32 program over UART, shown in a web browser. It is not tied to one robot type. Releases are available. The README warns of one known bug and jokes that features are incomplete.

[Repository](https://github.com/scutrobotlab/asuwave) · Go · SouthChinaTiger (South China University of Technology) · license: GPL-3.0 · last change 2023-09-23

## What you need

- STM32 board with a free UART
- STM32CubeMX project with UART idle interrupt and DMA enabled
- Millisecond tick function, for example FreeRTOS `xTaskGetTickCount`
- PC with a web browser
- asuwave release build matching the PC's operating system and architecture

## Build and run

1. Copy the embedded files from `mcu/` into the firmware project. The README names `asuwave.c` and `asuwave.h`, but the file list has `asuwave.cpp`, `asuwave.hpp`, `SerialLineIP.cpp` and `SerialLineIP.hpp`.
2. In STM32CubeMX keep the default UART settings and enable the UART idle interrupt and DMA.
3. Call the init function once with the UART handle and a millisecond tick function: `asuwave_init(&huart1, xTaskGetTickCount);`
4. When UART data arrives, pass the receive buffer and its length to `asuwave_callback(data_buf, length)`.
5. Call `asuwave_subscribe()` from a periodic task. The README example is a FreeRTOS task with `vTaskDelayUntil` set to 10 ticks.
6. Download the latest build for your system from the GitHub Releases page and run it.
7. Open `http://localhost:8000/` in a browser, then choose the variables to plot or edit.

## Where things are

| Path | What is there |
|---|---|
| [`mcu/`](https://github.com/scutrobotlab/asuwave/tree/main/mcu) | Embedded side: asuwave and SerialLineIP C++ sources to add to the firmware |
| [`docs/protocol_serial.md`](https://github.com/scutrobotlab/asuwave/blob/main/docs/protocol_serial.md) | Serial protocol document |
| [`docs/protocol_http.md`](https://github.com/scutrobotlab/asuwave/blob/main/docs/protocol_http.md) | HTTP protocol document |
| [`docs/protocol_tcp.md`](https://github.com/scutrobotlab/asuwave/blob/main/docs/protocol_tcp.md) | TCP protocol document |
| [`docs/development.md`](https://github.com/scutrobotlab/asuwave/blob/main/docs/development.md) | Development document |
| [`docs/dir_struct.md`](https://github.com/scutrobotlab/asuwave/blob/main/docs/dir_struct.md) | Directory structure document |
| [`internal/serial/`](https://github.com/scutrobotlab/asuwave/tree/main/internal/serial) | Go serial port code, including a test port |
| [`internal/variable/`](https://github.com/scutrobotlab/asuwave/tree/main/internal/variable) | Go code for variables: type conversion, filtering, read and write, charts |
| [`internal/server/`](https://github.com/scutrobotlab/asuwave/tree/main/internal/server) | Go web server: file, option, serial and variable handlers, plus websocket |
| [`pkg/elffile/`](https://github.com/scutrobotlab/asuwave/tree/main/pkg/elffile) | Go package for ELF files, with a file watcher |
| [`src/`](https://github.com/scutrobotlab/asuwave/tree/main/src) | Vue browser interface |
| [`build.ps1`](https://github.com/scutrobotlab/asuwave/blob/main/build.ps1) | PowerShell build script; `build.sh` is the shell version |

## Good to know

- At most 10 variables can be plotted at once. Editing is limited only by the number of global variables in the firmware.
- Known problem: do not delete variables after closing the serial port. The README says this is filed as a GitHub issue.
- If a listed variable has no curve, watch the `list_addr` struct array from the asuwave embedded source and check that the variable's address is in it. For other glitches the README suggests refreshing the page.
- The README describes a C version of the embedded code (`asuwave.c`, `asuwave.h`), but the listed files are C++. The function signatures may differ from the README, so check `mcu/asuwave.hpp` first.
- The README does not explain how to build from source. The repository has `build.ps1`, `build.sh`, a `Dockerfile` and `docs/development.md`.
- The README does not state supported STM32 models, baud rate or maximum sample rate.
- The README links a demo on Heroku; whether it still works was not checked.
- License is GPL-3.0. The last repository change was 2023-09-23, and the README itself says the project went through long inactive periods.

## Known problems and fixes

- **Watched variables could not be added or removed while the serial port was closed** Commit 0a60b8e lets the variable list be edited with the port closed, and the websocket returns correct data. The chart did not refresh at that point: the code in src/components/ChartCard.vue seemed to only add series, never remove them. No chart fix is confirmed in the thread. ([issue 4](https://github.com/scutrobotlab/asuwave/issues/4))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
