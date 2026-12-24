# Filter, Decoupling and Bypass Capacitors: What Each Does (circuit design notes, 2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Two-page 2015 primer on filter, decoupling and bypass capacitors, with typical values, selection rules and our notes on two doubtful figures. -->

A 2-page, text-only primer on filter, decoupling and bypass capacitors, dated October 2015 and shared in a forum post of circuit design materials. No author or team is named. It is general electronics, not tied to a robot or season, and some of its numbers are wrong.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210032cgjg7bc3c3wpzlvu.attach/%E6%BB%A4%E6%B3%A2%E7%94%B5%E5%AE%B9%E3%80%81%E5%8E%BB%E8%80%A6%E7%94%B5%E5%AE%B9%E3%80%81%E6%97%81%E8%B7%AF%E7%94%B5%E5%AE%B9%E4%BD%9C%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Three roles: filter capacitors smooth rectified DC, decoupling capacitors keep switching current from disturbing the shared supply, and bypass capacitors give high-frequency noise a low-impedance path. The opening also mentions stopping amplifier self-oscillation and passing AC around a resistor.
- Why capacitors sit at the VCC pin: trace inductance blocks fast current from a distant supply, so a nearby capacitor acts as a local reservoir. The text compares it to a rooftop water tank fed by a far-off reservoir.
- Its way to tell them apart: bypass capacitors clean noise arriving on a circuit's input, while decoupling capacitors stop a circuit's own output switching from disturbing others.
- Values given: 0.1 uF or 0.01 uF for high-frequency bypass and 10 uF or more for decoupling, sized from current, allowed ripple and duration. It later calls 0.1 uF the typical decoupling value for digital circuits, so it is not consistent. Large capacitors do little against very high frequencies.
- A real capacitor behaves as a series RLC, so its impedance curve is V-shaped with a minimum equal to its ESR at resonance. The dielectric changes the curve, so the text suggests several capacitors in parallel as the safe choice.
- Rules of thumb: C = 1/F, giving 0.1 uF for 10 MHz and 0.01 uF for 100 MHz, plus one bulk capacitor of about 10 uF for every 10 or so ICs. It prefers tantalum or polycarbonate, since rolled electrolytics look inductive at high frequency.
- Our check: it pairs 0.1 uF with 5 uH of stray inductance and a 7 MHz resonance. That only works with 5 nH, so the unit looks like a typo.
- Our check: it says 1 uF and 10 uF parts resonate above 20 MHz and handle high frequencies better than 0.1 uF. At equal stray inductance a larger capacitor resonates lower, so use datasheet impedance curves instead.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Roles of the three capacitor types; decoupling as local energy storage |
| 1-2 | Bypass versus decoupling |
| 2 | Typical values, RLC model and impedance curve, resonance figures, selection rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
