# Referee System Acceptance Checklist (RMUL 2027 Referee System Basics Assessment)

<!-- source: https://bbs.robomaster.com/wiki/20204847/2290105 -->
<!-- section: rules/referee-system -->
<!-- about: One-page checklist for testing newly delivered referee system modules, with the video and 7-day fault reporting rules. -->

One-page checklist, dated 2026-12-02 and filed with the RMUL 2027 referee system basics assessment. It tells teams how to test newly delivered referee system modules and how to report faults to the organizing committee.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E5%BC%80%E7%AE%B1%E9%AA%8C%E6%94%B6%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9V1.4_20260120.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/2290105) · 1 page · 2027

## Key points

- Deadline: report faults within 7 days of receiving the goods, through the captain's Qingflow account (current-season RMU app, referee system delivery feedback form). The committee answers within 2 working days. Usage questions and repairs go through other official channels.
- Film the whole unboxing in one uncut take: intact seals, opening, and every test. Any fault must be clearly visible in the video.
- For a wrong module count, choose "Other" as the faulty module, state the received and expected quantities, and upload the unboxing count video.
- Read the latest user manual, module guides and FAQ. Prepare RM Tool, the server, the player client and a serial tool. Connect all modules, update them to the latest firmware, and link the main controller to the latest server to refresh its configuration before testing.
- Test the modules on their own, not through robot wiring such as a slip ring. If something fails, swap in known-good modules until the fault is traced to one unit.
- Power management module: check that each output switches on and off in offline and online modes and works under load (an external load is fine). Also check the 5 indicator LEDs, the aviation cables, the Armor, RFID and CAN1 ports, and User port communication.
- Speed monitor: green lights on both sides should come on at power-up. Blocking the sensor should raise an error, with the red and blue LEDs on both sides lighting normally. Flicking a zip tie quickly up and down through it imitates a shot and should trigger the running-light effect.
- Armor plates should flash when struck and change color between red and blue. For the video link, check the fan, LEDs, picture and serial data. For the RFID module, check card reading distance and the red and blue light effects.
- Main controller: check the buttons, the screen and the link to the power management module. Supercapacitor module: check its link to the main controller. Light bar, in offline mode: check red and blue with offline-module detection off, then turn detection on with no armor connected and look for yellow.
- On every module, check power-up, cables, stripped screws or threads, and that the serial number shows no problem on the server. Light scratches that do not affect function are not counted as damage.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Preparation, unboxing video, fault reporting and per-module test list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
