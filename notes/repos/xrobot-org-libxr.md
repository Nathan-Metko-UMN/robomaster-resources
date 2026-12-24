# LibXR: C++20 hardware and OS abstraction framework for MCUs and Linux (WEILAI, Qingdao)

<!-- source: https://github.com/xrobot-org/libxr -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 framework that runs the same embedded code on bare metal, FreeRTOS, ThreadX and Linux, with drivers for STM32, CH32, ESP32 and others, a USB device stack and pub-sub topics. -->

A C++20 framework that lets the same application code run on bare metal, FreeRTOS, ThreadX and Linux. It wraps threads, timers and peripherals, and adds a USB device stack, publish-subscribe topics and math tools. It is a library for any robot, not a finished robot program. Indexed under WEILAI, Qingdao University.

[Repository](https://github.com/xrobot-org/libxr) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-23 · **[Code tour](../code-tours/xrobot-org-libxr.md)**

## What you need

- Compiler with C++20 support
- CMake 3.12 or later
- MCU with a driver folder: STM32, CH32, ESP32, HPMicro or TI MSPM0; or a Linux host
- System layer: none (bare metal), FreeRTOS, ThreadX, Linux, Webots or WebAssembly
- Windows host programs: WSL or the image `ghcr.io/xrobot-org/docker-image-linux`
- Tests: Linux with `script` from util-linux

## Build and run

1. Add the source to your CMake project: `git submodule add https://github.com/xrobot-org/libxr.git libxr`
2. In `CMakeLists.txt`, choose the layers before adding the library, for example `set(LIBXR_SYSTEM FreeRTOS)` and `set(LIBXR_DRIVER st)`. The values are folder names under `system/` and `driver/`.
3. Then add `add_subdirectory(libxr)` and `target_link_libraries(${CMAKE_PROJECT_NAME} xr)`.
4. For an STM32CubeMX project, the separate tool LibXR_CppCodeGenerator can add LibXR and generate the peripheral objects.
5. In your code, create the timebase (`STM32TimerTimebase` in the STM32 example), call `LibXR::PlatformInit()`, then create driver objects such as `STM32UART`.
6. To configure the tests on Linux: `cmake -S . -B build -DLIBXR_TEST_BUILD=ON -DLIBXR_DEV_ASSERT_BUILD=ON -DCMAKE_BUILD_TYPE=Debug`
7. To build and run the tests: `cmake --build build --parallel 8`, then `ctest --test-dir build --output-on-failure --no-tests=error`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/libxr/blob/master/README.md) | Overview in Chinese and English, with code examples and the CMake option table |
| [`doc/support.md`](https://github.com/xrobot-org/libxr/blob/master/doc/support.md) | List of which peripherals are supported on each platform |
| [`src/`](https://github.com/xrobot-org/libxr/tree/master/src) | Library source, including the USB stack |
| [`src/driver/usb/README.md`](https://github.com/xrobot-org/libxr/blob/master/src/driver/usb/README.md) | XRUSB support matrix: USB device classes by platform |
| [`driver/st/`](https://github.com/xrobot-org/libxr/tree/master/driver/st) | STM32 drivers: UART, SPI, I2C, CAN, CAN FD, ADC, DAC, PWM, flash, USB, watchdog |
| [`driver/ch/`](https://github.com/xrobot-org/libxr/tree/master/driver/ch) | CH32 drivers, including CAN, SPI, UART and USB |
| [`driver/esp/`](https://github.com/xrobot-org/libxr/tree/master/driver/esp) | ESP32 drivers, including ADC, UART, USB and a Wi-Fi client |
| [`system/`](https://github.com/xrobot-org/libxr/tree/master/system) | Operating system layers, one folder per system |
| [`test/README.md`](https://github.com/xrobot-org/libxr/blob/master/test/README.md) | Test build matrix and folder layout |
| [`CMakeLists.txt`](https://github.com/xrobot-org/libxr/blob/master/CMakeLists.txt) | Top-level build file that a parent project includes |
| [`lib/Eigen/`](https://github.com/xrobot-org/libxr/tree/master/lib/Eigen) | Bundled copy of the Eigen matrix library |

## Good to know

- The README describes no RoboMaster-specific code such as referee system, motor or gimbal control. It offers general parts: a PID controller, kinematics, attitude transforms and CRC.
- Application code uses abstract classes such as `LibXR::UART`, so a move to another platform should only change the lines that create the driver objects.
- Peripheral coverage differs by platform. For example, the file list shows no CAN driver for ESP32, HPMicro or MSPM0. Check `doc/support.md` before choosing a board.
- Bare metal and WebAssembly have no threads. Software timers there are only refreshed while the program waits.
- XRUSB covers CDC-ACM serial, HID, a UAC1 microphone, GS USB (CAN adapter for Linux SocketCAN), DAPLink V1/V2 and DFU. USB controller drivers exist for STM32, ESP32-S3 and CH32.
- `LIBXR_DEFAULT_SCALAR` is `double` by default, so the math classes use double precision unless you change it. `LIBXR_NO_EIGEN` removes Eigen and the code that depends on it.
- The README gives no flashing steps, no complete example project, and no measured speed or memory use. It links to documentation at xrobot.work, which has English pages.
- Projects built from reusable modules are managed by a separate repository, xrobot-org/XRobot.
- License is Apache-2.0. The bundled Eigen copy has its own license files in `lib/Eigen/`. The last change listed is 2026-12-23.

## Known problems and fixes

- **HPM5301 build fails with RISC-V GCC 13.2.0: 'nearbyint' is not a member of 'std'** The toolchain's libstdc++ lacks std::nearbyint. Use GCC 15.2.0, as in the official XRobot HPM Docker image. Workaround that built: cmake --preset debug-flash-xip -DLIBXR_PRINT_ENABLE_FLOAT=OFF ([issue 443](https://github.com/xrobot-org/libxr/issues/443))
- **FreeRTOS: new T[0] calls pvPortMalloc(0) and halts in the malloc failed hook, seen with CDC-only USB on STM32F407** Not a real out of memory: about 54 KB of heap was free. Fixed by #265, which turns zero-size allocations into a valid request. Update if you are on commit 52cab7ba or similar. ([issue 245](https://github.com/xrobot-org/libxr/issues/245))
- **cdc_uart.hpp:183 error: no member named 'Peek' in 'LibXR::SPMCQueue<LibXR::WriteInfoBlock>'** Fixed in #200 (merge commit ad92c6fd): WritePort::queue_info_ now uses SPSCQueue, which has Peek. Update to a master that includes it. ([issue 199](https://github.com/xrobot-org/libxr/issues/199))
- **MSPM0 build error: 'sys_tick_ms' was not declared in this scope (mspm0_timebase.cpp:15)** Fixed by #221, which uses MSPM0Timebase::sys_tick_ms in GetMicroseconds(). Update to a version that includes it. ([issue 214](https://github.com/xrobot-org/libxr/issues/214))
- **Does STM32ADC support timer-triggered injected sampling for FOC current sensing?** No, and there is no current plan to add FOC peripherals. The maintainers advise writing a derived class under /User or using the vendor functions directly. ([issue 148](https://github.com/xrobot-org/libxr/issues/148))
- **Does LibXR turn on transmitter delay compensation for STM32 CAN FD at high bit rates?** Not automatically. The maintainer says the need does not depend mainly on bit rate and may add it to SetConfig later. The issue names the HAL call HAL_FDCAN_EnableTxDelayCompensation for enabling it. ([issue 251](https://github.com/xrobot-org/libxr/issues/251))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
