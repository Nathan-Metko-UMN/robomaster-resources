# HKU 2019 infantry firmware based on RoboRTS-Firmware

<!-- source: https://github.com/project-herakles/Infantry-RTOS-2019 -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of project-herakles/Infantry-RTOS-2019. -->

FreeRTOS firmware for the RoboMaster Type A board, modified from DJI's RoboRTS-Firmware. Covers chassis and gimbal tasks, automatic gimbal calibration, buzzer codes for offline motors, a vision-aim mode, and keyboard and remote mappings.

[Repository](https://github.com/project-herakles/Infantry-RTOS-2019) · C · HerKules (The University of Hong Kong) · 2019 · license: GPL-3.0 · last change 2019-10-20

## Known problems and fixes

- **How to read power and heat data in the firmware?** Include referee_system.h and call get_heat_power(). It takes no parameters and returns the address of the powerHeatData struct. Replies at the time said it still needed testing on hardware. ([issue 3](https://github.com/project-herakles/Infantry-RTOS-2019/issues/3))
- **Gimbal suddenly rotates 90 degrees on its own** The cause was flawed 180 degree handling; reverting those changes fixed it. The same note says basic auto-aim worked but had visible latency and still needed work such as a Kalman filter. ([issue 8](https://github.com/project-herakles/Infantry-RTOS-2019/issues/8))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
