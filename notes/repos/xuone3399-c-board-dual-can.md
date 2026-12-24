# C board dual CAN send, receive and echo example (STM32F407, recruiting task)

<!-- source: https://github.com/xuone3399/c-board-dual-can -->
<!-- section: embedded/drivers -->
<!-- about: Recruiting task for the RoboMaster C board (STM32F407, HAL, Keil): CAN1 sends 0x100 every second and CAN2 echoes 0x200 as 0x201 at 1 Mbps, with wiring, filter and power notes. -->

Small STM32 HAL example for the RoboMaster Development Board Type C. CAN1 sends a fixed frame every second; CAN2 receives a frame and echoes it back. Written by a Xiangtan University student as embedded control recruiting task 4. The task is finished and bench tested, but it is not robot code.

[Repository](https://github.com/xuone3399/c-board-dual-can) · C · license: not stated · last change 2026-11-22

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6)
- 24 V board supply (8 to 28 V accepted)
- ST-Link programmer
- USB-CAN adapter; the author used a single-channel one on a 921600 baud virtual serial port
- PC with a CAN tool to send and view frames
- Keil MDK-ARM with ARMCC V5.06
- Device pack Keil.STM32F4xx_DFP.2.13.0

## Build and run

1. Open `MDK-ARM/can.uvprojx` in Keil MDK-ARM and build. The README reports 0 errors and 0 warnings.
2. Power the board from 24 V, then flash it. ST-Link power alone is enough to flash but not to run the CAN bus.
3. Wire CAN_H, CAN_L and GND of the board's CAN1 port to the same-named adapter terminals. Do not swap H and L.
4. Set the PC CAN tool to classic CAN, standard frames, 1 Mbps.
5. Check CAN1: ID `0x100` should arrive every 1 s with data `01 00 01 00 01 00 01 00`.
6. Move the adapter to CAN2 and send ID `0x200` with 8 data bytes. The board should reply at once with ID `0x201` and the same bytes.
7. Optionally watch `g_tx_count` and `g_echo_count` in the Keil Watch window.

## Where things are

| Path | What is there |
|---|---|
| `Core/Src/main.c` | All application logic: filter setup, CAN start, send function, receive callback and 1 s send loop |
| [`can.ioc`](https://github.com/xuone3399/c-board-dual-can/blob/main/can.ioc) | STM32CubeMX project file |
| `MDK-ARM/can.uvprojx` | Keil project to open and build |
| [`Drivers/`](https://github.com/xuone3399/c-board-dual-can/tree/main/Drivers) | Driver library folder |
| [`README.md`](https://github.com/xuone3399/c-board-dual-can/blob/main/README.md) | Chinese README with frame table, bit timing, filters, wiring and test results |

## Good to know

- The CAN transceivers run from the board's 5 V converter. On ST-Link 3.3 V alone, flashing works and the code shows no error, but no frame reaches the bus.
- Bit timing for both ports: 42 MHz APB1 clock, prescaler 3, BS1 11, BS2 2, SJW 1. This gives 1 Mbps with the sample point at 85.7 %.
- CAN1 uses filter bank 0 and accepts every ID. CAN2 uses bank 14 and accepts only `0x200`; its banks start at 14. Change ID and mask for your own devices, and configure filters before starting CAN.
- Pins: CAN1 is PD0 (RX) and PD1 (TX); CAN2 is PB5 (RX) and PB6 (TX). Both use TJA1044GTK/3 transceivers.
- Each port has a 120 ohm termination resistor on the board. A reading of 60 ohm with one more terminator connected is normal.
- Automatic retransmission and automatic bus-off recovery are disabled so faults show up during debugging. Review both settings before using the code on a robot.
- Author's test: 77 consecutive `0x100` frames at a steady 1.000 s interval, and 5 of 5 `0x200` frames echoed correctly. No high bus load test is reported.
- The 1 s send uses `HAL_GetTick()` polling in the main loop. The author says millisecond-period work such as PID needs a timer interrupt instead. The README describes no motor control.
- No license is stated. The development log and video named in the README are in a separate submission archive and do not appear in the top-level file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
