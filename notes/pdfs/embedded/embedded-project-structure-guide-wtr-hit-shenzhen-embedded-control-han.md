# Embedded Project Structure Guide, WTR (HIT Shenzhen) embedded control handbook, 2025

<!-- source: https://github.com/thrzer/WTR-EC-DOC -->
<!-- section: embedded/tutorials -->
<!-- about: Short guide to layering STM32 firmware projects, with encoder driver, PID, filter, interrupt and state machine examples from an FOC motor test bench. -->

A 13-page chapter from the embedded control handbook by members of team WTR, Harbin Institute of Technology (Shenzhen), dated September 2025. It shows how the author organizes STM32 C projects, using a field-oriented control (FOC) motor test bench as the example. It is not tied to one robot.

[Chinese PDF](https://raw.githubusercontent.com/thrzer/WTR-EC-DOC/main/%E7%94%B5%E6%8E%A7%E7%BB%8F%E9%AA%8C%E6%89%8B%E5%86%8C/doc/%E5%B7%A5%E7%A8%8B%E6%A1%86%E6%9E%B6.pdf) · [Repo](https://github.com/thrzer/WTR-EC-DOC) · 13 pages · WTR, Harbin Institute of Technology (Shenzhen)

## Key points

- The code is split into an algorithm layer (FOC math, SVPWM, current sampling), a function module layer (encoder drivers) and an application logic layer, on top of the hardware layer that CubeMX generates.
- Algorithm and module code should hold no global variables. Each module defines its own data type plus the functions that act on it. Globals are acceptable only in the application layer.
- Functions called only from within their own layer should be marked static or inline.
- The generated main.c only sets up peripherals, then calls usermain() in usermain.c, which acts as the real main function. This keeps user code apart from hard-to-read CubeMX output.
- usermain.c should list only top-level threads: state machine, communication and interrupts. Details go into wrapped functions to keep the file short. usermain.h includes all the headers.
- Sampling and control run in timer or ADC interrupts, split into fast and slow ones by required rate. Printing, display and communication run in the main loop or in OS tasks. Too much interrupt load will hang the system.
- A switch-case state machine controls the overall run state, changing commands and suspending or resuming threads. The author suggests drawing the state transition diagram before coding.
- Driver example: MT6701 14-bit magnetic encoder over I2C, with a compile-time choice of software or hardware I2C. Code comments list SCL clocks of 205, 347 and 421 kHz for delay loop counts of 10, 7 and 5.
- Control example: an incremental PID with output clamping and a reset when disabled, plus a first-order low-pass filter (backward difference). Both keep their state in structs passed to the functions by pointer.
- The ADC interrupt example toggles a GPIO pin at entry and exit, so the control loop's run time can be measured from the pin.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Layered architecture and example file tree |
| 2-9 | MT6701 encoder driver: header, software and hardware I2C, angle read |
| 9-11 | PID and low-pass filter code |
| 11-12 | Application logic: usermain.c, main loop and ADC interrupt example |
| 12-13 | Rules for usermain, interrupts, state machine and globals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
