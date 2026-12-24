# RMUC 2026 Rules Manual: Radar Station Excerpt (DJI, marking and radio signal specs)

<!-- source: https://github.com/Kamie1103/PinyRadioV2 -->
<!-- section: vision/radar -->
<!-- about: Official 2026 radar station rules: marking accuracy and damage bonus thresholds, plus full radio specs for decoding the info and jamming signals. -->

Ten-page cut of DJI's official RoboMaster 2026 University Series rules covering only the radar station: how robot marking is scored, and the radio signal the radar can decode. It was shared in the PinyRadioV2 repository. Check the current manual, since later versions may differ.

[Chinese PDF](https://raw.githubusercontent.com/Kamie1103/PinyRadioV2/main/resources/rules/RoboMaster%2B2026%2B%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%EF%BC%88%E9%9B%B7%E8%BE%BE%E7%AB%99%EF%BC%89.pdf) · [Repo](https://github.com/Kamie1103/PinyRadioV2) · 10 pages · DJI RoboMaster Organizing Committee · 2026

## Key points

- Position accuracy is graded by straight-line error in the plane: under 0.8 m is accurate, 0.8 to 1.6 m is semi-accurate, and 1.6 m or more is wrong.
- Each ground robot and drone has a marking progress from 0 to 150. Consecutive good reports add growing steps (step grows by 1.0 if accurate, 0.5 if semi-accurate); consecutive errors subtract growing steps of 0.8.
- Every 0.5 s without data counts as one wrong report. At 5 Hz with perfect accuracy, a target reaches progress 120 in 3.0 s, so a steady stream matters more than single good fixes.
- Opponent ground robots take 15% extra damage at progress 100 to 119 and 20% from 120 up. From 100 the minimap also shows the position from the robot's own positioning module. Your own robots get that display from 50.
- Each cumulative minute of keeping opponents vulnerable earns one double-vulnerability trigger. It doubles the radar's damage bonus for 30 s, must be sent as a command, and is limited to 2 uses per round. Several robots marked at once do not add time.
- Each radar base holds an official transmitter carrying data about the other team: robot positions, HP, remaining ammo, active buffs, remaining and total economy, and buff point occupation. Teams may build an antenna and demodulator to read it.
- Modulation is 2-GFSK at 52 samples per symbol, 1 M sample rate, BT 0.35. The info signal is centered at 433.2 MHz (red) and 433.92 MHz (blue), 0.54 MHz wide, at -60 dBm.
- Jammers transmit at -10 dBm, 50 dB above the info signal. Red levels 1 to 3 sit at 432.2, 432.5 and 432.8 MHz; blue at 434.92, 434.62 and 434.32 MHz. Higher levels move closer to the info signal, so filtering and dynamic range are key.
- Jamming starts at level 1 and carries a 6-character key, randomized at the start and at each level change. Submitting the right key raises the jammer on your own base one level. While your side is on a higher level than the opponent, their accurate marks cause no extra damage or double-vulnerability progress.
- Air packets are 27 bytes: 8-byte access code, 4-byte header (length 15 sent twice) and 15-byte payload. Info and jamming use different access codes, shared by both teams. There is no preamble, whitening or error correction.
- Each bit lasts 52 us and each packet 11.23 ms, with about 250.8 kHz deviation either way. Data frames are cut into 15-byte pieces, so the receiver must rejoin them. Info frames 0x0A01 to 0x0A05 and key frame 0x0A06 are sent at 10 Hz.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Marking accuracy, progress calculation, worked example, effect thresholds |
| 3 | Double vulnerability and introduction to the radio signal |
| 4 | Frequency, bandwidth, power and GFSK settings for every source |
| 5 | Contents of the info signal, jamming key and difficulty levels (chassis energy rules at the bottom are unrelated) |
| 6-8 | Spectrum plots of the info signal with each jammer |
| 8-9 | Air packet structure, access codes, timing and data rates |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
