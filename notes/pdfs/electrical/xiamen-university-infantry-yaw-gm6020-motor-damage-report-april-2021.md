# Xiamen University: infantry yaw GM6020 motor damage report, April 2021

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: electrical/wiring -->
<!-- about: Failure report: an overlong M5 slip ring screw crushed the ID DIP switch of a 6020 yaw motor and kept an infantry robot out of a match. -->

Two-page failure report dated 17 April 2021 by Xiamen University's mechanical accident investigation group. It traces a dead 6020 yaw motor on an infantry robot to an overlong slip ring mounting screw.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/ExperienceSystem/20210417-%E6%AD%A5%E5%85%B5yaw%E8%BD%B4%E7%94%B5%E6%9C%BA%E6%8D%9F%E5%9D%8F%E4%BA%8B%E6%95%85%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 2 pages · Xiamen University · 2021

## Key points

- Symptom: the 6020 yaw motor stopped working and its ID light blinked abnormally. If you see this, inspect the motor's ID DIP switch for physical damage.
- Cause: the screws that hold the slip ring sit directly over the motor's DIP switch. A screw that is too long, or driven too hard, presses into the switch. The removed motor had thread-shaped marks on the switch edge.
- Limit given for this design: the M5 slip ring screws must be no longer than 5 mm. A longer one had been fitted at some point during assembly.
- The team later swapped in correct screws, but the switch was already broken. Nobody noticed because it cannot be seen directly once assembled.
- Cost: the motor was lost, the infantry robot missed its match, and the embedded control group spent a lot of time debugging a mechanical fault.
- The team blames both design and assembly. Its fixes are to control screw length during assembly and to avoid layouts that place screws over the switch.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Symptom, teardown evidence and technical cause |
| 2 | Screw length limit, failure chain, impact and fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
