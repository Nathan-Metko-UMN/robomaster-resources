# Code tour: LibXR: C++20 hardware and OS abstraction library, WEILAI (Qingdao University)

<!-- source: https://github.com/xrobot-org/libxr -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 library that lets the same embedded code run on STM32, CH32, ESP32, HPMicro, MSPM0, Linux and Webots, with common driver, thread, timer and messaging classes. -->

A library, not a robot program. It gives the same threads, timers, UART, SPI, CAN and messaging classes on STM32, CH32, ESP32, HPMicro, MSPM0, Linux and Webots. It has a large automatic test suite. This tour is based on 50 of its source files; most drivers were not seen.

[Repository](https://github.com/xrobot-org/libxr) · WEILAI (Qingdao University) · license: Apache-2.0 · commit `5161373` of 2026-10-11 · [README notes](../repos/xrobot-org-libxr.md)

## How it runs

1. Build: `cmake/config.cmake` lowercases `LIBXR_SYSTEM` and `LIBXR_DRIVER`, includes the matching `system/` and `driver/` `CMakeLists.txt`, and sets the print, log and scalar options as compile definitions on the library target.
2. Start-up: the application creates a timebase (README: `STM32TimerTimebase` in `driver/st/`), then calls `LibXR::PlatformInit()`. In `system/threadx/libxr_system.cpp` this asserts that the timebase is ready and stores the timer thread priority and stack size.
3. Host start-up: in `system/linux/libxr_system.cpp`, `PlatformInit()` creates `STDIO::read_` and `STDIO::write_` with 4096-byte queues and starts the threads `StdiThread` and `StdoThread`.
4. Driver creation: `STM32CAN(hcan, queue_size)` in `driver/st/stm32_can.cpp` stores itself in `STM32CAN::map`, sets an accept-all filter, starts the peripheral and enables the RX, TX and error interrupts.
5. Subscribe: application code holds a `CAN&` and calls `Register(cb, type, mode, start, end)`. `src/driver/can.cpp` allocates a `Filter` node and adds it to the lock-free list for that frame type.
6. Receive: the HAL FIFO callbacks in `driver/st/stm32_can.cpp` call `ProcessRxInterrupt()`, which builds a `ClassicPack`. `CAN::OnMessage()` in `src/driver/can.cpp` then runs every callback whose filter matches, inside the interrupt.
7. Send: `AddMessage()` puts the frame in `tx_queue_` and calls `TxService()` in `driver/st/stm32_can.cpp`. It fills the free mailboxes, keeps one frame for retry, and runs again on each mailbox-complete interrupt.
8. Bus errors: `ProcessErrorInterrupt()` in `driver/st/stm32_can.cpp` reads the `ESR` register and publishes a frame of `Type::ERROR` whose ID is an `ErrorID`, such as `CAN_ERROR_ID_BUS_OFF`.
9. Fatal errors: a failed `REQUIRE` calls `libxr_fatal_error()` in `src/libxr.cpp`. Outside an interrupt it prints the file and line, runs the registered fatal callback, sleeps 500 ms and repeats.

## Read in this order

| File | What is there |
|---|---|
| [`src/libxr.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/libxr.hpp) | Umbrella header for the core, system, structure and messaging parts. Peripheral classes such as `can.hpp` are included separately. |
| [`cmake/config.cmake`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/cmake/config.cmake) | System and driver selection, and the defaults of the print, log and scalar options. |
| [`src/core/libxr_def.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/core/libxr_def.hpp) | `ErrorCode`, `ASSERT`, `DEV_ASSERT`, `REQUIRE`, alignment constants, `ContainerOf`. |
| [`src/core/libxr_cb.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/core/libxr_cb.hpp) | `Callback`, `Create()` and `CreateGuarded()`: a function plus one bound argument. Used for CAN subscriptions, among others. |
| [`src/core/rw/`](https://github.com/xrobot-org/libxr/tree/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/core/rw) | `ReadPort`, `WritePort`, read and write operations, `STDIO`. Only the umbrella header `libxr_rw.hpp` was seen. |
| [`src/driver/can.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/driver/can.hpp) | Abstract `CAN` and `FDCAN` classes, frame structs, filter modes, bit timing and error IDs. |
| [`src/driver/can.cpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/driver/can.cpp) | Subscription and frame dispatch shared by all CAN drivers. |
| [`driver/st/stm32_can.cpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/driver/st/stm32_can.cpp) | STM32 bxCAN driver on the HAL. A good first example of a complete driver. |
| [`driver/ch/ch32_can.cpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/driver/ch/ch32_can.cpp) | CH32 CAN driver with the same design on the WCH standard peripheral library. |
| [`system/`](https://github.com/xrobot-org/libxr/tree/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/system) | One folder per system: `none`, `freertos`, `threadx`, `linux`, `webots`, `webasm`. Start with `libxr_system.cpp` in each. |
| [`system/webots/libxr_system.cpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/system/webots/libxr_system.cpp) | Webots start-up and the thread that steps the simulation and waits for `REALTIME` threads to park. |
| [`src/driver/power.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/driver/power.hpp) | `PowerManager`: reset, shutdown, bootloader entry, and the terminal command `power`. |
| [`src/core/print/format_protocol.hpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/core/print/format_protocol.hpp) | Print feature switches and the bytecode that compile-time format strings become. |
| [`src/utils/`](https://github.com/xrobot-org/libxr/tree/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/src/utils) | Utilities such as `serialized_service.hpp`. The other files here were not seen. |
| [`test/automatic/main.cpp`](https://github.com/xrobot-org/libxr/blob/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/test/automatic/main.cpp) | List of all automatic tests. `--case NAME` runs one. The test folders also serve as usage examples. |
| [`test/manual/driver/`](https://github.com/xrobot-org/libxr/tree/5161373dbe6d9d9fb1904d90e0ebd4344a44047a/test/manual/driver) | Hardware tests for ADC, CAN, DAC, flash, GPIO, I2C, PWM, SPI and UART. |

## To run it on your robot

- Platform: set `LIBXR_SYSTEM` and `LIBXR_DRIVER` in your own `CMakeLists.txt` before `add_subdirectory(libxr)`. The values are folder names under `system/` and `driver/`. When cross compiling, no system is chosen for you.
- Board objects: replace the lines that create the timebase and drivers, for example `STM32CAN(hcan, queue_size)`. Code that uses `CAN&` or `UART&` stays the same. The separate tool LibXR_CppCodeGenerator generates them for STM32CubeMX.
- CAN speed on STM32: `Init()` keeps the HAL timing. To change it, pass `bit_timing` to `SetConfig()` in `driver/st/stm32_can.cpp`. Zero `brp`, `phase_seg2` or `sjw` keeps the old value; `prop_seg` plus `phase_seg1` is kept only if both are zero.
- CAN speed on CH32: call `SetConfig()` with all five `bit_timing` fields nonzero. `driver/ch/ch32_can.cpp` leaves the peripheral in initialization mode until then.
- CAN IDs: no motor or device IDs appear in the files seen. Pass your own ID range or mask to `CAN::Register()` (`src/driver/can.hpp`).
- Math type: `LIBXR_DEFAULT_SCALAR` defaults to `double` in `cmake/config.cmake`. Consider `float` on a chip whose FPU is single precision only.
- Timer thread: pass the priority and stack size to `PlatformInit()`. Defaults are 2 and 512 on ThreadX, 2 and 65536 on Linux and Webots. The bare-metal version takes no arguments.
- Simulation: on a Linux host, set the CMake variable `WEBOTS_HOME` and leave `LIBXR_SYSTEM` unset to select the Webots layers. `PlatformInit()` in `system/webots/libxr_system.hpp` takes the robot pointer and `sim_flow_rate` (default 1.0).

## Worth reusing

- `src/utils/serialized_service.hpp`: merges events from threads and interrupts so that one caller at a time runs the handler. Needs only `std::atomic` and the assert header.
- `src/core/libxr_cb.hpp`: small callback type with one bound argument and an `in_isr` flag. Needs `libxr_def.hpp` and heap allocation at start-up.
- `src/structure/double_buffer.hpp` and `.cpp`: active and pending buffer handling for DMA or USB. Needs `RawData`, `Memory::FastCopy` and the assert header.
- `TxService()` in `driver/st/stm32_can.cpp`: lock and pending-flag pattern for sending CAN frames from threads and interrupts. Needs `SlotPool` and the STM32 HAL.
- `src/driver/usb/device/gsusb/gs_usb_protocol.hpp`: constants and packed structs of the gs_usb USB-to-CAN protocol. Needs only the packing macros in `libxr_def.hpp`.
- `driver/mspm0/mspm0_power.cpp`: MSPM0 bootloader entry with documented workarounds for chip errata. Needs TI DriverLib and `__StackTop` from the linker script.

## Watch out

- No robot code was seen: no motor protocol, gimbal, chassis or referee system code. The README points to a separate project, XRobot, for reusable modules.
- CAN callbacks run inside the receive interrupt. The STM32 and CH32 drivers accept every frame and filter in software, so keep callbacks short and never block in them.
- `STM32CAN::SetConfig()` stops CAN before it checks the timing values. After `ARG_ERR`, CAN stays stopped with RX and TX interrupts off. ST's HAL normally rejects a second stop, so call `HAL_CAN_Start()` before you retry with valid values.
- The STM32 and CH32 `SetConfig()` never read `bitrate` or `sample_point`. Only `bit_timing` and `mode` take effect.
- The `STM32CAN` constructor ignores the result of `Init()`, so a failed filter setup or start is silent.
- `ASSERT` checks nothing unless `LIBXR_DEBUG_BUILD` is defined. `REQUIRE` always checks. In an interrupt, `libxr_fatal_error()` writes to address 0 without running your callback, so do not rely on it to stop motors.
- In `FilterMode::ID_MASK`, `start_id_mask` is the mask and `end_id_mask` is the value to match. The default mode is `ID_RANGE` over all IDs.
- By default, printing 64-bit integers, pointers and scientific notation is off, and `double` values print at `float` precision. Change this with the `LIBXR_PRINT_*` options in `cmake/config.cmake`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
