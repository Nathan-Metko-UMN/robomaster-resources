# miniFOC: low-cost brushless motor FOC driver

<!-- source: https://github.com/ZhuYanzhen1/miniFOC -->
<!-- section: electrical/motor-drivers -->
<!-- about: Known problems and fixes from the issue threads of ZhuYanzhen1/miniFOC. -->

GD32F130 and EG2133 driver board with firmware, 5 to 18 V input and 5 A maximum as drawn, so 24 V use needs circuit changes. Torque, speed and position control without a current loop. Parts cost about 20 RMB.

[Repository](https://github.com/ZhuYanzhen1/miniFOC) · C++ · DynamicX (Guangdong University of Technology) · 2021 · license: AGPL-3.0 · last change 2023-11-17

## Known problems and fixes

- **v1.1.2: PC tuning tool does not control the motor, and the angle suddenly drops to zero when turned by hand** The drop to zero is normal: the angle wraps after 360 degrees. For the PC tool, bind the mdtp callback to the UART receive interrupt and run the state machine switching in main(), as in the author's source. The user then confirmed angle mode and PID tuning worked. ([issue 14](https://github.com/ZhuYanzhen1/miniFOC/issues/14))
- **foc_calculate_dutycycle() looks like sine PWM, not SVPWM. Why the 0.5 and 1.5 constants?** Correct: an early version used SVPWM and the author forgot to switch back. The repo was updated and a config macro now selects the method (USE_SVPWM in config.h). 0.5 and 1.5 are duty cycle offsets, needed because PWM is center aligned and negative values must be representable. ([issue 12](https://github.com/ZhuYanzhen1/miniFOC/issues/12))
- **Does miniFOC support sensorless FOC?** Not at first: it targets low speed uses such as joint motors, where sensorless fits poorly. The author later said v2.0.2 would add it, on the dev branch. He puts one closed loop pass at about 4 us on the v2 CH32V203 with fixed point math. Release not confirmed in the thread. ([issue 10](https://github.com/ZhuYanzhen1/miniFOC/issues/10))
- **Can the original (v1) controller run sensorless FOC?** No. The author says this chip lacks the computing power for the observer, so an encoder is required. ([issue 3](https://github.com/ZhuYanzhen1/miniFOC/issues/3))
- **Can drive current be raised by swapping the MOSFETs, and is there a current loop?** Yes, different MOSFETs allow more current, per the author. There was no current loop at the time (2021), only a plan. He had ported simpleFOC's current loop branch and found the results poor. ([issue 1](https://github.com/ZhuYanzhen1/miniFOC/issues/1))
- **Can ODrive firmware be ported to this board if current sensing is added?** No. ODrive's code is highly abstracted to cover several products, so it needs too much flash and too many MCU resources. The author advises using the STM32F4 that ODrive recommends. ([issue 6](https://github.com/ZhuYanzhen1/miniFOC/issues/6))
- **Can miniFOC run on ESP32 with Arduino?** No port exists; the author had no time and invites pull requests. Users point to SimpleFOC, which has ESP32 support. One user advises FreeRTOS over Arduino on ESP32, because Arduino plus a motor library nearly fills the flash and leaves no room for WiFi. ([issue 7](https://github.com/ZhuYanzhen1/miniFOC/issues/7))
- **Does miniFOC support stepper motors?** No. The author says it is a driver for BLDC motors only. ([issue 15](https://github.com/ZhuYanzhen1/miniFOC/issues/15))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
