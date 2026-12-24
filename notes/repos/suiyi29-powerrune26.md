# PowerRune26: practice power rune firmware and control program for 2026 rules

<!-- source: https://github.com/suiyi29/PowerRune26 -->
<!-- section: mechanical/field-props -->
<!-- about: ESP32 firmware and a Python Bluetooth control program for a practice power rune, adapted from Southeast University's PowerRune24 to the 2026 rules. -->

Firmware and a Bluetooth control program for a large power rune, the rotating target used to practice auto-aim. It adapts PowerRune24, an open-source project by Southeast University's 3SE team, to the 2026 rules and the author's actual PCBs. The README lists display and reconnection bugs still open. The modifying team is not named.

[Repository](https://github.com/suiyi29/PowerRune26) · C++ · 2026 · license: MIT · last change 2026-10-06

## What you need

- ESP32-C3 main board for the R logo
- 5 ESP32-S3 target boards
- ESP32-C3 motor control board
- 220 V mains supply for the rune
- ESP-IDF v5.1.7 (the original project used v4.4.8)
- Windows or Linux computer with Bluetooth LE
- Python 3.7 or later
- Python libraries: Textual, Bleak, Rich

## Build and run

1. With ESP-IDF v5.1.7, flash `powerrune-26-RLogo` to the R logo board, `powerrune-26-Armour` to each of the 5 target boards, and `powerrune-26-Motor` to the motor board. The README gives no build commands.
2. Run `git clone https://github.com/suiyi29/PowerRune26.git`, then open the `powerrune-26-Operator` folder.
3. Install the Python libraries with `install.bat` on Windows or `./install.sh` on Linux.
4. Clear the space around the rune, plug in 220 V power, and wait until the R logo shows standby. Bluetooth accepts connections only after that.
5. Run `python pr-26-operator.py`. It connects by itself; press C to retry if the first attempt fails.
6. Choose the start options and press the start button. Ring scores and a run log appear in the program; the stop button ends the run.
7. Optional tuning: use `pr-26-config.py` to scan, read settings, and set motor PID, brightness and OTA options over Bluetooth. The README's `pr26` commands are a shortcut from the author's own PowerShell profile.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/suiyi29/PowerRune26/blob/master/README.md) | Setup, operation, tuning commands and known problems, in Chinese |
| [`powerrune-26-RLogo/`](https://github.com/suiyi29/PowerRune26/tree/master/powerrune-26-RLogo) | Firmware for the R logo main board (ESP32-C3), which takes Bluetooth commands and relays settings to the other boards |
| [`powerrune-26-Armour/`](https://github.com/suiyi29/PowerRune26/tree/master/powerrune-26-Armour) | Firmware for the 5 target boards (ESP32-S3) |
| [`powerrune-26-Armour-Fix/`](https://github.com/suiyi29/PowerRune26/tree/master/powerrune-26-Armour-Fix) | Repair firmware for a single target board; reflash the normal firmware afterwards |
| [`powerrune-26-Motor/`](https://github.com/suiyi29/PowerRune26/tree/master/powerrune-26-Motor) | Firmware for the motor control board (ESP32-C3) |
| [`powerrune-26-Operator/`](https://github.com/suiyi29/PowerRune26/tree/master/powerrune-26-Operator) | Python control program, install scripts and the `pr-26-config.py` tuning tool |
| [`Hardware-Real/`](https://github.com/suiyi29/PowerRune26/tree/master/Hardware-Real) | Hardware folder; by its name, probably the boards actually built. The README does not describe it |
| [`Hardware-Old/`](https://github.com/suiyi29/PowerRune26/tree/master/Hardware-Old) | Hardware folder; by its name, probably the earlier design. The README does not describe it |
| [`ota_server.py`](https://github.com/suiyi29/PowerRune26/blob/master/ota_server.py) | Python script; by its name, a server for wireless firmware updates |
| [`rules2026.pdf`](https://github.com/suiyi29/PowerRune26/blob/master/rules2026.pdf) | By its name, the 2026 rules document |
| [`spec2026.pdf`](https://github.com/suiyi29/PowerRune26/blob/master/spec2026.pdf) | By its name, a 2026 specification document |

## Good to know

- The boards communicate wirelessly over ESPNOW. The README warns users to follow match rules and to check that the radio channel is legal, does not disturb other devices and cannot be hijacked.
- Settings written by `pr-26-config.py` go to the R logo board, which sends them to the 5 targets and the motor board. Each board saves them in its own NVS, so they survive power loss. The Bluetooth device name is still `PowerRune24`.
- Automatic OTA is off by default (`.auto_update=0` in `firmware.cpp`). To use it, set the value to 1 and configure the WiFi network.
- Repair mode lights a whole target. Hit the same target 5 times in quick succession within 10 s of power-up, or select the mode in the control program. Another 5 hits, or the stop button, exits.
- Open bug: after switching between large and small rune modes, targets can show wrong progress lights until each has been active once. The workaround is to skip the first few rounds.
- Open bug: if the rune loses power during a run, the control program may still show it as connected and then crash or fail to start the rune. Restart the program whenever the rune restarts.
- Bluetooth can drop out at shooting distance on some laptops. If a target restarts abnormally, cut the power, wait 5 s and reconnect it.
- Targets sense hits with key switches that wear out. Damaged ones are detected, ignored and shown as green rings at power-up; replace them when the green area gets large.
- MIT license. The README has no parts list, wiring guide, mechanical assembly steps, cost or measured accuracy. Check the hardware folders before planning a build.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
