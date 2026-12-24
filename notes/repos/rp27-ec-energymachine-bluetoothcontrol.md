# EnergyMachine_BluetoothControl: practice power rune firmware with phone control (RP27-EC)

<!-- source: https://github.com/RP27-EC/EnergyMachine_BluetoothControl -->
<!-- section: mechanical/field-props -->
<!-- about: Practice power rune firmware for a DJI C board, five STM32F1 blade boards and an ESP32 phone link, with small and large rune modes; this version has no reported hardware run. -->

Firmware for a practice power rune, not a robot. A DJI C board runs the game logic and motor, five STM32F1 blade boards handle hit sensing and lights, and an ESP32 links to a phone running Phyphox. Published by RP27-EC. It compiles and passes replay tests, but the README reports no run on real hardware for this version.

[Repository](https://github.com/RP27-EC/EnergyMachine_BluetoothControl) · C · license: not stated · last change 2026-12-10

## What you need

- DJI RoboMaster C board (STM32F407), main controller
- Five STM32F1 blade boards (exact chip not stated)
- DOIT DevKit V1 ESP32
- 3508 motor with C620 ESC set to ID 1
- Slip ring carrying CAN1 to the blade boards
- WS2812 numeric display (PWM5) and R light (PWM1)
- Keil MDK-ARM for the STM32 code
- ESP-IDF v5.5.6 for the ESP32 bridge
- Phone with the Phyphox app; DJI remote control also supported

## Build and run

1. Wire the C board: CAN1 to the slip ring, CAN2 to the C620, display signal to PWM5, R light signal to PWM1. A C board wiring diagram (PNG, Chinese file name) is in the top folder.
2. Connect the ESP32 to the C board port labeled UART2 on the case. In the STM32 code this is USART1 (PA9 TX, PB7 RX).
3. Set the C620 to ID 1. The code reads feedback on `0x201` and sends current in the first slot of frame `0x200`.
4. Open `2026_Energy_Mechine_Code_C/MDK-ARM/2026_Energy_Mechine_Code_C.uvprojx` in Keil, build it and flash the C board.
5. Build the firmware in `2026_Energy_Mechine_Code_F1/` with Keil and flash the five blade boards. The README does not give the project file path.
6. Build `ESP32_BLE_Bridge/` with ESP-IDF v5.5.6 and flash the ESP32.
7. In Phyphox, scan `Phyphox/RM-PowerRune-QR-v2.png` or import `Phyphox/RM-PowerRune.phyphox`.
8. Power on, choose small or large rune and the direction, then start the motor. After use, disconnect the rune's power supply and battery.

## Where things are

| Path | What is there |
|---|---|
| [`docs/`](https://github.com/RP27-EC/EnergyMachine_BluetoothControl/tree/main/docs) | Chinese guide to wiring, building, Phyphox import and the communication protocol |
| `Common/energy_protocol.h` | Shared CAN IDs, lengths and encode/decode functions for both board types |
| `2026_Energy_Mechine_Code_C/Application/Modules/energy_game.c` | Target selection, hit counting, wrong hits and reset for both rune modes |
| `2026_Energy_Mechine_Code_C/Application/Modules/ble_control.c` | Bluetooth commands, rune mode and status reports |
| `2026_Energy_Mechine_Code_C/Application/Modules/motor_control.c` | Motor start and stop, target speed and output current |
| `2026_Energy_Mechine_Code_C/Application/Device/Motor.c` | Speed PID, CAN2 speed feedback and current frames |
| `2026_Energy_Mechine_Code_C/Application/Modules/remote_command.c` | DJI remote control mode mapping |
| `2026_Energy_Mechine_Code_C/Application/Modules/score_display.c` | Score timing and display refresh |
| `2026_Energy_Mechine_Code_F1/Application/RGB_Control/hit_detection.c` | Release, hit, ring number and wrong-hit decisions |
| `2026_Energy_Mechine_Code_F1/Application/RGB_Control/target_sensor.c` | Ring masking and detection of faulty rings |
| [`ESP32_BLE_Bridge/`](https://github.com/RP27-EC/EnergyMachine_BluetoothControl/tree/main/ESP32_BLE_Bridge) | ESP-IDF project that passes data between the phone and the C board |
| [`Phyphox/`](https://github.com/RP27-EC/EnergyMachine_BluetoothControl/tree/main/Phyphox) | Phone control panel file and import QR code |

## Good to know

- The rune keeps running if the phone locks or disconnects. Reconnect to see the status or send a stop command. By contrast, losing the DJI remote control signal makes the C board send zero current and switch the blades off.
- Small rune target speed is 950 rpm; the README does not say if this is motor or output speed. Large rune speed follows a sine curve.
- Speed PID in the current code is Kp 12.0, Ki 0.03, Kd 0.0, with the integral kept between cycles. The refactor used 18.0, 0.2, 0.0. After retuning, one motor replay check differs from its old expected values.
- CAN1 carries commands to the blades on `0x301` to `0x305`, feedback on `0x101` to `0x105`, and ring masking on `0x306`. An older version used the ESC 3 feedback ID `0x203`, so check the ESC ID on an existing rune.
- DJI remote: right stick up-left selects the small rune, left stick up-right the large rune. Left switch, small rune: no time limit (up), timeout (middle), one fixed blade (down). Large rune: one target (up) or two (middle, down), all with timeout.
- The left display shows time from the first valid hit to the end of the round. The right shows the last ring hit, then the small rune ring total or the large rune average ring times 10.
- Tests were replays on a PC plus full Keil builds with 0 errors. F1 replays matched the old version over 15 sets of 12,000 cycles. Full-round C board replays differed from the old baseline; one known cause is a deliberate large rune mode fix.
- The README has no mechanical drawings, blade board schematics or parts list, and none appear in the top-level file list. You would need a compatible rune, or must adapt the code to your own hardware.
- No license is stated, so ask the authors about reuse. The README and wiring guide are in Chinese. The repository was created and last changed on 2026-12-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
