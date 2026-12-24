# Stepper Motors: Principles and Use (shared primer, posted 2016)

<!-- source: https://bbs.robomaster.com/article/2129 -->
<!-- section: learning/electrical-courses -->
<!-- about: Stepper motor primer covering working principles, motor and driver selection, resonance, power supply sizing and microstepping. -->

A 17-page compilation on stepper motors: a motor maker's selection guide, a 14-question FAQ and a paper on microstepping drive. Shared as a forum post in February 2016, no team named. It is general theory, not tied to a robot or rule set, and some parts and drivers it names are dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201602/02/210302yp6pdblsppqyo3po.attach/%E6%AD%A5%E8%BF%9B%E7%94%B5%E6%9C%BA%E5%8E%9F%E7%90%86%E5%8F%8A%E4%BD%BF%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/2129) · 17 pages

## Key points

- Sizing order: choose step angle from the load's required resolution at the motor shaft, then static torque, then current from the torque-frequency curve. Pick the motor before the driver.
- Static torque should be about 2-3 times the friction load. Inertia dominates while accelerating, friction at constant speed; use a larger frame size for high-inertia loads.
- Torque falls with speed because winding back-EMF cuts phase current. For more torque at speed, raise the drive voltage and choose a low-inductance, high-current motor.
- Suggested DC drive voltages: 24-36 V for 57BYG frames, 50 V for 86BYG, above 80 V for 110BYG. Except on motors marked 12 V, the voltage on the label is not the drive voltage.
- Resonance sits near 180-250 pulses/s at 1.8° per step, or about 400 at 0.9°. Avoid it by changing the reduction ratio, microstepping, using a smaller step angle or adding damping.
- Best working range is 1000-3000 pulses/s at 0.9° per step, and under 1000 rpm. Avoid full-step mode because it vibrates most.
- Above the no-load start frequency a motor stalls or loses steps, and the limit is lower under load. Start slow and ramp the pulse rate up.
- Microstepping mainly smooths motion and does not guarantee accuracy. A 1.8° motor at 4 microsteps resolves 0.45° per pulse, but real accuracy depends on how well the driver controls current.
- Typical step error is 3-5% of a step and does not accumulate. A case temperature of 80-90 °C is called normal, since the magnets lose strength only above about 130 °C.
- Supply current: 1.1-1.3 times the driver's phase current for a linear supply, 1.5-2.0 times for a switching supply. Swap A+ and A- (or B+ and B-) to reverse a two-phase motor.
- Four-phase motor on a two-phase driver: series wiring needs 0.7 times the phase current and runs cooler; parallel needs 1.4 times, suits high speed and runs hotter.
- The microstepping paper drives a three-phase motor from an AT89C51 and three DAC0830 chips, up to 128 microsteps. One 128-entry current table serves every setting by skipping entries.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | How reluctance and hybrid stepper motors work |
| 4-5 | Static and dynamic terms, torque-frequency curve, resonance |
| 5-7 | Drive system, pulse signals, driver wiring |
| 7-9 | Motor selection, power formulas, usage cautions |
| 10-11 | Basic parameters and characteristics |
| 11-13 | 14-question FAQ |
| 14 | What microstepping does and does not do |
| 14-17 | Multi-level microstepping driver design |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
