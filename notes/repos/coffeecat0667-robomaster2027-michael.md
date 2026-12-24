# Michael_Robot: C++ controller for a dual-arm RoboMaster 2027 robot with web console

<!-- source: https://github.com/CoffeeCat0667/RoboMaster2027_Michael -->
<!-- section: embedded/engineer-control -->
<!-- about: C++17 controller for a dual-arm RoboMaster 2027 robot: RS00 arms at 200 Hz, mecanum chassis, gimbals, shooter, LinkX EtherCAT-to-CAN and a browser console. -->

Embedded-controller program, run on an Ubuntu PC, for a dual-arm RoboMaster 2027 robot by GitHub user CoffeeCat0667 (team not stated). It drives two 8-joint arms, a mecanum chassis, gimbals, shooter and air system, and serves a browser console. Two console pages are placeholders, and no real-robot results are given.

[Repository](https://github.com/CoffeeCat0667/RoboMaster2027_Michael) · C++ · 2027 · license: MIT · last change 2026-12-21

## What you need

- x86_64 computer with native Ubuntu 24.04
- C++17 compiler and CMake 3.16 or newer
- IgH EtherCAT 1.5.4 (API 1.5): user library, headers and matching kernel module, not installed by the repository
- Dedicated network card bound to EtherCAT, with access rights to `/dev/EtherCAT0`
- LinkX EtherCAT-to-CAN adapter, 4 channels of classic CAN 2.0 at 1 Mbps; dmecat SDK 0.3.0 preview is bundled
- RS00 motors: 16 for the arms, 2 for the large gimbal, 3 for the small gimbal and its ROW axis, 1 for the feeder wheel
- C620 ESCs: 4 for the chassis, 4 for the shooter
- Serial links for the air-system relays and the SBUS remote receiver
- Onboard computer that sends 16-axis servo trajectories at 50 Hz

## Build and run

1. Install IgH EtherCAT and its kernel module, bind the dedicated network card, and check access to `/dev/EtherCAT0`.
2. Edit the 15 JSON files in `Configurations/` for your robot, starting with `canrouter.json`, `motors.json`, `network.json` and `chassis.json`.
3. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`
4. Build: `cmake --build build -j`
5. Run the hardware-free checks: `./build/selftest`. They do not test the real EtherCAT link.
6. With a physical emergency stop in place, start from the repository root: `./build/Michael_Robot`. It reads `./Configurations` and `./Web` by relative path.
7. Open `http://<controller IP>:8080/` in a desktop browser. The port is `web.port` in `Configurations/network.json`; `0` turns the console off.
8. Calibrate `speed_kp`, `speed_ki` and wheel directions in `chassis.json` with the wheels off the ground, then tune the arm gains for your mechanism.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/blob/main/README.md) | Console guide, HTTP and SSE fields, CAN wiring table, build steps and safety notes |
| [`Entry.cpp`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/blob/main/Entry.cpp) | Program entry point; hands over to the Master class |
| [`Configurations/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/Configurations) | 15 JSON files for motion, motors, CAN routing, network, chassis, gimbals, air system, SBUS and logging |
| `Configurations/canrouter.json` | CAN adapter choice and channel-to-bus mapping |
| [`Software/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/Software) | Top layer of the code; depends on Middleware |
| [`Middleware/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/Middleware) | Middle layer between Software and Hardware, including CAN routing |
| `Middleware/CanRouter/Protocol/LinkX` | Driver for the LinkX EtherCAT-to-CAN adapter |
| [`Hardware/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/Hardware) | Raw socket, HTTP, file and serial I/O |
| [`Web/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/Web) | Browser console in plain HTML, CSS and JavaScript, with no build step |
| [`ThirdParty/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/ThirdParty) | Bundled dmecat SDK, CSerialPort and nlohmann/json |
| [`tests/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/tests) | Test code; contents not described in the README |
| [`dist/`](https://github.com/CoffeeCat0667/RoboMaster2027_Michael/tree/main/dist) | Old prebuilt files that may not match the current source |

## Good to know

- Arm control: 50 Hz trajectories are raised to 200 Hz with quintic Hermite interpolation and sent in RS00 MIT mode. Defaults are Kp 40, Kd 1.0 and an 8.0 rad/s speed limit, meant only as starting points.
- CAN layout: bus0 left arm, bus1 right arm, bus2 chassis plus large gimbal, bus3 small gimbal plus shooter. The `adcp`, `socketcan` and `waveshare` protocols are kept but not enabled in the current routing table.
- The LinkX SDK is a preview release. The README lists missing frames, wrong payloads and insufficient working counter as known limits; LinkX traffic and recovery still need checks on real hardware.
- Software watchdogs are not enough: C620 ESCs may hold their last current if the whole link drops. The README requires a physical emergency stop or power cut. The web page is not an emergency stop.
- The chassis gets power only in the `Home` or `Run` state with a healthy link. The command watchdog is 300 ms, and SBUS mode commands zero speed after 200 ms without a valid frame.
- For another chassis, change `chassis.json` and also the constants in `Web/app.js`: wheel radius 0.06548 m, reduction ratio 19, half base plus half track 0.365545 m.
- The console's follow-delay figure assumes 20 ms per sample while telemetry runs at 25 Hz, so use it only for relative comparison. The README screenshot shows simulated telemetry.
- Changes to CAN routing, motor tables, network or web settings need a restart. Do not judge the code by the binaries in `dist/`; rebuild from source.
- Project code is MIT licensed; bundled third-party code keeps its own licenses. The README gives no mechanical drawings, wiring diagram, robot photos or match results, and does not include the 50 Hz trajectory sender.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
