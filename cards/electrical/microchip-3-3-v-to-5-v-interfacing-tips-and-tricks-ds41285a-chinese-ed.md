# Microchip 3.3 V to 5 V Interfacing Tips and Tricks (DS41285A, Chinese edition, 2006)

<!-- source: https://bbs.robomaster.com/article/4787 -->
<!-- section: electrical/design-skills -->
<!-- about: Microchip's 2006 booklet of 19 circuit recipes for 3.3 V and 5 V systems: supplies, logic level shifting, analog scaling and transistor drive. -->

Chinese edition of a 2006 Microchip booklet with 19 short circuit recipes for powering 3.3 V parts from 5 V and passing digital and analog signals between the two. It is a general electronics reference shared in a RoboMaster resource post, not a team document. It says Microchip's English original is the one to rely on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201808/17/083924viekefh6vkkekvcx.attach/3.3V%E8%87%B35.0V%E8%BF%9E%E6%8E%A5%E6%8A%80%E5%B7%A7%E5%92%8C%E8%AF%80%E7%AA%8D.pdf) · [Forum post](https://bbs.robomaster.com/article/4787) · 56 pages

## Key points

- Supply choice: the comparison table lists about 60% efficiency for both a Zener shunt and an LDO, and 93% for a buck converter. Regulation is about 10% for the Zener and 0.4% for the other two.
- Ordinary three-terminal linear regulators need 2.0-3.0 V of headroom, so they cannot reliably make 3.3 V from 5 V. Use an LDO, and note that a very low quiescent current improves light-load efficiency but slows the response to line and load steps.
- Buck converter starting values: size the inductor for peak-to-peak ripple of 10% of maximum load current, and pick the output capacitor so the LC characteristic impedance equals the load resistance.
- A 3.3 V LVCMOS output can drive a 5 V TTL input directly (3.0 V high against a 2.0 V threshold). It cannot reliably drive 5 V CMOS, which needs 3.5 V, so add a MOSFET, diode offset, comparator or translator chip. One-way translators suit SPI; I2C needs a bidirectional one.
- For the one-MOSFET shifter, switching time is about 3 x R1 x (input + stray capacitance). A smaller pull-up is faster but draws more current when the 5 V input is low.
- 5 V into a 3.3 V pin: connect directly only if the pin is 5 V tolerant. Otherwise add a series resistor so clamp diode current stays in the microamp range, since too much can cause latch-up.
- Diode clamps push current into the 3.3 V rail and can raise it when the rail is lightly loaded. A transistor clamp sends most of that current to ground instead.
- Resistor divider for 5 V to 3.3 V: R1 = 0.515 x R2. The example (35 pF, 1 us rise time) prints maximums of about 8.2 k and 15.9 k. Its last step multiplies by 0.66 where its own R = 0.66 x R1 calls for dividing, so the true limits are nearer 18.8 k and 36.5 k; the printed values are safe.
- Analog signals: going up, an op-amp stage either scales 3.3 V to full 5 V range or shifts the midpoint from 1.65 V to 2.50 V at unity gain. Going down, use a 1.7:3.3 divider with a unity-gain op-amp buffer. With the divider ahead of the buffer, the op-amp can run from 3.3 V.
- At 3.3 V, choose MOSFETs whose on-resistance is specified at 3 V gate drive or less; threshold voltage alone is not enough. The IRF7467 qualifies (35 mOhm max at 2.8 V), while the IRF7201 is only specified down to 4.5 V.
- Driving a bipolar transistor from a 3 V pin needs a smaller base resistor than from 5 V: 4.14 k against 7.74 k in the example (40 V, 400 ohm load, gain 180). Raising base current to 1-2 mA ensures saturation.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Table of contents for the 19 tips |
| 7-15 | Making 3.3 V from 5 V: LDO, Zener, diodes, buck |
| 16 | Logic threshold table for 5 V and 3.3 V families |
| 17-24 | 3.3 V output to 5 V input: direct, MOSFET, diode, comparator |
| 25-28 | 5 V output to 3.3 V input: direct, diode and transistor clamps |
| 29-32 | Resistor divider with rise time calculation |
| 33-34 | Level translator chips for SPI and I2C |
| 35-37 | Analog 3.3 V to 5 V: gain and offset stages |
| 38-44 | Analog 5 V to 3.3 V: attenuators and limiters |
| 45-47 | Driving bipolar transistors, base resistor formula |
| 48-50 | Choosing N-channel MOSFETs for 3.3 V drive |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
