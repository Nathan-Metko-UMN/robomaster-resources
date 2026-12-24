# Valet: Flutter client for team inventory, loans and battery tracking (HITCRT)

<!-- source: https://github.com/Tianran-W/Valet -->
<!-- section: tools/team-software -->
<!-- about: Flutter client from HITCRT for team equipment loans, returns, scrapping, approvals and battery health tracking; the required server is not included. -->

Client app for the ERP system of HITCRT, the Harbin Institute of Technology team. It handles equipment records, loans, returns, scrapping, approvals, condition photos, battery health and usage statistics. It is a team management tool, not robot code. The server is not in the repository.

[Repository](https://github.com/Tianran-W/Valet) · Dart · I Hiter (Harbin Institute of Technology) · license: GPL-3.0 · last change 2025-06-18

## What you need

- Flutter SDK (the README gives no version; check `pubspec.yaml`)
- A backend server that matches the client's API (not included)
- Target platform: Android, iOS, Windows, macOS, Linux or web
- Camera and photo library permission on Android and iOS

## Build and run

1. Install Flutter from https://docs.flutter.dev/get-started/install
2. Run `flutter pub get` in the repository root to fetch dependencies.
3. Run `flutter run` to start the app on a connected device or desktop.

## Where things are

| Path | What is there |
|---|---|
| [`lib/main.dart`](https://github.com/Tianran-W/Valet/blob/main/lib/main.dart) | App entry point |
| [`lib/startup/`](https://github.com/Tianran-W/Valet/tree/main/lib/startup) | Startup sequence: launch configuration, dependency setup, feature flag task, error catcher |
| [`lib/service/api/`](https://github.com/Tianran-W/Valet/tree/main/lib/service/api) | API client plus battery, user and workspace calls; start here to see what a server must provide |
| [`lib/user/`](https://github.com/Tianran-W/Valet/tree/main/lib/user) | Login, registration, password change, user settings, and authentication and HR services |
| [`lib/workspace/application/`](https://github.com/Tianran-W/Valet/tree/main/lib/workspace/application) | Services for approvals, batteries, images and inventory, plus permission and platform helpers |
| [`lib/workspace/models/`](https://github.com/Tianran-W/Valet/tree/main/lib/workspace/models) | Data models for approvals, batteries, images and inventory |
| [`lib/workspace/presentation/pages/`](https://github.com/Tianran-W/Valet/tree/main/lib/workspace/presentation/pages) | Screens: dashboard, inventory, item detail, battery, approval, HR |
| [`lib/workspace/presentation/widgets/`](https://github.com/Tianran-W/Valet/tree/main/lib/workspace/presentation/widgets) | Dialogs and tiles for borrowing, returning, scrapping, approvals, batteries and dashboard cards |
| [`pubspec.yaml`](https://github.com/Tianran-W/Valet/blob/main/pubspec.yaml) | Dependencies and version constraints |
| [`test/widget_test.dart`](https://github.com/Tianran-W/Valet/blob/main/test/widget_test.dart) | The only Dart test file listed |

## Good to know

- No server code, database schema or API document is listed, and the README does not mention a backend. Another team would have to write a compatible server, using `lib/service/api/` as the reference.
- The README does not say how to set the server address or create accounts. Look in `lib/service/api/` and `lib/startup/launch_configuration.dart` first.
- Photos can be attached when an item is borrowed, returned or scrapped, and are shown on the item's detail page. The app compresses photos automatically.
- Phones can use the camera or photo library. Desktop and web builds only upload image files through a file picker.
- Members submit battery status regularly; the app keeps the history and prompts for replacement when health falls below a threshold. The README does not give the threshold or say how health is calculated.
- Open to-do items: linking to expense reimbursement, a routing rewrite with GoRouter, web deployment, internationalization and feature flags. User email sync is listed under FIXME.
- Internationalization is still on the to-do list. The interface is probably in Chinese only (not checked in the source), so an English-speaking team should expect to translate it.
- A `web/` folder exists and the README lists web as a platform, but web deployment is still on the to-do list.
- License is GPL-3.0. The repository was created 2025-05-28 and last changed 2025-06-18, so it shows about three weeks of activity.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
