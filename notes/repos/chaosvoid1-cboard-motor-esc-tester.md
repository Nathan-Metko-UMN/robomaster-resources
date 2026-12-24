# CBoard_Motor_ESC_Tester: C Board bench tester for one M2006, M3508 or GM6020

<!-- source: https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester -->
<!-- section: embedded/tools -->
<!-- about: Keil firmware for the RoboMaster C Board that bench-tests one M2006/C610, M3508/C620 or GM6020 over CAN, with VOFA+ plots and an automatic forward/reverse check. -->

Keil firmware that turns a RoboMaster C Board into a bench tester for one motor and ESC over CAN. It streams 16 feedback channels to VOFA+ and runs an automatic forward/reverse check with a pass or fail code. Team not stated. The author still lists a first test on a real C Board with a GM6020 as to do.

[Repository](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester) · C · license: not stated · last change 2026-08-04

## What you need

- RoboMaster C Board (STM32F407IG, 12 MHz crystal, 168 MHz clock)
- One unit under test: M2006 + C610, M3508 + C620, or GM6020 (no external ESC)
- 24 V supply, preferably with adjustable current limit
- USB-TTL serial adapter for the UART1 4-pin port
- ST-Link or J-Link (SWD)
- Keil MDK5 with ARM Compiler 5.06 update 6
- VOFA+ on a PC, FireWater protocol
- STM32 Standard Peripheral Library; no FreeRTOS

## Build and run

1. In `Hardware/Test_Config.h`, set `TEST_MOTOR_TYPE` to `TEST_MOTOR_M2006`, `TEST_MOTOR_M3508` or `TEST_MOTOR_GM6020`, then set `TEST_CAN_BUS` (1 or 2) and `TEST_MOTOR_ID`.
2. For a GM6020, keep `GM6020_CONTROL_MODE` at `GM6020_CONTROL_VOLTAGE` unless its firmware is at least 1.0.11.2 and the current loop is enabled in RoboMaster Assistant.
3. Open `Project/CBoard.uvprojx` in Keil MDK5, build, and flash over SWD.
4. With power off, wire CAN_H to CAN_H and CAN_L to CAN_L (1 Mbps). Cross TX and RX between UART1 and the USB-TTL adapter, join GND, and leave the adapter's 5 V unconnected.
5. Clamp the motor with nothing on its output, then power on. Output stays at zero until a serial command arrives.
6. In VOFA+, choose FireWater at 115200 baud, 8-N-1. Check that CH7 (online) is 1 and CH8 (feedback rate) is near 1000 Hz.
7. Send `A` for the automatic test, about 7.5 s. CH12 shows the result: 2 is pass, 3 to 7 are specific failures, 8 is aborted.
8. For manual running send `S`; `+` and `-` change the command, `R` reverses it, `F` and `B` set direction, `X` or `0` stops, `H` prints help.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester/blob/main/README.md) | Chinese manual: wiring, commands, channel and result codes, fault diagnosis |
| `Hardware/Test_Config.h` | All common settings: motor type, GM6020 mode, CAN bus, ID, protection limits |
| `Hardware/Motor.c` | Automatic test, manual control, fault decisions and protection |
| `Hardware/MyCAN.c` | CAN1/CAN2 setup, control frames and feedback parsing |
| `Hardware/Vofa.c` | FireWater output of the 16 channels |
| `Hardware/Usart.c` | USART1 transmit, receive and command input |
| `Hardware/Motor_Timer.c` | 1 ms time base |
| `User/main.c` | Main loop and scheduling |
| `Project/CBoard.uvprojx` | Keil project file |

## Good to know

- A pass needs CAN feedback, at least 30 rpm in each direction, opposite speed signs and no overtemperature. It is a no-load screen and says nothing about rated load, insulation, windings or long-run heating.
- Default command caps by raw value: M2006 3000 of 10000, M3508 4000 of 16384, GM6020 voltage mode 6000 of 25000 (24%), GM6020 current mode 3000 of 16384 (about 0.55 A).
- It stops on lost CAN feedback, at 85 C, or, in manual mode, after 30 s without a command. The C610 reports no temperature, so an M2006 has no overtemperature protection and CH4 reads -1.
- To separate a bad motor from a bad ESC, test each with a known good partner. A GM6020 has its driver built in, so the test can only judge the whole unit.
- IDs run 1 to 8 for C610 and C620, 1 to 7 for GM6020 (DIP switches on its underside; switch 4 is the CAN terminator). Defaults are GM6020, CAN1, ID 1. Control and feedback frame IDs are chosen automatically. Connect only one unit at a time.
- If the motor is offline, check 24 V, swapped CAN_H/CAN_L, bus number, ID and termination first. A bus with both terminators measures about 60 ohm with power off.
- In GM6020 voltage mode, CH6 is percent of full-scale command, not amps or bus voltage. A solid orange GM6020 light means it got voltage commands while set to current control.
- The README says to calibrate a C610 on first use and after a motor or ESC swap, and recommends calibrating a C620 after a swap. Do it unloaded, since the C610 procedure spins the motor.
- No license is stated. The README mentions a channel table, `VOFA_Channels.csv`, but it is not in the top-level file list. No measured test results are given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
