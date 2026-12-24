# Priority_UI: priority scheduler for referee system custom UI, RobotPilots, 2024

<!-- source: https://github.com/IsaacZH/Priority_UI -->
<!-- section: embedded/referee-ui -->
<!-- about: C library that schedules referee system custom UI elements by priority and waiting time, with a RoboMaster Type C board FreeRTOS example and porting steps. -->

C library that decides which custom UI elements go into each referee system packet, using a priority weight plus waiting time, so the operator's display refreshes faster within the limited bandwidth. It comes from RobotPilots (Shenzhen University) with a complete example project for the RoboMaster Type C board.

[Repository](https://github.com/IsaacZH/Priority_UI) · C · RobotPilots (Shenzhen University) · 2024 · license: MIT · last change 2025-03-07

## What you need

- RoboMaster Type C development board
- Serial-to-TTL adapter wired to the board's 4-pin UART (the authors used one from Shanghai Lingkong Technology)
- FreeRTOS (included in the example project)
- STM32 HAL for STM32F4 (included under `Drivers/`)
- STM32CubeMX, to open `C_Balance.ioc` and change heap size
- Keil MDK-ARM, implied by the `MDK-ARM/` folder; version not stated
- Optional: the open-source UI designer from Nanjing University of Aeronautics and Astronautics, for its serial simulation

## Build and run

1. To try the example, connect the Type C board through the serial-to-TTL adapter and view the output in the UI designer's serial simulation.
2. In `priority_ui.c`, set `send_test` to 1 to initialize the UI, then to 0 for normal updates. Change the flags in `ui.c` to switch what is shown.
3. To port, download the files from the GitHub release: `ui_protocol.c/.h`, `priority_ui.c/.h`, and `ui.c/.h` as sample application code.
4. In `ui_protocol.c`, set `UI_huart` to your referee system UART (example: `huart4`) and add your robot and client IDs to `client_info_update()`. Replace the CRC and UART send calls if your drivers differ.
5. In `priority_ui.c`, set the weights, `SEND_INTERVAL` (example: 100 ms), `PER_INIT_UI_TIMES` (usually 1) and optional `AUTO_UI_NAME_ENABLE`. Make `Init_Ui_Condition()` return true once per redraw, e.g. when the remote turns on.
6. In `ui.c`, fill `dynamic_ui_info[]` and `const_ui_info[]`. Use `MODIFY` for dynamic items that are always shown and `DELETE` for items that will be removed at times; constant items need no operation type.
7. Call `My_Ui_Init()` in `main.c` before the tasks start. Run the UI update function from a FreeRTOS task.
8. After changing an element's struct, call `Enqueue_Ui_For_Sending(&dynamic_ui_info[i])` to queue it.

## Where things are

| Path | What is there |
|---|---|
| [`Application/pack/priority_ui.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/pack/priority_ui.c) | The scheduler: lists, sorting, packet selection, sending, and its settings |
| [`Application/Protocol/ui_protocol.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Protocol/ui_protocol.c) | Referee system UI protocol: packs UI data, sets UART and robot/client IDs |
| [`Application/Control/ui.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Control/ui.c) | Sample application: defines UI elements and updates their contents |
| [`UI_Configuration_Example.md`](https://github.com/IsaacZH/Priority_UI/blob/master/UI_Configuration_Example.md) | UI configuration examples, linked from the README appendix |
| [`Application/Task/my_task.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Task/my_task.c) | FreeRTOS task code |
| [`Application/Protocol/crc.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Protocol/crc.c) | CRC code |
| [`Application/Driver/drv_uart.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Driver/drv_uart.c) | UART driver |
| [`Application/Config/config_uart.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Application/Config/config_uart.c) | UART configuration |
| [`Core/Src/main.c`](https://github.com/IsaacZH/Priority_UI/blob/master/Core/Src/main.c) | Program entry, where the UI lists are initialized |
| [`C_Balance.ioc`](https://github.com/IsaacZH/Priority_UI/blob/master/C_Balance.ioc) | STM32CubeMX project, including the heap size setting |
| [`MDK-ARM/`](https://github.com/IsaacZH/Priority_UI/tree/master/MDK-ARM) | Keil project folder |

## Good to know

- Priority value = weight + time blocked. Example weights are 1000, 500 and 0, so a medium item blocked for more than 500 ms outranks a fresh high item. Items never sent always go before items already sent.
- Graphics and text cannot share a send. A send is text if the first dynamic item is text, a high-priority text item is in the top 7, or a medium one is in the top 5 (both limits configurable). Otherwise it carries up to 7 graphics.
- If fewer than 7 graphics are waiting, the packet is filled from the constant UI list. The dynamic list is merge sorted before every update, chosen for its steady O(n log n) time.
- Initialization sends every element once with ADD, text first and then graphics. Dynamic items set to `DELETE` are skipped, so your code must send ADD for them later.
- The library does not detect changed structs. You must queue each change yourself; the authors list automatic change detection as future work.
- The four lists use 8 * 2 * (dynamic + constant items) bytes. Set the heap to at least twice that in CubeMX; if allocation fails, the list setup function returns `UI_ERROR`.
- The sample `client_info_update()` handles only robot IDs 1 and 101 (clients 0x0101 and 0x0165). Any other robot needs its own cases.
- The README gives no compile or flash steps, no measured refresh rate, and no referee system protocol version. The last change was 2025-03-07, so check the packet format against the current protocol.
- MIT license. The README is in Chinese. Its `ui.c` sample is missing a comma after `.ui_config.start_x = 0`, so it will not compile if copied as is.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
