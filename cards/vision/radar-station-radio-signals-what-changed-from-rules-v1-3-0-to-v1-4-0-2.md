# Radar station radio signals: what changed from rules V1.3.0 to V1.4.0 (2026)

<!-- source: https://github.com/hulepeng0928/RoboMaster_radar_message -->
<!-- section: vision/radar -->
<!-- about: Unofficial table of 2026 radar station radio changes from V1.3.0 to V1.4.0: 2-GFSK settings, jamming frequencies and decoding steps. -->

A 4-page comparison table from a public GitHub repo on decoding the radar station's information wave, dated March 2026. It lists what a receiver must change between RoboMaster 2026 V1.3.0 and V1.4.0. It is unofficial and names no team, and some figures conflict, so check them against the official manual.

[Chinese PDF](https://raw.githubusercontent.com/hulepeng0928/RoboMaster_radar_message/main/V1.3.0%20%E4%B8%8EV1.4.0%20%E5%AF%B9%E6%AF%94.pdf) · [Repo](https://github.com/hulepeng0928/RoboMaster_radar_message) · 4 pages · 2026

## Key points

- Modulation changes from 4-RRC-FSK (2 bits per symbol, roll-off 0.25) to 2-GFSK (1 bit per symbol: 0 is -1, 1 is +1). The root-raised-cosine matched filter must be replaced with a Gaussian one.
- V1.4.0 fixes the signal settings: BT 0.35, 52 samples per symbol, 1 MHz sample rate. The information wave has 0.54 MHz bandwidth and a sensitivity of 1.5756 rad/sample for both sides.
- Transmit power was a shared ceiling of 20 dBm. It is now listed as -60 dBm for the information wave and -10 dBm for the jamming wave, so receiver gain must be retuned for a weak signal beside a much stronger one.
- The information wave now carries opponent positions, HP, remaining ammo and buffs, plus team economy and buff-point status. V1.3.0 described only a 48-bit key.
- Jamming has three levels. Red / blue centers in MHz: L1 432.2 / 434.92 (0.94 MHz wide), L2 432.5 / 434.62 (0.86 MHz), L3 432.8 / 434.32 (0.25 MHz). Sensitivity also changes by level.
- The jamming wave holds a 6-character alphanumeric key that resets at match start and at each difficulty change. Decoding it raises the opponent's jamming difficulty by one level.
- Decoding is said to need frame sync (0x5A5A), three correct syncs in a row and a CRC-8 pass, all within 50 ms total delay.
- Our check: the frame figures do not add up. 16 + 240 + 8 bits is 264, not 256, and 1 MHz at 52 samples per symbol is about 19.2 kbit/s, so 256 bits take about 13 ms, not 0.512 ms.
- The serial packet is given as header 0xAA, length 0x06, 48 data bits and a byte-sum checksum, resent after 50 ms up to three times. Confirm this against the official 2026 protocol before coding it.
- It also lists penalties for off-frequency signals and failed decoding, and links to positioning, video link and countermeasure modules. No rule sections are cited, so treat these as unverified.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Modulation, filter settings, power limits, information wave bandwidth and contents |
| 2 | Frame structure, spectrum limits, three jamming levels with frequencies, key behavior |
| 3 | Difficulty rules, decode success test, delay limit, environment and module links, serial packet |
| 4 | Retransmission, protocol reference, claimed penalties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
