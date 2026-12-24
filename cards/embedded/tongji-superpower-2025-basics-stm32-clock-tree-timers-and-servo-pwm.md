# Tongji SuperPower 2025 basics: STM32 clock tree, timers and servo PWM

<!-- source: https://github.com/TongjiSuperPower/2025_Basics -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner lesson from Tongji SuperPower on STM32F4 clocks, timers and PWM, with a CubeMX servo example on the RoboMaster C board. -->

Section 1.3.2 of the 2025 training material from Tongji University's SuperPower team, dated September 2024. It is a beginner lesson that explains STM32F4 clocks and timers, then drives an MG996R servo by PWM from the RoboMaster C board.

[Chinese PDF](https://raw.githubusercontent.com/TongjiSuperPower/2025_Basics/main/chapter3%20Timer/%E6%97%B6%E9%92%9F%E6%A0%91%26%E5%AE%9A%E6%97%B6%E5%99%A8.pdf) · [Repo](https://github.com/TongjiSuperPower/2025_Basics) · 11 pages · SuperPower, Tongji University · 2025

## Key points

- Clock choice: internal clocks are RC circuits that drift with temperature, while external ones use a crystal. The team advises the high-speed external clock (HSE) for real robots because its frequency is steadier.
- C board clock setup in CubeMX: set both the high-speed and low-speed sources to external crystal in RCC, enter 12 MHz as the HSE input, select HSE, and set HCLK to the 168 MHz maximum.
- PWM frequency = timer clock / ((prescaler + 1) x (auto-reload + 1)). The +1 is there because both registers count from zero. A smaller prescaler allows a larger auto-reload value, so duty cycle can be set in finer steps.
- Worked example: prescaler 3359 and auto-reload 999 turn 168 MHz into the 50 Hz used for the servo. The values were picked for easy arithmetic, since this servo does not need high precision.
- The C board has 7 PWM ports, all driven by advanced timers. The example uses TIM1 channel 1 on pin PE9, with auto-reload preload enabled. TIM1 and TIM8 sit on the APB2 bus.
- The test code switches the compare value between 25 and 50 with a 1 s delay between moves. At 50 Hz with 1000 counts, that works out to pulses of about 0.5 ms and 1 ms.
- Servo types: on a 360-degree servo PWM usually sets speed, and on a limited-angle servo such as the 180-degree MG996R it sets position. The team cites infantry magazine lids and hero and engineer video link mounts as uses.
- To change a buzzer's pitch you must change the frequency, so write the prescaler and auto-reload registers at run time. The HAL functions for this are in the same file as the set-compare function.
- For timer interrupts, set the timer's clock source to internal clock in CubeMX. The PWM example skips this because the HAL PWM initialization already enables the timer's clock.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Clock types, what a timer does, PWM and duty cycle |
| 2 | Prescaler, auto-reload, frequency formula, servo types |
| 3 | MG996R frequency and angle versus duty cycle figure |
| 3-5 | CubeMX clock setup for 168 MHz |
| 5 | TIM1 channel 1 PWM settings on PE9 |
| 6-8 | Code generation, CMake file changes, servo code |
| 9 | Build, flash and expected result |
| 10 | Clock tree and chip diagrams, reasons for the settings |
| 11 | Clock source setting for timer interrupts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
