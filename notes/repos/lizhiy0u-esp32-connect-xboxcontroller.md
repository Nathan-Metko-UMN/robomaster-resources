# ESP32_connect_XboxController: ESP32 example reading an Xbox controller over Bluetooth LE

<!-- source: https://github.com/LiZhiY0u/ESP32_connect_XboxController -->
<!-- section: embedded/drivers -->
<!-- about: PlatformIO example for the ESP32-WROOM-32E that reads all Xbox controller inputs over Bluetooth LE and drives four vibration modes. -->

PlatformIO example for the ESP32-WROOM-32E by GitHub user LiZhiY0u. It connects to an Xbox controller over Bluetooth LE, reads all its control inputs and drives its vibration motors. The README calls the example verified. It is a general building block and names no robot, team or season.

[Repository](https://github.com/LiZhiY0u/ESP32_connect_XboxController) · C++ · license: GPL-3.0 · last change 2024-10-12

## What you need

- ESP32-WROOM-32E development board
- Xbox controller with Bluetooth (the bundled library is named for the Xbox Series X controller)
- VS Code with the PlatformIO extension
- Bluetooth library, installed by PlatformIO on first open; the required version is shown only in a README picture
- PC with Bluetooth, used once to look up the controller's address (README steps use Windows Device Manager)

## Build and run

1. Clone or unzip the repository, then open only the inner `ESP32_connect_Xbox` folder in VS Code, not the repository root.
2. Wait for PlatformIO to finish installing the Bluetooth library, then restart VS Code. Check that the library is present and its version is right; install it by hand if not.
3. Pair the controller with a PC. In Device Manager open Bluetooth, double-click Xbox Wireless Controller, go to Details and select the Bluetooth device address property.
4. Put that address in the code in place of the example: `XboxSeriesXControllerESP32_asukiaaa::Core xboxController("f4:6a:d7:a0:5c:59");`
5. Build and flash the board from PlatformIO. The README gives no specific commands.
6. For the first connection, hold the small button on the top edge of the controller until the Xbox logo light flashes fast, then wait for it to pair with the ESP32. Later connections need no pairing step.

## Where things are

| Path | What is there |
|---|---|
| [`ESP32_connect_Xbox/src/main.cpp`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/ESP32_connect_Xbox/src/main.cpp) | Main program of the example |
| [`ESP32_connect_Xbox/platformio.ini`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/ESP32_connect_Xbox/platformio.ini) | PlatformIO project configuration |
| [`ESP32_connect_Xbox/src/XboxSeriesXControllerESP32_asukiaaa.hpp`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/ESP32_connect_Xbox/src/XboxSeriesXControllerESP32_asukiaaa.hpp) | Controller connection library by asukiaaa, holding the `Core` class |
| [`ESP32_connect_Xbox/src/XboxControllerNotificationParser.cpp`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/ESP32_connect_Xbox/src/XboxControllerNotificationParser.cpp) | Parser for the controller's input data, with a matching `.h` file |
| [`ESP32_connect_Xbox/src/XboxSeriesXHIDReportBuilder_asukiaaa.hpp`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/ESP32_connect_Xbox/src/XboxSeriesXHIDReportBuilder_asukiaaa.hpp) | Report builder library by asukiaaa |
| [`README.md`](https://github.com/LiZhiY0u/ESP32_connect_XboxController/blob/main/README.md) | Setup steps, vibration notes and links to the source libraries (Chinese) |

## Good to know

- The controller address is written into the code, so using a different controller means editing the address and flashing again.
- Four vibration modes, each with adjustable strength: left (upper left motor), right (upper right motor), center (both lower motors, high frequency, low force) and shake (both lower motors, low frequency, high force).
- The two lower motors can only run together. Modes can be combined, but the author found that center and shake together appear to run as shake.
- The author invites corrections to the vibration results. Vibration support was added on 2024-08-20.
- The controller code comes from three asukiaaa libraries: arduino-XboxSeriesXControllerESP32, arduino-XboxSeriesXHIDReportBuilder and arduino-XboxControllerNotificationParser. Check those projects for newer versions.
- To move the code into another project, add the Bluetooth library to that project yourself.
- The README describes no link to a robot: no wiring, output protocol, motor control or loss-of-signal behavior. It also gives no latency or range figures.
- The repository is licensed under GPL-3.0. The last change was on 2024-10-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
