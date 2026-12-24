# Radar station information wave: summary of the RMUC V1.3.0 signal-decoding rules

<!-- source: https://github.com/hulepeng0928/RoboMaster_radar_message -->
<!-- section: vision/radar -->
<!-- about: Short rules explainer on decoding the radar station's information and jamming waves: modulation, data gained, jamming levels and penalties. -->

A 4-page explainer of rules version V1.3.0 on decoding the radio signals sent at each radar station, from the GitHub repo hulepeng0928/RoboMaster_radar_message, dated March 2026. Team not stated. It is a rules summary, not a receiver design; check the current manual before relying on it.

[Chinese PDF](https://raw.githubusercontent.com/hulepeng0928/RoboMaster_radar_message/main/%E9%9B%B7%E8%BE%BE%E8%A7%A3%E6%9E%90%E4%BF%A1%E6%81%AF%E6%B3%A2_20260212233824.pdf) · [Repo](https://github.com/hulepeng0928/RoboMaster_radar_message) · 4 pages · 2026

## Key points

- Each radar base holds an official transmitter that sends two signals at once: an information wave carrying the opponent's match data, and a jamming wave on a nearby frequency that carries only a 6-character key.
- The organizer supplies no receiver. Teams must build and mount their own antenna and demodulation circuit on the radar station, or they cannot take part in this contest.
- Modulation is 4-RRC-FSK: four-level FSK with the usual Gaussian filter replaced by a root-raised-cosine type filter. Bit pairs map to frequency levels as 00 = -3, 01 = -1, 10 = +1, 11 = +3.
- V1.3.0 adds a bandwidth formula, B = 2 x (delta-f + Bstop) with Bstop = 0.02 MHz. The author equates delta-f with symbol rate and suggests using the result to cross-check the official parameter table.
- A decoded information wave gives seven data sets: enemy robot positions, HP, remaining projectile allowance, active buffs, current coins, total coins earned, and which buff points are occupied.
- Jamming starts at level 1 for both sides. Each time your radar station decodes the enemy key and sends it to the match server, the enemy jamming wave rises one level, up to level 3.
- The payoff is the vulnerability effect: the side whose own jamming wave is at the higher level gets no vulnerability effect or double-vulnerability progress from its accurate marks. Cracking the enemy key first therefore weakens the enemy radar station.
- Antenna and circuit must stay inside the 1.1 m fence around the radar base; going outside can bring a red card. Modifying referee system modules, jamming the enemy receiver or faking keys can mean disqualification.
- If the radar station is sent off, decoding, robot-to-robot data and the laser countermeasure all stop. Jamming level increases already triggered stay in force until the match ends.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Signal sources, hardware requirement, modulation and bit mapping |
| 2 | Signal parameters by level: center frequency, power, bandwidth, filter taps |
| 3 | Bandwidth check, seven decoded data sets, jamming key and levels |
| 4 | Effect on radar marking, violations and penalties, loss of the radar station |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
