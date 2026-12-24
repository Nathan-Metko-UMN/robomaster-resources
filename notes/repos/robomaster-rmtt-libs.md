# Arduino library for the RoboMaster TT (Tello Talent) drone's ESP32 module

<!-- source: https://github.com/RoboMaster/RMTT_Libs -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of RoboMaster/RMTT_Libs. -->

DJI's library for the TT education drone: flight commands, RGB LED, LED matrix, time-of-flight sensor and GameSir T1d gamepad. Eleven example sketches, including a multi-drone swarm. The README only explains how to update the library.

[Repository](https://github.com/RoboMaster/RMTT_Libs) · C++ · license: BSD-3-Clause-Clear · last change 2021-06-15

## Known problems and fixes

- **Wire.h does not seem to work on the RMTT; is its I2C port only usable for the dot matrix display?** Suggested, not confirmed: ESP32 pins can all be mapped as I2C pins, but use software I2C. ([issue 4](https://github.com/RoboMaster/RMTT_Libs/issues/4))
- **Can an Arduino or other microcontroller connect to the RMTT over USB without the supplied controller module?** No. The USB link uses a private protocol that is not public; only the SDK can be used. ([issue 3](https://github.com/RoboMaster/RMTT_Libs/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
