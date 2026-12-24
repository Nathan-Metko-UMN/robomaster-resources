# Tongji SuperPower 2025 basics training 1.3.1: STM32 GPIO and blinking an LED on the C board

<!-- source: https://github.com/TongjiSuperPower/2025_Basics -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner lesson from Tongji SuperPower on STM32 GPIO: blink the C board's red LED using CubeMX, VS Code and OpenOCD, with output and input modes explained. -->

A 12-page beginner lesson from Tongji University's SuperPower team, dated September 2024, for its 2025 training course. It walks new embedded members through blinking the red LED on the RoboMaster C board with STM32CubeMX, then explains the GPIO modes behind it.

[Chinese PDF](https://raw.githubusercontent.com/TongjiSuperPower/2025_Basics/main/chapter2%20GPIO/1.3.1%20GPIO.pdf) · [Repo](https://github.com/TongjiSuperPower/2025_Basics) · 12 pages · SuperPower, Tongji University · 2025

## Key points

- Exercise target: the C board's red LED is on pin PH12. The lesson sends readers to page 6 or page 17 of the C board user manual to find the pins of all three onboard LEDs.
- CubeMX setup: set PH12 to GPIO_Output, then under System Core > GPIO choose initial level low, push-pull output, and no pull-up or pull-down. The lowest speed (listed as 2 MHz) is enough.
- Toolchain: generate code from CubeMX, preferably into a path with only English characters. Copy in the contents of the "file" folder from stm32_dev_env, open the project in VS Code, then build and flash through OpenOCD.
- Code layout: the LED function sits in its own C++ file in an application folder (the folder is optional), is exposed with extern "C", added to CMakeLists.txt, and called from main.c. It toggles the pin every 1000 ms with HAL calls.
- Main warning: put your own main.c code between the USER CODE BEGIN 2 and USER CODE END 2 comments. Code outside the protected zone is erased when CubeMX regenerates the project.
- Push-pull drives the pin both high and low, so pull resistors do not matter. Open drain only pulls low; writing a 1 leaves the level to the pull resistors, and the pin floats if none is set.
- Input modes are pull-up, pull-down, floating and analog (read through the ADC). With nothing connected, a pull-up reads high and a pull-down reads low. Some photoelectric sensors require a resistor, so do not use floating for them.
- Filling in the CubeMX user label creates a macro with that name for the pin. The generated GPIO init function must run in main.c, or the pins will not work.

## Where to look

| Pages | Topic |
|---|---|
| 1 | What GPIO is; finding the LED pins |
| 2-3 | CubeMX pin, GPIO and project settings |
| 4-6 | Generating code, adding team files, editing CMakeLists.txt |
| 7 | LED blink code |
| 8-9 | Calling it from main.c, safe code zones, flashing |
| 10-11 | Output modes, pull resistors, speed, input modes, init function |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
