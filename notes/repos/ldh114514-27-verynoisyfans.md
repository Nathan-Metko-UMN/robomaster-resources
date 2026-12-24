# 27-VeryNoisyFans: practice power rune adapted from Southeast University's PowerRune24

<!-- source: https://github.com/LDH114514/27-VeryNoisyFans -->
<!-- section: mechanical/field-props -->
<!-- about: Large power rune practice target adapted from Southeast University's PowerRune24, with ESP-IDF firmware, hardware files and a Python Bluetooth control panel. -->

ESP-IDF firmware, hardware files and a PC control program for a large power rune practice target in the 2024 season style. An unnamed school adapted it from Southeast University's open-source rune. Its parts link wirelessly, and a Bluetooth panel starts runs and shows ring scores.

[Repository](https://github.com/LDH114514/27-VeryNoisyFans) · C++ · 2027 · license: not stated · last change 2026-12-13

## What you need

- 220 V mains supply for the rune
- ESP32-C3 motor controller board (design files in the repository)
- ESP-IDF for the firmware (version not stated)
- Windows or Linux PC with Bluetooth BLE
- Python 3.7 or later with pip
- Python libraries Textual and Bleak (installed by the script)
- 2.4 GHz Wi-Fi network, only for OTA updates

## Build and run

1. Run `git clone https://github.com/LDH114514/27-VeryNoisyFans.git`, then `cd ./27-VeryNoisyFans/PowerRune24-Operator/`.
2. Install the Python libraries with `./install.sh` on Linux or `install.bat` on Windows.
3. Place the rune, clear the space around it, plug in the 220 V supply, and check that the power light is on or the fan is running.
4. Wait for the automatic update and initialization to finish. The center R logo then shows standby and BLE accepts connections.
5. Start the panel with `python pr-24-operator.py`. On Windows you can instead double-click the `.cmd` file in the repository root.
6. The panel connects by itself. If it fails, press C to reconnect or power-cycle the rune.
7. Choose the start parameters and press the start button. Ring scores and a run log appear in the panel; the stop button ends the run.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LDH114514/27-VeryNoisyFans/blob/main/README.md) | Chinese guide: setup, operation, known problems, credits |
| [`PowerRune24-Operator/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/PowerRune24-Operator) | Python Bluetooth control panel, with install scripts and `pr-24-operator.py` |
| [`PowerRune24-Armour/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/PowerRune24-Armour) | Firmware for the target (armor plate) units, judging by the name |
| [`PowerRune24-Motor/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/PowerRune24-Motor) | Firmware for the motor controller, judging by the name |
| [`PowerRune24-RLogo/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/PowerRune24-RLogo) | Firmware for the center R logo unit, judging by the name |
| [`Hardware/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/Hardware) | Hardware design files |
| [`FullRuneBig/`](https://github.com/LDH114514/27-VeryNoisyFans/tree/main/FullRuneBig) | Not explained in the README; the name suggests files for the complete large rune |
| [`Instruction01.png`](https://github.com/LDH114514/27-VeryNoisyFans/blob/main/Instruction01.png) | One of three instruction pictures, numbered 01 to 03 |

## Good to know

- The README does not explain how to build or flash the firmware, name the ESP-IDF version, give a parts list or cover assembly. It mostly describes operating a finished rune.
- The README does not list what was changed from the Southeast University original, so compare the two before choosing this version.
- Forks should change the OTA address, because the rune updates itself at power-on. Set the default in menuconfig, or write the BLE characteristic UUID_URL (0x2AA6) at run time.
- PID values, ring, arm, flowing-light and R logo brightness, automatic OTA at boot and OTA Wi-Fi can be adjusted, but not from the control panel. The README only says to contact technical support.
- Some laptops lose the Bluetooth link intermittently at shooting distance. The README suggests another computer, or asking technical support about starting the rune by phone.
- The panel can raise errors after an abnormal Bluetooth disconnect, because disconnect detection is incomplete; restart it. Bleak cannot use the Bluetooth driver on some systems, such as Android.
- If a target restarts abnormally, cut the power, wait 5 seconds and reconnect. If there are abnormal lights, sounds or smells, cut the power and do not reconnect it. The README marks restarts caused by very frequent hits as solved.
- Green rings at power-on mark damaged key switches whose input the system has masked. A few do not affect use; a large green area means the switches need replacing.
- No license is stated. The README says the wireless link is only for controlling the rune and warns users to follow competition rules and avoid interfering with other devices.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
