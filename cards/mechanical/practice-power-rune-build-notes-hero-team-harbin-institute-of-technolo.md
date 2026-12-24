# Practice power rune build notes, HERO team, Harbin Institute of Technology (Weihai), RM2019

<!-- source: https://bbs.robomaster.com/article/5787 -->
<!-- section: mechanical/field-props -->
<!-- about: Five-page guide to building a practice power rune for RM2019: frame, shaft drive, power supply, controllers, parts and hit-sensor filter changes. -->

Short build guide by the HERO team of Harbin Institute of Technology, Weihai, for a home-made copy of the 2019 power rune used for practice. Dated April 2019; check its size and light pattern against the current rules before copying it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/07/202127aohh220ovzprrs2x.attach/%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%EF%BC%88%E5%A8%81%E6%B5%B7%EF%BC%89HERO%E8%83%BD%E9%87%8F%E6%9C%BA%E5%85%B3%E5%BC%80%E6%BA%90%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/5787) · 5 pages · HERO, Harbin Institute of Technology (Weihai) · 2019

## Key points

- Blade frames are aluminum tube. The team traced the rulebook pictures in CAD, then modeled the frame as a SolidWorks weldment, so dimensions are close to the official rune but not exact.
- Each armor target is a 3 mm black acrylic sheet with a vibration sensor. Foam between the acrylic and the aluminum frame keeps a hit on one target from triggering the others.
- The main shaft is a 10 mm smooth rod driven by a 3508 motor at its end. Because the frame is very heavy, the shaft has a long support span and two bearing blocks for stability.
- An old motor mount was reused to save money. It left too little room for the bearing block and jaw coupling, so it was raised with 3D-printed PLA spacers at 100% infill.
- Power is 24 V in, with two buck modules making 12 V and 5 V. The team advises modules rated 5 A or more, since the 12 V light strips and the 5 V LED matrices both draw high current.
- The blades are controlled by an STM32F103VET6 minimum-system board and the center shaft by an STM32F103C8T6. Pin assignments are only in the comments of the separate source code.
- Shopping quantities: about 6.5 m of light strip, 5 hit sensors, and 65 single-color LED matrices each for red and blue. The two colors can share one set of 65 driver modules.
- Hits are read from ENC-03 modules with analog output. Machine vibration caused too much noise, so the filter was changed: remove R4, make R2 680 (unit not stated, presumably ohms) and C2 1 uF, then fine-tune for your frame's stiffness.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Blade frame, armor targets, main shaft and motor mount |
| 4 | Power supply, I/O and pointer to the control code |
| 5 | Parts list, ENC-03 filter change and sensor schematic |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
