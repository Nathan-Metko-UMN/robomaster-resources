# Wireless charging with ASK feedback, simulation notes (SCNU PIONEER, RM2025)

<!-- source: https://bbs.robomaster.com/article/557769 -->
<!-- section: electrical/wireless-charging -->
<!-- about: Simulation of supercapacitor wireless charging at 100 kHz with Qi-style ASK data feedback, covering topology choice and decoding; no hardware test. -->

Write-up of a Simulink simulation by a member of team PIONEER, South China Normal University, for the 2025 season. It covers wireless charging of a supercapacitor bank with data sent back over the same coils. Simulation only: no hardware was built, and the author warns of possible bugs.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/b2ad0117b76a4089939b75ba96f67abc/%E3%80%90RM2025-%E6%97%A0%E7%BA%BF%E5%85%85%E7%94%B5%E5%B8%A6ASK%E9%80%9A%E4%BF%A1%E4%BB%BF%E7%9C%9F%E3%80%91%E5%8D%8E%E5%8D%97%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6-PIONEER%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/557769) · 13 pages · PIONEER, South China Normal University · 2025

## Key points

- Power stage: one parallel LC resonant stage on the transmitter and a series capacitor on the receiver, charging the supercapacitors directly. Extra conversion stages were left out to cut losses and complexity.
- Open loop, the output acts like a current source. Constant-power charging needs the receiver to report charge voltage and current to the transmitter; that closed loop was never finished.
- Why constant current: with 24 V in, 16 uH coils and 100 kHz, the author calculates about 3.04 A at full coupling, with current rising as coupling falls, so duty cycle must be cut back. It can charge under any condition.
- Why not constant voltage: output is capped by the 24 V bridge input, so filling a 27 V capacitor bank would need an added boost stage.
- The compensation layout was picked by trial in simulation. Coil current and series-coil voltage gave poor communication signals, while the voltage on the transmitter's parallel resonant capacitor followed the data well.
- Data link: the receiver switches a load capacitor to modulate the signal (ASK), using the differential bi-phase code from the Qi standard. The code's constant transitions give the decoder fresh high and low references.
- Sampling: read the resonant capacitor voltage at its peaks (90 or 270 degrees), timed from the transmitter's own bridge phase. One sample per short code interval is enough and avoids glitches.
- Decoding: track decaying maximum and minimum envelopes, then judge each sample by its position between them. Hysteresis is required, because readings near 0.5 cause errors, mostly in long 0 symbols.
- Simulated result: sine and cosine test channels at 20 kbps (the author cites 2 kbps as the Qi recommendation) tracked steadily after the first packet, which read as 0. The author says the envelope method also copes with coupling changes and startup.
- Known gaps: the simulation uses a helper frame-sync signal and does not check for the mandatory transition between symbols. The author advises adding that error check in real hardware.
- Simulation files are at https://gitee.com/alpine_1/2025_wireless_charger, including a spreadsheet with the encoder and decoder logic. The document states an MIT license.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Background, repository link, power stage overview |
| 2-3 | Constant current versus constant voltage, with formulas |
| 3-6 | Transmit side: bit stream, bi-phase coding, capacitor switching |
| 6-7 | Receive side: when to sample the resonant voltage |
| 7-8 | Maximum and minimum envelope detection |
| 9 | Hysteresis, decoding and missing error checks |
| 10-12 | Simulated link results, coupling change and startup |
| 12-13 | Unfinished power loop, revision history, license |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
