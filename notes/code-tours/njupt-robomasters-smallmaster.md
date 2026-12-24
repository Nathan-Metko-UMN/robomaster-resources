# Code tour: SmallMaster: campus match referee system and demo robot code, PoTenTial (NJUPT), 2026

<!-- source: https://github.com/njupt-robomasters/SmallMaster -->
<!-- section: team-admin/training -->
<!-- about: Code tour of a campus match kit: ESP32 armor plates with hit detection and radio, Python player and referee apps over MQTT, and a stepper-driven demo robot. -->

Runs a two-sided campus match: ESP32 armor plate firmware (Arduino, PlatformIO), Python player and referee apps for PCs, and ESP32 firmware for a small demo robot. The path from hit to match result is complete. Board names are not visible in the source shown.

[Repository](https://github.com/njupt-robomasters/SmallMaster) · PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · license: not stated · commit `f317196` of 2026-07-01 · [README notes](../repos/njupt-robomasters-smallmaster.md)

## How it runs

1. `code/armor/src/main.cpp`: `setup()` opens flash storage, USB serial and `Serial0` (115200 baud, pins 20/21), then calls `Hit::begin()` and `Air::begin()`. `loop()` detects hits; task `loop2` handles button, radio and serial with a 10 ms delay.
2. `code/armor/src/hit.cpp`: `Hit::onLoop()` reads 10 ms blocks from four piezo ADC channels, 40 kHz in total. A sample above `HIT_THRESHOLD` (2000 raw) adds 1 to `hit_cnt`, at most once per 50 ms, and blanks the WS2812 LEDs.
3. `code/armor/src/air.cpp`: two paired plates swap `packet_t` over ESP-NOW: color, hit count, 10 control bytes, RSSI. In `main.cpp`, a 500 ms press starts pairing; a short press saves it and sets red. Otherwise a short press swaps red and blue.
4. `code/armor/src/main.cpp`: the same code serves both ends. The PC-side plate takes 10 control bytes over USB and prints `color,hit_cnt,tx_rssi,rx_rssi,latency_ms`. The robot-side plate writes the received control bytes to `Serial0`.
5. `code/client/uart.py`: the `UART` thread parses that text line, smooths RSSI, sets `connect_state` (0 no serial, 1 no radio, 2 linked) and writes `dbus_packet` at up to 100 Hz.
6. `code/client/main.py`: `Game._update()` runs on a 10 ms timer. It takes 1 HP per hit-count change and 10 HP per yellow card, passes frames from `video.py` to `ui.py`, and builds `client_msg`.
7. `code/client/mqtt.py` and `code/referee/mqtt.py`: players publish HP and link status to `/red` or `/blue`; the referee publishes countdown, state, names and card times to `/referee`. Both at 10 Hz. `code/referee/mqtt_broker.py` runs the broker.
8. `code/referee/ui.py`: `_update_referee_msg()` copies HP from the clients, runs the 180 s match and sets `state`: 1 red wins, 2 blue wins, 3 draw. Buttons give yellow or red cards, reset HP, call a draw or start the countdown.
9. `code/demoRobot/src/main.cpp`: `serialEvent1()` decodes 10-byte packets from `Serial1` (pins 16/17). `loop0` on core 0 adds them to the Xbox input and sets chassis, pitch and shooter commands. `loop()` on core 1 runs the motion code and output.
10. `code/demoRobot/src/hc595.cpp`: `chassis.cpp`, `stepper.cpp` and `gimbal.cpp` write step, direction and shooter bits into `hc595.buf`. I2S shifts them to 74HC595 chips at 50 kHz. The pitch servo uses its own PWM pin.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/README.md) | Overview in Chinese: what is included, steps to host a match, contact |
| Rules folder (Chinese name) | Match rules as Markdown and Word files, in Chinese, meant to be edited |
| [`code/armor/src/main.cpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/armor/src/main.cpp) | Armor plate entry point: button, pairing states, serial formats |
| [`code/armor/src/hit.cpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/armor/src/hit.cpp) | Piezo sampling, hit detection, LED colors; threshold and cooldown are in `hit.hpp` |
| [`code/armor/src/air.cpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/armor/src/air.cpp) | ESP-NOW link, pairing by strongest signal, RSSI capture; packet layout is in `air.hpp` |
| [`code/client/main.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/client/main.py) | Player app logic: HP, yellow cards, win and loss text |
| [`code/client/uart.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/client/uart.py) | Serial link between the PC and the PC-side armor plate |
| [`code/client/video.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/client/video.py) | Video link input: Windows camera, Linux `/dev` device or network URL |
| [`code/client/ui.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/client/ui.py) | PySide6 full-screen display and settings; the middle of this file was not visible for this tour |
| [`code/client/mqtt.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/client/mqtt.py) | Player side of the match messages |
| [`code/referee/ui.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/referee/ui.py) | Tkinter referee panel and all match-end rules |
| [`code/referee/mqtt.py`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/referee/mqtt.py) | Referee side of the match messages; `mqtt_broker.py` beside it is the server |
| [`code/demoRobot/src/config.hpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/demoRobot/src/config.hpp) | Demo robot sizes, speeds, pitch limits and pin table |
| [`code/demoRobot/src/main.cpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/demoRobot/src/main.cpp) | Demo robot control: Xbox controller, keyboard and mouse, shooting, music |
| [`code/demoRobot/src/dbus.hpp`](https://github.com/njupt-robomasters/SmallMaster/blob/f317196fb6b59f12b0bb98b97644968ea6db9fe5/code/demoRobot/src/dbus.hpp) | Layout of the 10-byte control packet, needed by any robot that joins the match |
| Referee system folder (Chinese name) | Armor plate PCB project (`.epro2`), SolidWorks models of plates and video link case, `.3mf` print files |

## To run it on your robot

- Your own robot: read 10 bytes at 115200 baud from the armor plate's `Serial0` and decode them as in `code/demoRobot/src/dbus.hpp`: mouse x, y, wheel (int16, low byte first), two buttons, key bits W S A D Q E Shift Ctrl, connected flag.
- Network: `DEFAULT_BROKER_URL` in `code/client/ui.py` is `mqtt://192.168.10.2:1883`. Give the referee PC that address or change the URL. The referee app itself uses `127.0.0.1:1883`.
- Radio: `Air::begin()` in `code/armor/src/air.cpp` sets country `JP`, Wi-Fi channel 14 and maximum transmit power. US Wi-Fi normally uses channels 1 to 11, so choose an allowed channel on all plates.
- Hit sensing: tune `HIT_THRESHOLD` (2000 raw ADC) and `HIT_BLINK_MS` (50 ms) in `code/armor/src/hit.hpp` for your projectile, plate and piezo. ADC channels 0, 4, 3, 1 and LED pins 10, 5, 6, 7 are set in `hit.cpp`.
- Match rules: `MATCH_SECONDS` (180) and the end conditions are in `code/referee/ui.py`. Starting HP (100), 1 HP per hit and 10 HP per yellow card are written directly in `code/client/main.py`.
- Demo robot controller: replace the Bluetooth address passed to `RC rc(...)` in `code/demoRobot/src/main.cpp` with your Xbox controller's address.
- Demo robot: `config.hpp` sets chassis radius 0.130 m, wheel radius 0.0515 m, 8 microsteps, 1 m/s, 180 degree/s, pitch 70 to 110 degrees. `stepper.cpp` assumes 1.8 degree motors without reduction; `chassis.cpp` assumes four wheels driving at 45 degrees.
- Demo robot wiring: pin names in `config.hpp` (X, Y, Z, E0, E1, heated bed, hot ends, fans) suggest a 3D printer board. The shooter is on the heated bed output `H_BED`, bit 16. Change the table for another board.

## Worth reusing

- `code/armor/src/hit.cpp` and `hit.hpp`: four-sided piezo hit detection with LEDs. Needs an ESP32 with this ADC DMA driver, Adafruit NeoPixel and `Preferences`.
- `code/armor/src/air.cpp` and `air.hpp`: ESP-NOW link that pairs with the strongest signal and measures RSSI. Needs ESP32 Arduino and a global `preferences` object.
- `code/client/video.py`: threaded video reader with reconnect and frame rate count. Needs PyAV and OpenCV. An error without an `errno` field, such as end of stream, stops the thread for good.
- `code/referee/mqtt.py` with `mqtt_broker.py`: small match message server on one PC. Needs `amqtt`; the message layout is JSON.
- `code/demoRobot/src/hc595.cpp` with `stepper.cpp`: drives several steppers through 74HC595 chips using I2S. Needs an ESP32, `config.hpp` and `utils.cpp`.
- `code/demoRobot/py/parse_midi.py`: turns one MIDI track into the frequency and duration arrays used in `music.hpp`. Needs `mido`.

## Watch out

- Demo robot: `dbus.is_connected` changes only when a packet arrives and has no timeout. If the wire from the armor plate comes loose, the last keyboard and mouse command stays active while the Xbox controller is connected.
- Demo robot: keyboard and mouse work only while the Xbox controller is connected, because `loop0` disables everything and skips the rest without it.
- HP is stored in the player app, and the referee app copies it. Restarting a player app sets HP back to 100, and no login is set in the MQTT code, so the result depends on trusting player PCs.
- Hits cost HP even before the start and after the end of a match. Starting a countdown does not reset HP, and a team at 0 HP ends the new match at once. Press the reset button (first in the bottom row of the referee app) first.
- The player app takes 1 HP per change in `hit_cnt`, not per count. Several hits during a radio dropout cost only 1 HP. The plate also does not report which side was hit.
- The 10-byte control packet has no header or checksum. Both receivers accept only reads of exactly 10 bytes, so split or merged packets are dropped. The code calls it DBUS, but the layout is the project's own.
- Speeds are not limited after inputs are added: stick plus key can ask for 2 m/s, and mouse turn is scaled to 5 times `VR_MAX`. Button X plays music by pulsing the shooter output at 10% power, so unload first.
- No license is stated. Both apps load `./assets/logo.png`, which is not in the file list seen here; the referee app cannot start without it. Comments, app text and rules are in Chinese.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
