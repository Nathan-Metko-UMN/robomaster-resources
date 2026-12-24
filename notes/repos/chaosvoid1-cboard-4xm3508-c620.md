# CBoard_4xM3508_C620: four-motor M3508 + C620 CAN test firmware for the RoboMaster C board

<!-- source: https://github.com/CHAOSvoid1/CBoard_4xM3508_C620 -->
<!-- section: embedded/drivers -->
<!-- about: Keil test firmware for the RoboMaster C board that runs four M3508 motors with C620 ESCs over CAN1, with serial commands, an automatic motor test and VOFA telemetry. -->

Bench firmware for the RoboMaster Development Board Type C that drives four M3508 motors through C620 ESCs over CAN1. It offers manual current control, an automatic one-motor-at-a-time test and VOFA telemetry. It is not a full chassis controller. Published by CHAOSvoid1; no team or season stated.

[Repository](https://github.com/CHAOSvoid1/CBoard_4xM3508_C620) · C · license: not stated · last change 2026-07-24

## What you need

- RoboMaster Development Board Type C (STM32F407)
- 4x M3508 motors
- 4x C620 ESCs, set to IDs 1, 2, 3, 4
- Stable 24 V supply, current-limited for first tests
- Twisted-pair CAN wiring with 120 ohm termination at the two bus ends only
- Serial connection from USART1 to a PC, 115200 8-N-1
- Keil MDK5
- STM32F4 standard peripheral library (no FreeRTOS)
- VOFA on the PC, using the FireWater protocol

## Build and run

1. With power off, set the C620 IDs to 1 to 4. Wire all CANH lines to CAN1_H and all CANL lines to CAN1_L, and share ground with the C board. CANH to CANL should measure about 60 ohm.
2. Set each C620's feedback rate to about 500 Hz (the README gives the default as about 1 kHz). Keep the CAN bit rate at 1 Mbit/s. Do not connect the PWM tuning cable and CAN cable together.
3. Clamp the motors with all four output shafts free, and power them from a current-limited supply.
4. Open `Project/CBoard.uvprojx` in Keil MDK5, then build and download it to the C board.
5. In VOFA, select FireWater and open the port at 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. Motors stay at zero current until a command arrives.
6. Send `A` for the automatic test. It runs each motor forward 1.8 s and in reverse 1.8 s, with zero-current pauses, from ID 1 to ID 4. Result code 2 means pass; 3 to 8 are faults or aborts.
7. For manual control, send `1` to `4` to pick one motor or `G` for all, then `S` to start. `+` and `-` change current, `F` and `B` set direction, `R` reverses, and `H` prints help.
8. Send `X` or `0` for an emergency stop, which sets all four currents to zero.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CHAOSvoid1/CBoard_4xM3508_C620/blob/main/README.md) | Wiring, CAN timing, serial commands, VOFA channel table, result codes and fault finding (Chinese) |
| `Project/CBoard.uvprojx` | Keil MDK5 project file |
| `Hardware/Test_Config.h` | Fixed settings, protection limits and automatic test parameters |
| `Hardware/MyCAN.c` | CAN1 setup at 1 Mbit/s, the 0x200 current frame and parsing of feedback 0x201 to 0x204 |
| `Hardware/Motor.c` | Manual control, motor selection, automatic test sequence and protection |
| `Hardware/Vofa.c` | 42-channel FireWater telemetry output |
| `Hardware/Usart.c` | USART1 transmit and receive |
| `User/main.c` | Main loop |

## Good to know

- Commands set raw motor current. The README mentions speed and position loops only as a reason for the 500 Hz rate, and lists no such loop or wheel kinematics as a feature. Expect to add them to drive a chassis.
- One 0x200 frame carries all four currents and is sent every 2 ms (500 Hz). The author chose 500 Hz to match the modified ESC feedback rate; the CAN protocol does not require the rates to match.
- Current commands are clamped to +/-4000 raw. The full C620 range is +/-16384 raw, about +/-20 A, so the clamp is roughly 4.9 A. The README advises against raising it during first tests.
- All outputs stop if any motor reaches 85 C, if a selected motor goes offline in manual mode, or after 30 s without a command in manual mode.
- CAN1 uses PD0 (RX) and PD1 (TX). With APB1 at 42 MHz, prescaler 3, BS1 10 tq and BS2 3 tq give 1 Mbit/s. Recheck these values if you move to another board or clock setup.
- VOFA shows 8 channels per motor: angle, rpm, raw current, current in A, temperature, commanded current, online flag and feedback rate. Ten more cover mode, CAN errors and test results.
- If all four motors are offline, check bit rate, swapped CANH/CANL, power and termination. If only one is offline, check its ID, branch wiring, supply and connectors.
- The README does not say how to change the C620 feedback rate, which debug probe to use or which Keil device pack or compiler version is needed. It gives no measured test results.
- No license is stated, so reuse terms are unknown. The repository was created and last changed on 2026-07-24.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
