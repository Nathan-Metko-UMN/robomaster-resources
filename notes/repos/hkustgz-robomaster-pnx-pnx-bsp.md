# pnx_bsp: C++ peripheral layer for STM32 H723 and F407 boards, PNX (HKUST Guangzhou)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_bsp -->
<!-- section: embedded/drivers -->
<!-- about: C++ peripheral layer over CubeMX/HAL with ThreadX and USBX for H723 MC02 and F407 C boards, covering CAN FD, USART, SPI, ADC, PWM and USB serial; needs separate board and libs targets. -->

A C++ board support layer over CubeMX/HAL with ThreadX and USBX, by team PNX. It gives robot firmware one interface for ADC, SPI, USART, CAN, GPIO, PWM, cycle timing and USB serial. Both boards compile and link; the README says hardware tests are still needed.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_bsp) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: MIT · last change 2026-11-21

## What you need

- H723 MC02 board or F407 C board (CBoard)
- CubeMX-generated project for the board, including HAL, ThreadX and USBX
- Separate `board` CMake target (generated code plus board wrapper)
- Separate `libs` CMake target
- CMake with presets `h723_mc02` and `f407_cboard`, defined outside this repository's listed files

## Build and run

1. Place this code in a parent firmware project that supplies the `board` and `libs` targets, `boards/cubemx/<BOARD>` and `boards/wrapper/<BOARD>`. The wrapper's `src/init.cpp` holds `main()`, which calls `tx_kernel_enter()`.
2. Link the `bsp` INTERFACE target from `CMakeLists.txt`. It collects each module's headers and sources and picks `fdcan.cpp` for H723 or `bxcan.cpp` for F407.
3. Exclude four generated files: `AZURE_RTOS/App/app_azure_rtos.c`, `Core/Src/app_threadx.c`, `USBX/App/app_usbx_device.c`, `USBX/App/ux_device_cdc_acm.c`. The BSP replaces them.
4. Implement `extern "C" void app_start()` and create threads and sync objects there. The scheduler is not running yet, so do not block or use USB transfers in it.
5. Initialize modules as needed: `init(config)` for ADC and CAN, `init(config, mode)` for USART, `init()` for DWT. SPI, GPIO and PWM only need their CubeMX setup. USB starts automatically.
6. For H723, run from the root of the parent project that holds the presets: `cmake --preset h723_mc02`, then `cmake --build --preset h723_mc02 --clean-first`.
7. For F407, run there `cmake --preset f407_cboard`, then `cmake --build --preset f407_cboard --clean-first`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_bsp/blob/main/README.md) | Chinese documentation: interfaces, buffer rules, startup order, examples |
| [`CMakeLists.txt`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_bsp/blob/main/CMakeLists.txt) | Defines the `bsp` INTERFACE target and selects the CAN source per board |
| `bsp/include/bsp.hpp` | Conversion from HAL status to the common status type |
| `can/include/bsp_can.hpp` | Shared interface for classic CAN and CAN FD |
| `usart/include/bsp_usart.hpp` | Blocking or DMA transmit, receive-to-idle, line settings |
| `spi/include/bsp_spi.hpp` | Blocking, interrupt and DMA transfers, one-way or full duplex |
| `adc/include/bsp_adc.hpp` | Polling, interrupt and DMA sampling, plus calibration |
| `pwm/include/bsp_pwm.hpp` | Header-only duty, period and pulse width control |
| `gpio/include/bsp_gpio.hpp` | Header-only pin read, write, toggle and active-level logic |
| `dwt/include/bsp_dwt.hpp` | Header-only cycle counter, microsecond timeline and busy-wait delays |
| `usb/include/bsp_usb.hpp` | USB CDC ACM read, write, connection state and receive callback |
| `threadx/src/bsp_threadx.cpp` | ThreadX application entry, USBX startup and USB receive thread |

## Good to know

- Not standalone: the board files, `libs` and CMake presets the README relies on are not in the top-level listing. The README does not link the parent project or explain how to obtain them.
- The README gives no flashing steps, toolchain name or version numbers. It says USB enumeration, real transfers, hot-plugging and peripheral timing still need testing on a board.
- H723 DMA buffers must be in D1 RAM via `RAM_D1_BSS`. Startup code does not zero that section, so fill buffers before sending. F407 buffers use normal SRAM, never CCM. The driver handles cache maintenance.
- CAN bit rate, timing, FIFOs and message RAM are set in CubeMX. Frames carry up to 8 bytes (classic) or 64 bytes (FD, H723 only). At most 8 receive callbacks, changed only before init or after a successful `stop()`.
- After CAN bus-off, an application thread must call `restart()`; `err_sem()` provides the error semaphore. On F407, bus-off notice needs the SCE interrupt enabled in CubeMX.
- CAN and USART receive callbacks run in interrupts and must not block. USART DMA transmit copies into a 256-byte internal buffer, and an overlapping send returns `busy`.
- USB is full-speed CDC ACM with PCD DMA off and 16 KiB of static USBX memory. The receive thread has a 2048-byte stack, priority 10 and 20 ms timeout. Direct `read()` lengths must be multiples of 64 bytes.
- ADC is enabled only in the H723 board configuration, with one channel at rank 1. After an interrupt or DMA run ends, even in error, call `stop_it()` or `stop_dma()` before restarting. There is no separate external interrupt (EXTI) module.
- An `ok` result from an asynchronous call means only that it started; check state, callback or notification for completion. The application must serialize foreground calls to the same peripheral. MIT license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
