# SentryProtocol: sentry decision sender module, QDU-Robomaster (Qingdao University), 2026

<!-- source: https://github.com/QDU-Robomaster/SentryProtocol -->
<!-- section: embedded/referee-ui -->
<!-- about: C++ LibXR module that sends sentry decisions (projectile and HP purchases, revival, stance) to the referee system as 0x0120 data; needs the QDU Referee module. -->

Single-header C++ module for the sentry's embedded controller. It takes decision requests from LibXR Topics, writes them into the 0x0120 sentry decision data and sends them to the referee system through the team's Referee module. It covers sending only, not the decision logic.

[Repository](https://github.com/QDU-Robomaster/SentryProtocol) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (no version given)
- QDU-Robomaster/Referee module, which provides `SendSentryPack()` and the `robot_game_ref` Topic
- `xrobot` command-line tool, used to add the module instance
- UART link to the referee system, provided through Referee

## Build and run

1. Set up a `QDU-Robomaster/Referee` instance in the project's module configuration. It must be listed before SentryProtocol.
2. Run `xrobot instance add QDU-Robomaster/SentryProtocol` to write an instance into the configuration.
3. In that instance, set `referee` to the Referee instance's id written as a pointer, for example `'&ref'`.
4. Keep the default Topic names or change them in `args`. `referee_sentry_tp_name` must match the Referee summary Topic, by default `robot_game_ref`.
5. From your decision code, publish to `sentry_buy_bullet_num` (uint16_t), `sentry_remote_buy_bullet_times` (uint8_t), `sentry_remote_buy_hp_times` (uint8_t), `sentry_buy_resurrection` (bool) or `sentry_state` (uint8_t).
6. For stance, publish 1 (attack), 2 (defend) or 3 (move) to `sentry_state`, or call `SetSwitchMode(State)` directly from C++.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/SentryProtocol/blob/master/README.md) | Chinese and English documentation: behavior, constructor, Topic table, YAML example, dependencies |
| [`SentryProtocol.hpp`](https://github.com/QDU-Robomaster/SentryProtocol/blob/master/SentryProtocol.hpp) | The module's only C++ file listed: Topic callbacks, decision setters and `OnMonitor()` |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/SentryProtocol/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/QDU-Robomaster/SentryProtocol/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- Every message on one of the five input Topics runs a synchronous callback. The README says each message updates the decision data and sends one packet; it mentions no rate limiting.
- Projectile purchases accumulate: each value sent to `sentry_buy_bullet_num` is added to the running amount. Send the increment you want, not the new total.
- A message on `sentry_remote_buy_bullet_times` raises the remote request count by 1 and also adds to the projectile amount. A remote HP request counts only if the value is non-zero.
- `OnMonitor()` runs in the generated main loop. When `max_hp` is not 0 and `remain_hp` is 0, it confirms revival and sends a packet, with no operator or decision code involved.
- If `referee` is `nullptr`, sends are skipped. The README does not mention an error report, so check this pointer first if nothing reaches the referee system.
- It depends on the team's Referee module and LibXR. Using it in other firmware means replacing the Topic and `SendSentryPack()` calls.
- Not stated: supported boards, full build and flash steps, tests, and the referee protocol version. Check the 0x0120 layout against the current RoboMaster protocol document before use.
- Apache-2.0 license. Repository created 2026-05-08, last changed 2026-10-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
