# Harbin Engineering University: hardware and supercapacitor sharing slides, RMUL 2022

<!-- source: https://bbs.robomaster.com/wiki/697214/8869 -->
<!-- section: electrical/supercapacitors -->
<!-- about: Slides on a low-cost supercapacitor power board driven by the RoboMaster C board, plus slip ring and wiring tips, from Harbin Engineering University. -->

Slides from a hardware group member of Harbin Engineering University's Chuangmeng Zhiyi team, given at the RMUL 2022 Heilongjiang exchange session. They cover slip rings, wiring and a low-cost supercapacitor power board. Rules have changed since 2022, so check current energy and power limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/24/211136cnncgip1nbnqcbib.attach/RMUL%E9%BB%91%E9%BE%99%E6%B1%9F%E5%8C%BA%E5%9F%9F%E4%BA%A4%E6%B5%81%E4%BC%9A03-%E7%A1%AC%E4%BB%B6%E8%AE%BE%E8%AE%A1%E5%88%86%E4%BA%AB%E5%8F%8A%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E6%8A%80%E6%9C%AF%E7%BB%8F%E9%AA%8C%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8869) · 24 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2022

## Key points

- Core idea: a supercapacitor system is one DC-DC board with controllable input or output power, with the capacitor bank wired directly in parallel with the chassis motors. The bank acts as an energy pool.
- The referee system's chassis output always feeds the bank, and the motors always draw from it. Whether the bank charges or discharges depends only on whether motor power is below or above the charging power.
- To save cost and simplify the circuit, the team skips output current measurement, which it considers unnecessary. Output voltage is still measured, by op-amp, INA226 power meter or the RoboMaster C board.
- The C board has no user DAC output, so the team low-pass filters a PWM signal into an analog voltage at the op-amp's inverting input. The voltage-to-current relation is found by circuit analysis and tests, then stored in the MCU.
- The C board's voltage feedback is then used to regulate the power board's output power.
- Parts suggested around the converter: LM5060, a relay or BST433P as high-side switch; a Schottky diode, LM5050, LTC4357, back-to-back MOSFETs or a ready-made module as the ideal diode.
- Capacitor bank advice: keep nominal energy at or below 2000 (no unit given, presumably joules), always fit a balancing board, watch that board's heat, and check the internal resistance of each cell.
- For digital supplies, voltage and current loops run in competition and the smaller duty cycle wins. Buck example: 26.5 V in, 23.7 V out, 5.0 A limit. Above a 4.74 ohm load the voltage loop controls at about 89% duty; below it the current loop does.
- Slip rings: give the 2006 motor enough current capacity on infantry with top or semi-bottom ammo feed, keep spare signal and network wires, avoid soldering thick wire directly to thin, and keep camera signals off the ring.
- The team uses slip ring adapter boards with DB25 (rated 3 A/10 A) or 5557 (rated 9 A) connectors. It prefers silicone wire for flexibility and heat resistance, and glues XT30 and similar connectors.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Part selection, sourcing and PCB layout checklist |
| 5-6 | Slip ring wiring and adapter boards |
| 7 | Wire choice and connector care |
| 9-11 | How a supercapacitor power board works, energy flow, topology |
| 12-13 | High-side switch, ideal diode and measurement choices |
| 14-15 | Simple supercapacitor scheme (slides with almost no text) |
| 16 | Setting output current with the C board's PWM |
| 17 | Choosing the capacitor bank |
| 19-20 | Digital supply: single voltage loop and single current loop |
| 21-22 | Competing voltage and current loops, worked example |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
