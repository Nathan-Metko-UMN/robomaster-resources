# Xiamen University: DAPLink debugger fire accident report (April 2021)

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: electrical/debug-tools -->
<!-- about: Accident report on a DAPLink debug probe that caught fire after touching a carbon fiber plate, with the failure chain and planned fixes. -->

One-page accident report dated 14 April 2021 by the embedded control group of Xiamen University's RoboMaster team. It explains why a DAPLink debug probe caught fire and the connected computer's screen went black.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/ExperienceSystem/20210414-%E8%B0%83%E8%AF%95%E4%BA%8B%E6%95%85%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 1 page · Xiamen University · 2021

## Key points

- Cause: a carbon fiber plate, which conducts electricity, touched the probe's output capacitor and shorted it. The current spike blew up the capacitor, broke down the LDO regulator in reverse and fed current back into the computer.
- Damage: the 3.3 V and ground areas around the output capacitor burned, with ground copper blown off. The probe's main chip burned along its 3.3 V pins, the acrylic cover was charred, and the computer's port was damaged.
- Why protection failed: the probe relied on a 500 mA resettable fuse plus the LDO's thermal and short-circuit protection. The team concluded the spike was too brief for its average current to trip either one.
- Fixes the team planned: redesign the probe's protective shell to close its gaps, and add an isolation module or device to the debugging setup. The report gives no part numbers or test results for either.
- Lesson for other teams: fully enclose debug probes, keep them off bare carbon fiber plates, and do not count on a resettable fuse to protect a laptop.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Whole report: symptoms, board damage, failure mechanism, why protection failed, planned fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
