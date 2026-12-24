# Eight illustrated power supply design tips (Power Integrations content, shared 2018)

<!-- source: https://bbs.robomaster.com/article/4787 -->
<!-- section: electrical/design-skills -->
<!-- about: Eight short circuit tips from Power Integrations, mostly for AC/DC flyback supplies, including soft start, shunt regulation and a constant-current source. -->

An 11-page Chinese compilation of eight short circuit tips credited to Power Integrations, shared in a RoboMaster resource post in 2018. It covers mostly mains-powered AC/DC flyback supplies, not robot battery electronics, and names no team or robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201808/17/083932eykycudcrc1hc6oj.attach/%E5%B8%B8%E7%94%A8%E7%94%B5%E6%BA%90%E8%AE%BE%E8%AE%A1%E6%8A%80%E5%B7%A7%E5%9B%BE%E8%A7%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/4787) · 11 pages

## Key points

- Relevance: almost everything here concerns isolated supplies fed from AC mains. For a 24 V robot, the soft-start switch (tip 8), the constant-current source (tip 7) and the shunt regulator idea (tip 3) carry over best.
- Soft start: a series BJT switching a 12 V, 100 mA output into a large capacitor sees a big turn-on current spike. One added capacitor acts as extra Miller capacitance and slows the collector dv/dt, so a small, cheap transistor is enough.
- Sizing that capacitor: choose it so that its value times the wanted output dv/dt equals the current through base resistor R1. R1 itself must still saturate the transistor at minimum beta and maximum load.
- Floating current source: two transistors feed about 600 uA to the bypass pin of a TinySwitch-III, so the chip can start below its usual 50 V minimum drain voltage. The NPN dominates up to about 50 VDC, and the PNP takes over toward 375 VDC.
- Active shunt regulator: when the 5 V rail drifts more than about 100 mV from its normal 1.7 V gap above the 3.3 V rail, transistors pass current from 5 V to 3.3 V. Dissipation is 66% lower than with a shunt to ground.
- Dual-output flyback (5 V 2 A and 12 V 3 A): a ferrite magnetic amplifier keeps the 12 V rail within 5% at zero load. Input power stays under 1 W with 300 mW on the 5 V rail.
- Overload protection without a sense resistor or fuse: when the 5 V rail is overloaded, the active dummy load on the 12 V rail draws heavy current. The drop across its resistor triggers the existing overvoltage crowbar circuit.
- StackFET: a 600 V MOSFET stacked on an integrated switcher (LNK304) gives a 3 W supply that runs from 57 to 580 VAC. A 450 V Zener clamp splits the voltage stress between the two devices.
- EMI: fast-recovery diodes in the mains bridge remove the need for parallel snubber capacitors. Only two of the four diodes have to be the fast type, one in each conducting pair.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Ferrite magnetic amplifier for a dual-output flyback |
| 2 | Overload protection using the existing crowbar circuit |
| 2-4 | Active shunt regulator versus dummy load |
| 4-5 | StackFET wide-input 3 W supply |
| 5-6 | Forward converter reset detection with TopSwitch-GX |
| 6-8 | Fast-recovery bridge diodes and EMI filtering |
| 8-10 | Floating constant-current source for wide input range |
| 10-11 | Soft-start output switch that limits the current spike |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
