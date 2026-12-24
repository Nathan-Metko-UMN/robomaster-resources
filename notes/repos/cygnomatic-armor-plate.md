# armor-plate: handheld practice target made from scrapped RoboMaster armor plates

<!-- source: https://github.com/cygnomatic/armor-plate -->
<!-- section: mechanical/field-props -->
<!-- about: PCB and C firmware that turn scrapped RoboMaster armor plates into rechargeable handheld targets with hit detection, selectable color and ID, and chaining. -->

A PCB design and C firmware that turn a scrapped RoboMaster armor plate into a handheld, battery-powered target that detects projectile hits. Published by the GitHub account cygnomatic in August 2023. The README lists finished features and shows pictures but has no build guide.

[Repository](https://github.com/cygnomatic/armor-plate) · C · 2023 · license: MIT · last change 2023-08-29

## What you need

- Scrapped RoboMaster armor plate from a past season
- Custom PCB from the `PCB/` folder (Altium files, per the index entry)
- Lithium battery that fits inside the plate (size and capacity not stated)
- IP5306 battery charging chip

## Build and run

1. Assembly: glue the PCB to the back of the armor plate and put the battery inside the plate. The board sits outside so the power switch can be reached.
2. Change color: press the plate with even force for 3 seconds, then release.
3. Set ID: press the plate with even force for more than 8 seconds to enter ID mode. Each further press gives one blink and raises the ID by 1.
4. Leave ID mode: restart the plate, or wait 20 seconds for it to exit by itself.
5. Check ID: in normal mode, count the blinks of the LED on the circuit board. The count is the plate ID.
6. Chain plates: connect them to share power and data. If two plates in the chain have the same ID, they light white.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cygnomatic/armor-plate/blob/main/README.md) | Feature list, press controls and pictures, in Chinese |
| [`PCB/`](https://github.com/cygnomatic/armor-plate/tree/main/PCB) | Circuit board design files |
| [`Program/`](https://github.com/cygnomatic/armor-plate/tree/main/Program) | C firmware for the board |
| [`image/`](https://github.com/cygnomatic/armor-plate/tree/main/image) | Pictures, probably those used in the README |
| [`LICENSE`](https://github.com/cygnomatic/armor-plate/blob/main/LICENSE) | MIT license text |

## Good to know

- The README does not name the microcontroller, toolchain, flashing method, parts list or chain connector. Check `PCB/` and `Program/` for these before ordering parts.
- Pressing the plate itself acts as the button for both color and ID settings. The README says presses are debounced.
- Color and ID are saved and restored at the next power-on.
- The lithium battery is rechargeable through the IP5306 charging circuit.
- No figures are given for hit detection accuracy, minimum projectile speed, battery life or the maximum number of chained plates.
- The README does not say which armor plate size or generation the PCB fits. Compare the board outline with your own scrapped plates first.
- The README does not mention any link to the referee system, hit counting or score display.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.
- The repository was created and last changed on the same day, 2023-08-29, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
