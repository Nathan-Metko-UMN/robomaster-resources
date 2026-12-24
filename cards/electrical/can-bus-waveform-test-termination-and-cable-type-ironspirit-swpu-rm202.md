# CAN Bus Waveform Test: Termination and Cable Type, ironSpirit (SWPU), RM2025

<!-- source: https://bbs.robomaster.com/article/557395 -->
<!-- section: electrical/communication -->
<!-- about: Short oscilloscope test showing how 120 ohm termination at both ends and shielded twisted pair affect CAN FD signal quality. -->

One-page bench test by team ironSpirit of Southwest Petroleum University, posted April 2025 as part 5 of a motor getting-started series. It compares oscilloscope waveforms of a CAN bus with one or two 120 ohm resistors, on plain wire and on shielded twisted pair.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/60a058eb092243aeb62bcc550892b57f1768399534829/5.%20%E7%94%B5%E6%9C%BA%E4%B8%8A%E6%89%8B%E6%B5%81%E7%A8%8B%28%E4%BA%94%29-CAN%E6%80%BB%E7%BA%BF%E6%B3%A2%E5%BD%A2%E7%9A%84%E7%AE%80%E5%8D%95%E6%B5%8B%E8%AF%95.pdf) · [Forum post](https://bbs.robomaster.com/article/557395) · 1 page · ironSpirit, Southwest Petroleum University · 2025

## Key points

- Setup: a DM-MC02 board (STM32H723) runs the bare-metal dm_ctrl (h7 fdcan) v1.0 example, with FDCAN at 1 Mbit/s arbitration and 5 Mbit/s data rate.
- Bus load: 10 data frames every 1 ms, or 10,000 frames per second. The scope probe uses a spring ground contact, with ground on CAN L and the tip on CAN H.
- Termination mattered most. With a single 120 ohm resistor the signal showed strong noise and ringing and was far from a square wave.
- With a 120 ohm resistor at each end of the bus, the waveform became a clean square wave with clearly less noise.
- Shielded twisted pair looked only slightly quieter than plain wire, a gap hard to see by eye. The team still recommends it for better interference resistance.
- The team says the test is simple and not rigorous. Treat it as a way to look for bus faults and check other sources; the text gives no measured voltages or error counts.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Test setup, four waveform comparisons, conclusion and wiring advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
