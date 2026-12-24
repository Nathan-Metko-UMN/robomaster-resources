# Supercapacitor power control talk, Harbin Institute of Technology (Weihai), 2021 season

<!-- source: https://bbs.robomaster.com/wiki/697214/7947 -->
<!-- section: electrical/supercapacitors -->
<!-- about: 2021 slides on a supercapacitor module using LT3790 buck-boost converters and an STM32F103, with an efficiency-based power control loop. -->

Slides from a guest talk at the RMUL 2021 Shandong regional exchange meeting by a presenter from Harbin Institute of Technology, Weihai. They explain a supercapacitor module built from off-the-shelf converters. The talk dates from February 2021, so check current power and supercapacitor rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202102/04/151529yvdhh9zj7q9vih7o.attach/%E5%93%88%E5%B7%A5%E5%A4%A7%E5%A8%81%E6%B5%B7-%E5%B2%B3%E6%99%A8%E6%98%8A%EF%BC%9A%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7947) · 19 pages · Harbin Institute of Technology, Weihai · 2021

## Key points

- Goal: charge the capacitors at constant, adjustable power so chassis draw stays within the referee limit, while still feeding the motors a steady 24 V as capacitor voltage swings widely. Output must also shut off when the referee system cuts power.
- Power stage: a purchased LT3790 buck-boost module handles charging. It holds the output voltage but lowers it when the current limit is reached, and an external analog signal sets that limit. The same type of module regulates the capacitor output for the chassis.
- Control board: an STM32F103RCT6 measures referee-side input voltage and current plus capacitor voltage by ADC, and sets the charger's current limit through its DAC.
- Calibration: ADC and DAC readings suffer mainly from offset and gain error. The team measured set values against actual values and corrected both with a straight-line fit.
- Control idea: the converter closes the current loop in hardware, so firmware only sets charging power (current times capacitor voltage). Total referee-side draw follows from that through converter efficiency.
- Algorithm: start briefly at a low open-loop power, compute efficiency from measured input power, then reuse that efficiency to choose the next power setting. This works because efficiency barely changes between fast control cycles.
- Stability lessons: the method is equivalent to a PI controller, and a derivative term was added to cut overshoot and oscillation. Filter error can make the computed efficiency wildly wrong and the loop diverge, so the value is clamped.
- Claimed result: stable constant-power charging with power error generally within 0.5 W.
- Buffer energy: the module reads remaining buffer energy from the referee system and deliberately exceeds the limit a little to use it. A proportional-only controller with some margin is enough, since the inner loop is accurate and fast.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements for the module |
| 6-9 | Hardware: LT3790 converters, control board, main assembly |
| 11 | Drivers and ADC/DAC calibration |
| 12-13 | Control concept and core algorithm |
| 14-15 | Derivative term, efficiency clamp, accuracy |
| 16 | Using referee buffer energy |
| 17-19 | Control results section (little or no extractable text) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
