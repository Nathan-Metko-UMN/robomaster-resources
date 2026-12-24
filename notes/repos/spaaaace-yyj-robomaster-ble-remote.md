# Robomaster-ble-remote: Flutter BLE remote app for an ESP32 practice target robot (2026)

<!-- source: https://github.com/Spaaaace-yyj/Robomaster-ble-remote -->
<!-- section: mechanical/field-props -->
<!-- about: Flutter app that drives an ESP32 practice target robot over BLE, with a documented JSON protocol and STM32 updates over WiFi; robot firmware is not included. -->

A Flutter app that controls an ESP32-based practice target robot over BLE: spinning, side-to-side motion, armor plate color and battery display. It can also update the robot's STM32 firmware over WiFi. No team is named; a splash image is called HBUT.png. Only the app is here; no robot firmware or hardware files are listed.

[Repository](https://github.com/Spaaaace-yyj/Robomaster-ble-remote) · Dart · 2026 · license: not stated · last change 2026-05-27

## What you need

- Flutter SDK 3.9 or newer (as stated in the README)
- Dart 3.9 or newer
- Android API 21+ with Bluetooth and location permissions, or iOS with Bluetooth permission
- Physical phone or computer with BLE; emulators do not support BLE
- Target robot with an ESP32 that advertises as `ESP32_ROBOT` and implements the JSON protocol
- STM32 on the target robot, only for the firmware update feature

## Build and run

1. Install dependencies with `flutter pub get`.
2. Connect a physical device and start the app with `flutter run`.
3. Build a release with `flutter build apk`, `flutter build ios` or `flutter build web`.
4. Power the target robot. The app scans for `ESP32_ROBOT` and connects by itself; tap the connection status bar to rescan after a dropout.
5. Turn on the main enable switch (`enableCar`), then enable spinning or side-to-side motion and set the speeds.
6. For travel between two points, select A/B mode, record points A and B, then start the motion (`startABMove`).
7. Without a robot, use debug mode, which simulates the connection and battery level and shows logs.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Spaaaace-yyj/Robomaster-ble-remote/blob/main/README.md) | Feature list, BLE UUIDs, field table, firmware update commands and build steps (Chinese) |
| `lib/main.dart` | Entry point, theme handling, BLE start-up |
| `lib/services/ble_service.dart` | BLE scan, connect, send and receive |
| `lib/services/target_ble_protocol.dart` | Builds the JSON commands and syncs robot state; start here to adapt the protocol |
| `lib/services/firmware_update_service.dart` | Firmware download, CRC32 check, GitHub Release parsing |
| `lib/services/ota_upgrade_service.dart` | Update sequence: WiFi request over BLE, connection check, HTTP upload |
| `lib/pages/home_page.dart` | Main control page and settings page |
| `lib/pages/translation_settings_page.dart` | Settings for side-to-side motion |
| `lib/pages/firmware_update_page.dart` | Firmware update page with log panel |
| [`pubspec.yaml`](https://github.com/Spaaaace-yyj/Robomaster-ble-remote/blob/main/pubspec.yaml) | Flutter package configuration and dependencies |
| [`assets/`](https://github.com/Spaaaace-yyj/Robomaster-ble-remote/tree/main/assets) | App icon source and splash screen images |

## Good to know

- No ESP32 or STM32 firmware, wiring or mechanical design is listed, so you must write or obtain robot firmware that matches the protocol.
- Commands are JSON: `{"cmd":"set","data":{"name":value}}`. Service UUID is `12345678-1234-1234-1234-123456789abc`; the write characteristic ends in `9001` and the notify characteristic in `9002`. Full UUIDs are in the README.
- Main fields: `targetLineSpeed` 0 to 3.0 m/s, `armorColor` 0 red, 1 blue, 2 RGB, `setMoveMode` 0 hold-to-move, 1 A/B points. `moveForward` and `moveBackward` are true while the button is held.
- The README contradicts itself on spin speed: the feature list says 0 to 5 rev/s, but the protocol table gives `targetRotationSpeed` as -2.0 to +2.0. Check the code before writing firmware.
- STM32 update: the app downloads the file from a GitHub Release, checks size and CRC32 against `version.json`, sends `enter_ota_wifi` over BLE, then uploads to `http://192.168.4.1/upload` over the ESP32's WiFi hotspot.
- The update hotspot is `ESP32_OTA` with the documented password `12345678`. Change it in your ESP32 firmware if others could be in range during an update.
- The README lists Android, iOS, web, Linux, macOS and Windows as supported, but gives build commands only for Android, iOS and web. It reports no test results for any platform.
- The README says the app was developed with help from an AI model (deepseek-v4-pro), covering the protocol layer, interface, state sync and bug fixes. Review the code before relying on it.
- No license is stated, so reuse terms are unclear; ask the author. The repository was created 2026-05-23 and last changed 2026-05-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
