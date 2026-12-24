# Referee System Acceptance Check Notes, RMUL 2026 Referee System (Basics) Assessment

<!-- source: https://bbs.robomaster.com/wiki/20204847/812035 -->
<!-- section: rules/referee-system -->
<!-- about: One-page checklist for testing newly delivered referee system modules and reporting faults within 7 days, from the RMUL 2026 basics assessment. -->

One-page checklist for teams that have just received referee system modules: how to test each one on arrival and how to report faults. It is distributed with the RMUL 2026 Referee System (Basics) Assessment and dated 2025-09-27. No author is named.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E5%BC%80%E7%AE%B1%E9%AA%8C%E6%94%B6%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9V1.3_20251209.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/812035) · 1 page · 2026

## Key points

- Deadline: report faults within 7 days of receiving the goods, through the captain's Qingflow account (the form for referee system issue feedback under the current RMU season). The organizers promise a reply within 2 working days.
- Film the unboxing in one uncut take: intact seals, opening, then the tests. Any fault must be clearly visible in the video. Repairs and general usage questions go through other official channels.
- If the module count is wrong, use the same form: choose "other" as the faulty module, state how many arrived and how many were due, and upload the unboxing count video.
- Read the latest user manual, module guides and FAQ first. Then connect all modules, update them to the latest firmware, and connect the main controller to the latest server to refresh its configuration table. Have RM Tool, the server, the player client and a serial tool ready.
- Test modules on their own, not through robot wiring such as a slip ring. If something fails, swap in known good modules until the fault is traced to one unit.
- Power management module: check that every output switches on and off in offline and online modes, and works under load (an external load is fine). Also check the 5 indicator LEDs, the aviation cables, the Armor, RFID and CAN 1 ports, and User port communication.
- Speed measuring module: green lights on both sides at power-up, and red or blue lights plus an error when a sensor is blocked. To imitate a shot, pass a zip tie through and flick it up and down quickly; the lights should run in sequence.
- Armor plates should flash when tapped and change color with the team side. For the video link, check the fan, indicator light, picture and serial data. For the RFID field interaction module, check card reading distance and the red/blue switch.
- Light bar, in offline mode: with missing-module detection off, switch between red and blue; with detection on and no armor connected, it should turn yellow. The supercapacitor management module only needs a check that it talks to the main controller.
- Main controller: test the buttons, the screen and the link to the power management module. All modules: look for stripped screws or threads, cables that do not deliver power, and broken housings. Light scratches that do not affect function are not counted as damage.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Preparation, firmware update, fault reporting and the per-module test list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
