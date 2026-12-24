# Choosing Resistors and Capacitors: a two-page circuit design Q&A (shared 2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short beginner Q&A on resistor and capacitor packages, decoupling, pull-ups, crystal capacitors and logic fan-out, with a few outdated figures. -->

A two-page beginner Q&A on picking resistor and capacitor packages, values and placement, shared in a RoboMaster forum post dated 2015-10-20. Author and team are not stated. It is general electronics advice, not tied to a robot or rules, and some figures are outdated or wrong.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210029l28g22x5sfq3qsw8.attach/%E7%94%B5%E9%98%BB%E7%94%B5%E5%AE%B9%E7%9A%84%E9%80%89%E6%8B%A9.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Package size: resistors grow with power rating, capacitors with capacitance and voltage rating. The author says to confirm against the part's datasheet.
- Resistor power: 0.125 W or 0.25 W, usually in 0603 or 0805, is the normal choice. Current sensing or current limiting needs about 0.5 to 3 W and a larger package.
- Series resistors between chip pins (the question cites 22 ohm) reduce crosstalk and sometimes limit surge current on signal lines. Values are usually below 100 ohm.
- Decoupling: place capacitors as close to the power pins as possible. 0.1 uF is the usual value, and adding 10 uF in parallel covers both supply dips and noise. Rule of thumb: 0.1 uF for 10 MHz noise, 0.01 uF for 100 MHz. Add one extra capacitor of about 1 uF for every 10 or so chips.
- The author advises against aluminum electrolytics for decoupling, because their rolled construction acts like an inductor at high frequency. Tantalum or polycarbonate types are suggested.
- Typical values given: pull-ups 4.7k to 10k, pull-downs 10k to 100k, crystal load capacitors 30 pF at 11.0592 MHz and 22 pF at about 22 MHz. Our note: calculate crystal capacitors from the crystal's datasheet.
- A 0.01 uF / 2 kV capacitor at a USB socket is explained as a safety-type part for EMC and filtering, chosen so that a failure does not create a shock hazard.
- Logic loading: a typical gate has 1 to 5 inputs (8 at most) and drives about 8 gates of the same type, while a driver chip can drive up to 25.
- Our caution: the text gives 5 uH stray inductance for a 0.1 uF capacitor, but its own 7 MHz resonance figure only works with 5 nH. Its claims that 0603 stops at 2.2 uF and that 10 uF does not come in 0805 are also out of date.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Package choice, series resistors, decoupling capacitors, 5 V TTL vs CMOS |
| 1-2 | Follow-up questions on rule-of-thumb values and power ratings |
| 2 | Crystal capacitors, pull-up and pull-down values, resistor power, 2 kV USB capacitor, fan-in and fan-out |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
