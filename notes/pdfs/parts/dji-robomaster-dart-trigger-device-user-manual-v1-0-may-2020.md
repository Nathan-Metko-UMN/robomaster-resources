# DJI RoboMaster Dart Trigger Device User Manual V1.0 (May 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/810120 -->
<!-- section: parts/referee-parts -->
<!-- about: DJI's 2020 manual for the dart trigger: dimensions, mounting, 5 V wiring, keep-out areas, light states and mode switching. -->

DJI's official manual for the dart trigger, the soft nose unit that identifies a dart to the dart detection module by infrared. Version 1.0 dates from May 2020, so check the current season's rules and build specs before relying on its dimensions or behavior.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/936b6f8cf6ba4d35abcdf886208403f11760846178645/RoboMaster%E9%A3%9E%E9%95%96%E8%A7%A6%E5%8F%91%E8%A3%85%E7%BD%AE%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/810120) · 6 pages · DJI RoboMaster (official) · 2020

## Key points

- Function: on impact, the detection module reads an infrared signal from the trigger to confirm which side attacked. Red or blue visible light also marks the dart's team and flight path.
- Electrical: 5 V input, 1.5 W (measured at 25 C with good ventilation), through a 3-pin 2.54 mm cable. Only two pins are labeled: GND and +5V.
- Mechanical: TPU shell, 20 g, rated for 0 to 55 C. The body is hollow with a 17.30 mm diameter bore, and the drawing on page 3 gives the remaining dimensions in mm.
- Mounting: fix it to the dart nose with at least four M2.5 screws, two per mounting ear, ideally with washers. The logo side faces up. Do not pull hard on the TPU shell, because it can tear.
- Keep-out rule: dart structure must not block the trigger's top, bottom, left or right side. A camera for visual guidance can sit in the hollow center if it stays inside the shaded area shown on page 4.
- Setup window: the first 3 s after power-on are for setting color or mode. After that, or once a setting is made, it enters the working state, where acceleration or impact turns the light on for 5 s, and each new event restarts the timer.
- Student mode is the factory default. At power-on the last color lights steadily for 3 s, then goes out. A standard NEC protocol signal in that window swaps the color, confirmed by three flashes.
- Competition mode flashes the last color at 3 Hz during the 3 s setup window and ignores standard NEC signals. Only the match check-in tool can set the color or switch the unit into or out of this mode, and only during setup.
- Fault sign: alternating red and blue flashes in any state mean hardware damage. Replace the unit before the match.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes, introduction, part labels and cable pins |
| 3 | Dimension drawing and installation steps |
| 4 | Areas that must stay uncovered and camera space in the cavity |
| 5 | Light states, student mode and competition mode |
| 6 | Specifications |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
