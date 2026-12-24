# Vanguard G4 ESC user guide: CAN protocol and ID setup (SCNU Vanguard, 2026)

<!-- source: https://github.com/SCNU-Vanguard/2026_Vanguard_ESC -->
<!-- section: electrical/motor-drivers -->
<!-- about: Two-page guide to the SCNU Vanguard G4 ESC: CAN speed commands, status feedback, signal-loss stop and button ID setup. -->

Two-page quick reference for the Vanguard G4 ESC, from the SCNU Vanguard team's 2026 ESC repository. It covers CAN speed commands, the feedback frame, timing behavior and setting the ID by button. It has no wiring, voltage or current ratings.

[Chinese PDF](https://raw.githubusercontent.com/SCNU-Vanguard/2026_Vanguard_ESC/main/VANGURAD_G4_ESC%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/SCNU-Vanguard/2026_Vanguard_ESC) · 2 pages · Vanguard, South China Normal University (SCNU) · 2026

## Key points

- Speed control only: each ESC takes a signed command from -10000 to 10000, which maps one to one to -10000 to 10000 rpm.
- Commands use standard 8-byte CAN data frames. Frame 0x010 drives ESC IDs 1-4 and 0x01F drives IDs 5-8, with two bytes per ESC in ID order, high byte first.
- Each ESC reports at 100 Hz. The guide gives the feedback ID as identifier plus ESC ID, with ID 1 replying on 0x011. It gives no example for IDs 5-8, so check those on the bus.
- Feedback carries only a status code in byte 0: 0xFF means stopped and 0xA5 means turning normally. The other seven bytes are unused, so there is no measured speed, current or temperature.
- Signal-loss behavior: after 1 s without a control frame, the ESC brings the motor to a stop within another 500 ms. Send commands continuously.
- Every speed change takes 500 ms to reach the new value, so allow for that delay in spin-up logic and any outer control loop.
- To set the ID, stop the motor and click the button once to enter ID mode, then click as many times as the ID you want. It saves after 3 s without a click; a number outside 1-8 keeps the old ID.
- To read the ID without a tool, count the status LED flashes: it blinks the ID number every 2 s.

## Where to look

| Pages | Topic |
|---|---|
| 1 | CAN command frames for ESC IDs 1-4 and 5-8 |
| 1-2 | Feedback frame, rate and status codes |
| 2 | Signal-loss stop, speed change time and LED behavior |
| 2 | Setting the ESC ID with the button |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
