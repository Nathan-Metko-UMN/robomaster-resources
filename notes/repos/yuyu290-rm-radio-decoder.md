# RM-Radio-Decoder: RM2026 radar radio signal decoder, Xi'an Jiaotong University

<!-- source: https://github.com/yuyu290/RM-Radio-Decoder -->
<!-- section: vision/radar -->
<!-- about: GNU Radio 3.10 receiver and decoder for RM2026 radar broadcast and level 1-2 jamming signals using two AD9361 SDRs, by Xi'an Jiaotong University. -->

GNU Radio flowgraphs and Python decoders that let a radar station receive the RM2026 broadcast signal (opponent positions, HP, ammo, buffs) and the jamming signal (6-character key). By Xi'an Jiaotong University, used at 2026 national finals. Ships red-side files for broadcast and jamming levels 1 and 2 only.

[Repository](https://github.com/yuyu290/RM-Radio-Decoder) · Python · Du Xing (Xi'an Jiaotong University) · 2026 · license: MIT · last change 2026-08-24

## What you need

- 2 x AD9361-based SDR (flowgraphs use the GNU Radio IIO Pluto Source)
- 2 x omnidirectional antenna for the 433 MHz band
- Industrial PC for demodulation
- Second computer for upper-level processing (team used a Lenovo R7000)
- USB-to-TTL adapter and serial cable for the referee system link
- GNU Radio Companion 3.10.12.0
- libiio
- Python 3.x

## Build and run

1. Install GNU Radio 3.10 with libiio and confirm that it detects both SDRs. The README gives no install commands.
2. Open `Signal/RX_RED_BASE.grc` in GNU Radio Companion for the broadcast signal: 433.20 MHz center, 1 MS/s, 47 samples per symbol.
3. On the second SDR, open `Jamming/REDLEVEL1NEW7.3.grc` (432.20 MHz) or `Jamming/REDLEVEL2NEW7.3.grc` (432.50 MHz), matching the current jamming level.
4. For the blue-side sources, change only the center frequency: broadcast 433.92 MHz, jamming L1 434.92 MHz, L2 434.62 MHz.
5. Log access code hits, valid headers, CRC8 and CRC16 passes per second, and the rate of each command ID. Tune for the rate of CRC-valid frames.
6. Before a match, test the whole chain: RF, decoder, serial, upper-level PC, referee system.

## Where things are

| Path | What is there |
|---|---|
| `Signal/RX_RED_BASE.grc` | Red broadcast receiver flowgraph with the decoder embedded; handles commands 0x0A01 to 0x0A05 |
| `Jamming/REDLEVEL1NEW7.3.grc` | Red jamming level 1 flowgraph, 432.20 MHz |
| `Jamming/REDLEVEL1NEW.py` | Python generated from the level 1 flowgraph |
| `Jamming/REDLEVEL1NEW_epy_block_1_0.py` | Level 1 embedded decoder: access code search, frame reassembly, CRC checks, 0x0A06 key |
| `Jamming/REDLEVEL2NEW7.3.grc` | Red jamming level 2 flowgraph, 432.50 MHz |
| `Jamming/REDLEVEL2NEW.py` | Python generated from the level 2 flowgraph |
| `Jamming/REDLEVEL2NEW_epy_block_1_0.py` | Level 2 embedded decoder |
| [`README.md`](https://github.com/yuyu290/RM-Radio-Decoder/blob/main/README.md) | Chinese documentation: signal parameters, packet format, decoder settings, match failures |

## Good to know

- Team-reported result: 2070 to 2080+ robot-seconds of vulnerability per round, about 98.6 to 99.0% of an estimated 2100 maximum. They used no ground vision at national finals; decoded coordinates were the main source of ground robot positions.
- Two rounds are excluded from that result: a loose USB-to-TTL adapter and serial cable faults stopped the broadcast link. The authors advise spare cables, fixed connectors, a serial self-test, heartbeats and automatic reconnect.
- Submitting the decoded key makes the opponent's jamming signal harder to decode. While the opponent's jamming level is higher than yours, their radar station's marks cause no vulnerability on your robots.
- No level 3 jamming flowgraph. To build one for red, copy an existing file, set 432.80 MHz and demod gain 1/0.6517, and redo the front filter for 0.25 MHz bandwidth. Blue level 3 is 434.32 MHz.
- Two SDRs are used because the broadcast is rated -60 dBm and jamming -10 dBm on nearby frequencies. Separate receivers avoid gaps from retuning and allow separate filter and gain settings.
- Changing jamming level needs more than a new frequency: demod gain and filter width change too. Demod gain is 1/1.5628 for broadcast, 1/2.8194 for L1 and 1/2.5681 for L2.
- Over-the-air packet: 64-bit access code, 32-bit header `000F000F`, 15-byte payload; 216 bits, about 10.15 ms. No preamble, whitening or error correction. Access codes are the same for red and blue.
- Parameters follow the RMUC 2026 rule manual V2.0.1 (2026-06-29), which specifies 2-GFSK; the team's early 4RRC-FSK work is obsolete. Command 0x0A05 is 41 bytes, not the older 36. Check all values against the current season's rules.
- The listed files only receive and decode, so expect to write the PC and referee system link yourself. No license is stated; the README mentions only technical exchange and learning, so ask the authors before reusing the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
