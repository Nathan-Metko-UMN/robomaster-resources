# TI OPA1655 / OPA1656 low-noise FET-input op amp datasheet (Chinese edition, Rev. C)

<!-- source: https://github.com/ZZ8874-001/Armor_Cmzy26_081 -->
<!-- section: electrical/design-skills -->
<!-- about: TI datasheet for the OPA1655/OPA1656 low-noise op amps; mostly in English already, with supply limits, specs, example circuits and layout advice. -->

Texas Instruments datasheet for the OPA1655 (single) and OPA1656 (dual) audio op amps, stored in the ZZ8874-001/Armor_Cmzy26_081 repository. Only the first page and some notices are in Chinese; the rest is English. TI's English original is SBOS901, and TI says the English version takes priority.

[Chinese PDF](https://raw.githubusercontent.com/ZZ8874-001/Armor_Cmzy26_081/main/Docs/opa1656.pdf) · [Repo](https://github.com/ZZ8874-001/Armor_Cmzy26_081) · 43 pages

## Key points

- You probably do not need this copy: specifications, graphs, application circuits and layout advice are already in English. Search ti.com for SBOS901 to get the current English version.
- The file does not mention RoboMaster and does not say how the part is used in the repository that hosts it. Check that project's schematic for the actual circuit.
- Supply range is 4.5 V to 36 V single or ±2.25 V to ±18 V dual, with 40 V absolute maximum. It cannot run from a 3.3 V rail. Quiescent current is 3.9 mA typical per channel.
- The input range stops 2.25 V below the positive supply but reaches the negative rail. On a 5 V single supply, that leaves inputs of about 0 to 2.75 V. The output swings to within 0.25 V of each rail with a 2 kΩ load.
- Speed: 53 MHz gain-bandwidth product (measured at a gain of 100), 20 MHz unity-gain bandwidth, 24 V/µs slew rate, and 800 ns settling to 0.01% for a 10 V step.
- Noise is 4.3 nV/√Hz at 1 kHz and 2.9 nV/√Hz at 10 kHz, with 6 fA/√Hz current noise. Input bias current is about 10 pA, so it suits high-impedance sources.
- Offset voltage is ±0.5 mV typical and ±1 mV maximum, with drift up to 2 µV/°C. Allow for this in high-gain DC measurements.
- Short-circuit output current is ±100 mA, and the listed capacitive load drive is 100 pF. The overshoot graphs compare 0, 25 and 50 Ω series output resistors for larger capacitive loads.
- Limit input current to 10 mA if a signal can go beyond the supply rails. If the supply cannot absorb that current, TI suggests external Zener diodes on the supply pins.
- Layout advice: put a low-ESR 0.1 µF ceramic capacitor at each supply pin, keep input traces short and away from supply and output traces, and place the feedback resistors next to the inverting input.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Chinese summary: features, uses, package options |
| 3 | Pinouts for both parts |
| 4-5 | Absolute maximums, operating conditions, thermal data |
| 6-8 | Electrical characteristics |
| 9-15 | Typical performance graphs |
| 16-19 | Internal structure, input protection, EMI rejection |
| 20 | Noise calculation for gain circuits |
| 21-27 | Example circuits: phono preamp, headphone amp, tone control, guitar input |
| 28-29 | Power supply and PCB layout advice |
| 30-31 | Simulation tools, evaluation boards, related documents |
| 32-36 | Orderable part numbers and packing data |
| 37-42 | SOT-23-5 and SOIC-8 drawings and PCB footprints |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
