# RoboMaster hardware group learning guide: study plan for new electronics members (2024)

<!-- source: https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide -->
<!-- section: learning/electrical-courses -->
<!-- about: Study outline for new RoboMaster electronics members covering C, soldering, STM32 with CubeMX/HAL, basic circuits and JLCEDA PCB design, with suggested timing and links to Chinese tutorials. -->

A single README that lays out a first-year study order for new hardware (electronics) members: C, soldering, STM32, basic circuits and PCB design. Written by one hardware group member from an unnamed team. It is an outline with links to outside tutorials, not a full course, and holds no board files or code.

[Repository](https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide) · license: CC0-1.0 · last change 2024-06-29

## What you need

- STM32CubeMX with the HAL library
- Keil + CubeMX (called mainstream), CubeIDE, or VSCode/Eclipse + CMake + GCC + CubeMX
- Low-cost STM32 training board, e.g. STM32G030F6P6 with buttons, LEDs, potentiometer and a CH552 DAPLink; target cost under 10 yuan
- Soldering practice board with about 50 surface-mount parts (SOT, SOP, LQFP, 0603)
- Multimeter and access to lab soldering tools
- JLCEDA (PCB design tool, no installation needed)

## Build and run

1. Learn C basics in about 1 month (the author's team uses October): data types, operators, arrays, `if`/`while`/`for`, simple algorithms. Pointers and structs only need to be recognized.
2. Spend about 1 week soldering a practice board, using lab tools instead of buying your own.
3. Spend about 2 months on STM32 with CubeMX and HAL, on real hardware and not in simulation. Focus on GPIO, interrupts, timers, PWM and ADC.
4. Test yourself with a small program: buttons switch an LED between breathing and blinking, and a potentiometer sets brightness or speed.
5. Study basic circuits alongside STM32 or over winter break: transistor and MOSFET switches, push-pull and open-drain outputs, pull-ups, bridges, bootstrap drive, buck converters, op amps, current sensing.
6. Practice reading chip datasheets. At first look only at voltage ratings, package and the typical application circuit.
7. Learn PCB design in JLCEDA: schematic, symbol, footprint, layout, routing, then order a prototype.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide/blob/main/README.md) | The whole guide: hardware group duties, four chapters, a soldering section and links to videos and example projects |
| [`LICENSE`](https://github.com/DonotFreeze/RoboMaster-hardware-group-learning-guide/blob/main/LICENSE) | CC0-1.0 license text |

## Good to know

- Lists five typical hardware group duties: power distribution boards, repair of remotes and batteries, low-cost modules such as IMUs and wireless debuggers, power rune electronics, and supercapacitor modules.
- Supercapacitor control boards call for basic C, STM32 timers/PWM/ADC, a link such as CAN or USART, buck, boost and buck-boost converters, three op amp amplifier circuits, and MOSFET driving.
- Warns that building supercapacitor modules is about as dangerous as drone test flights or machining, and should not be tried without solid basics.
- Says few members can study supercapacitors in depth by their second year on teams led by second-year students. Most adapt open-source designs or maintain an older member's board.
- For power distribution boards it names CAN, RS485 and USART wiring, design rules, copper pours, differential pairs and copper current capacity (with a calculator link), but gives no worked example.
- Power runes matter only to teams entering the University Championship (RMUC). Topics named: microcontroller pin functions, WS2812/SK6812 LED wiring, LED dimming, light and main board layout, and hit triggering.
- Links outside projects: GY-H1 six-axis IMU, WCH32 + LoRa and ESP32 wireless DAPLinks, a temporary battery holder and a CH343P USB-to-serial board. Also links forum posts on remote firmware and TB47 batteries.
- The linked tutorials are mostly Bilibili videos in Chinese. The PCB chapter is short: reasons to use JLCEDA and four definitions, with no layout walkthrough.
- Last changed 2024-06-29. CC0-1.0 license. A QQ chat group for RoboMaster hardware members is listed: 826872833.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
