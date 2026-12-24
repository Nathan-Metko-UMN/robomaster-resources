# Xiamen University RM2021 Dart System Technical Report

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: mechanical/dart -->
<!-- about: Short report on Xiamen University's RM2021 friction-wheel dart launcher, with lessons on dart shape, gravity reloading and pitch control. -->

Nine-page report by Xiamen University's dart group on its RM2021 dart launcher and darts: targets, structure, control, electronics and parts list. It dates from 2021, so check its targets and size choices against the current rules.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalReports/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RM2021%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E9%A3%9E%E9%95%96.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 9 pages · Xiamen University · 2021

## Key points

- The team aimed at the outpost, not the base. They judged that hitting the outpost gives control of the early match, while a team already able to destroy the outpost and base gains little more from darts.
- Design targets: 20-24 m range, landing within 0.5 m, pitch 30-45 degrees, yaw 60-120 degrees, a reloader for four darts, and two darts reloaded and fired within a 15 s launch window.
- Friction wheels driven by two 3508 motors were chosen over rubber bands because they are easier to tune and need no separate launch chamber, which simplifies the reloader.
- The first darts had large wings meant to glide. They flew inaccurately and fell short: the team could not control the center of mass well enough on such light parts, and big wings reacted badly to disturbances.
- The fix was a shell-like dart with much smaller wings and the mass moved forward. The report claims landing within 1 m, which is short of the 0.5 m target, and gives no test data.
- Yaw carries the pitch stage, and an electric linear actuator sets pitch. Aiming at one fixed target needs little yaw motion, so pitch stability came first.
- The first reloader dropped darts in a moving slot and pushed them to the wheels with a crank-slider. The slot was unstable and jammed easily.
- The second reloader stacks darts on slide rails and feeds by gravity. A transition plate on top of each dart keeps a launch from disturbing the next dart, and the team reports stable reloading.
- Control uses an STM32F405 board plus an expansion board. The friction wheels run incremental PID and yaw runs dual-loop PID over CAN. Pitch has no PID: an H-bridge drives the actuator until the gyro reads the set angle.
- The body was held to 500 x 400 x 130 (unit not stated, presumably mm) so one person can carry it. Costs were cut with lab stock of aluminum square tube, fiberglass plate and PLA, with key parts sent out for machining only once the design settled.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Target choice and design requirements |
| 2-3 | Friction wheel launcher and dart shape changes |
| 3 | Yaw and pitch structure, actuator model |
| 4-5 | Two generations of reloader |
| 5 | Motor and pitch control |
| 6 | Electronics, assembly accuracy and portability |
| 7 | Styling and materials |
| 8 | Cost control |
| 8-9 | Parts list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
