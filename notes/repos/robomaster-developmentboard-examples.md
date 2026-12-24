# RoboMaster development board peripheral examples (2018 repo)

<!-- source: https://github.com/RoboMaster/DevelopmentBoard-Examples -->
<!-- section: embedded/drivers -->
<!-- about: Known problems and fixes from the issue threads of RoboMaster/DevelopmentBoard-Examples. -->

Seven separate official demos: IMU reading, PWM output, remote receiver decoding, the board's OLED, SD card with file system, USB virtual serial port and RoboMaster UWB module readout. Created in 2018, last updated in 2021. The README names no board model.

[Repository](https://github.com/RoboMaster/DevelopmentBoard-Examples) · C++ · DJI RoboMaster (official) · license: not stated · last change 2021-04-22 · **[Code tour](../code-tours/robomaster-developmentboard-examples.md)**

## Known problems and fixes

- **USB demo: the PC does not detect the board after flashing.** The board should appear as a serial port once the demo is flashed. In this case the USB cable was faulty, and changing it fixed the problem. ([issue 7](https://github.com/RoboMaster/DevelopmentBoard-Examples/issues/7))
- **IMU demo: where does the sprintf roll, pitch and yaw text appear?** Not in the debug printf viewer. sprintf only fills the buffer buf, which is then sent out over UART6, so connect a serial adapter to UART6 to read it. ([issue 2](https://github.com/RoboMaster/DevelopmentBoard-Examples/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
