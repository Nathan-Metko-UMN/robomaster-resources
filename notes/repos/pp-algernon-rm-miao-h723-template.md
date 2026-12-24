# RM Miao H723 Template: STM32H723 starter firmware for Damiao MC02, PRIME (WHUT), 2026

<!-- source: https://github.com/PP-Algernon/RM_Miao_h723_Template -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 starter firmware for the Damiao MC02 board with FreeRTOS, motor, IMU and remote drivers, and DMA and cache notes, from PRIME's 2026 engineer robot. -->

Starter firmware for writing RoboMaster robot code on the Damiao MC02 board, extracted from the 2026 engineer robot code of team PRIME, Wuhan University of Technology. It supplies board support, motor, IMU and remote drivers plus FreeRTOS task skeletons, not a finished robot program.

[Repository](https://github.com/PP-Algernon/RM_Miao_h723_Template) · C · PRIME (Wuhan University of Technology) · 2026 · license: not stated · last change 2026-08-05

## What you need

- Damiao MC02 controller board (STM32H723VGT6, run at 550 MHz)
- Debug probe such as ST-Link or DAP-Link
- STM32CubeCLT (includes arm-none-eabi-gcc)
- CMake and Ninja
- OpenOCD for flashing and debugging
- STM32CubeMX to edit pins, clocks and DMA in `miao.ioc`
- CLion (the author's IDE)
- Supported motors: DJI, Damiao, HighTorque
- Supported operator input: DJI VT03 video link, DT7 remote

## Build and run

1. Install STM32CubeCLT, OpenOCD and CLion. The README gives no install commands.
2. Open the repository root in CLion as a CMake project and use the GCC cross-compile toolchain file in `cmake/` with the Ninja generator.
3. Build the project. The output is `miao.elf`; the README says build products (.elf, .hex, .bin) go in `build`.
4. Flash and debug from CLion through OpenOCD with an ST-Link or DAP-Link. `stm32h723.cfg` in the root appears to be the OpenOCD configuration.
5. Change pins, clocks, DMA or MPU regions by editing `miao.ioc` in STM32CubeMX and regenerating.
6. Put your own code in `Application`, `Boards` or `Device`, then reload CMake. New `.c` files and include folders are picked up automatically. The README does not mention `.cpp` files here, so check `CMakeLists.txt`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/readme.md) | Chinese guide to layout, toolchain, memory regions, MPU, cache, FDCAN, VT03 and referee system |
| [`Application/controller/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Application/controller) | Remote control task, ROS and ROS 2 control tasks, CRC and ring buffer code |
| [`Boards/Scr/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Boards/Scr) | Board support code: FDCAN (`bsp_fdcan.c`, classic CAN and CAN FD), serial, flash, DWT and light |
| [`Device/DaJIang/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Device/DaJIang) | DJI motor driver |
| [`Device/DaMiao/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Device/DaMiao) | Damiao motor driver and control functions |
| [`Device/HighTorque/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Device/HighTorque) | HighTorque motor driver, unit conversion and control functions |
| [`Device/VideoTransmission/imgtrans_control.c`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/Device/VideoTransmission/imgtrans_control.c) | VT03 video link driver over serial |
| [`Device/RemoteController/remote_control.c`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/Device/RemoteController/remote_control.c) | Remote controller driver (DT7) |
| [`Device/imu/`](https://github.com/PP-Algernon/RM_Miao_h723_Template/tree/main/Device/imu) | BMI088 IMU driver |
| [`Device/laser/MTF01.c`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/Device/laser/MTF01.c) | Laser module driver (MTF01) |
| [`STM32H723XG_FLASH.ld`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/STM32H723XG_FLASH.ld) | Linker script with the memory regions and sections used to place DMA buffers |
| [`Core/Src/freertos.c`](https://github.com/PP-Algernon/RM_Miao_h723_Template/blob/main/Core/Src/freertos.c) | CubeMX-generated FreeRTOS setup; `main.c` is in the same folder |

## Good to know

- The author removed the overclock used in the older code this template builds on. Their tests found memory access and data copies less efficient when overclocked than at the normal 550 MHz. The README gives no figures.
- DMA and D-Cache can disagree about memory contents. The README recommends placing DMA buffers in non-cacheable D2 SRAM; buffers left in cached AXI SRAM need a cache clean or invalidate around each transfer.
- The linker excerpt in the README maps `.sram1` to `RAM`, which is AXI SRAM at 0x24000000, not the D2 SRAM1 at 0x30000000. Check section placement and MPU settings before adding a DMA buffer.
- The README's SRAM table lists 128 KB each for SRAM1 and SRAM2, but its linker excerpt gives D2 only 32 KB and D3 16 KB. Follow the linker script and the ST datasheet, not the table.
- The README describes referee system reception (serial idle interrupt with DMA, header and CRC checks), but no file in the list is named for it. Confirm the parser exists before relying on it.
- The README points to a `Note` folder with the overclock and cache tests, but the top level has none. `test-codes/` (8 files) may be its replacement; its contents were not checked.
- The README describes no chassis, gimbal or arm control code, and none appears in the visible file list. Expect to write robot control yourself. The list seen was cut off inside the CMSIS-DSP library.
- No license is stated, so reuse terms are unknown. Ask the author before redistributing. The README credits the 2025 COD-H7-Template by GrassFanWang and a 2025 engineer robot project on Gitee as its starting points.
- README task rules: in interrupts call only FreeRTOS functions ending in `FromISR`, use `vTaskDelay` instead of `HAL_Delay`, and share data through mutexes or queues. It has no wiring diagrams, CAN ID tables or written-out build commands.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
