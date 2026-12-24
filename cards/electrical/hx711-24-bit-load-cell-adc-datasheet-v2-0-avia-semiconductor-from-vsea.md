# HX711 24-bit load cell ADC datasheet V2.0 (Avia Semiconductor), from vseasky armor-plate repo

<!-- source: https://github.com/vseasky/armor-plate -->
<!-- section: electrical/sensors -->
<!-- about: Datasheet for the HX711 24-bit bridge sensor ADC: gains, 10/80 Hz rates, serial timing, regulator wiring, reference circuits and sample drivers. -->

Chinese datasheet (V2.0) for the HX711, a 24-bit ADC made for weighing scales and bridge sensors. It is a chip vendor document, not a team report; it is stored in the vseasky/armor-plate repository, a RoboMaster armor plate project.

[Chinese PDF](https://raw.githubusercontent.com/vseasky/armor-plate/main/%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/C43656_HX711_2020-11-05.PDF) · [Repo](https://github.com/vseasky/armor-plate) · 11 pages · vseasky (repository owner; team not stated)

## Key points

- Two differential inputs share one amplifier. Channel A has gain 128 or 64 (full scale about 20 mV or 40 mV either way) for the bridge sensor; channel B is fixed at gain 32 (about 80 mV) for side jobs such as battery voltage.
- Output rate is only 10 Hz (RATE pin low) or 80 Hz (RATE high) on the internal clock. After power-up, reset, or a gain or channel change, valid data takes four output periods: 400 ms or 50 ms. Check this before using it to sense fast impacts.
- At gain 128 and 10 Hz the typical figures are 19.7 effective bits, 17.3 noise-free bits and 50 nV rms input noise. Noise rises to 90 nV rms at 80 Hz.
- Supply is 2.6 to 5.5 V, with roughly 1.5 mA analog and 0.1 mA digital current in normal use. The rated temperature range is -40 to +85 C.
- There are no registers to program. Wait for DOUT to go low, then clock out 24 bits, MSB first, in two's complement. The total pulse count sets the next conversion: 25 = A at 128, 26 = B at 32, 27 = A at 64. Any other count causes serial errors.
- Keep each PD_SCK high pulse between 0.2 and 50 microseconds. Holding it high for more than 60 microseconds powers the chip down, so a long interrupt in the middle of a read can break it. Pulling it low resets the chip and keeps the earlier gain and channel.
- The on-chip regulator can power both sensor and ADC through an external PNP transistor (S8550 suggested). Two resistors set the voltage from the 1.25 V reference: 1.25 x (R1+R2)/R2, kept at least 100 mV below the regulator supply.
- If the regulator is unused, tie VSUP to the higher of DVDD and AVDD, ground VFB and leave BASE open. Ground XI to use the internal oscillator.
- Layout and wiring advice: never leave RATE, XI or PD_SCK floating, since they have no internal pull resistors. Set the MCU pin on DOUT as a plain input without pulls, and run sensor and ADC from the same analog supply.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Overview, features and block diagram |
| 2 | Pinout and pin functions |
| 3 | Electrical characteristics |
| 4 | Inputs, supply, clock and serial protocol |
| 5 | Timing diagram, reset and power-down |
| 6-7 | Reference schematics and single-layer PCB layout |
| 8-9 | Sample drivers in 8051 assembly and C |
| 10 | SOP-16 package dimensions and usage notes |
| 11 | Revision history |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
