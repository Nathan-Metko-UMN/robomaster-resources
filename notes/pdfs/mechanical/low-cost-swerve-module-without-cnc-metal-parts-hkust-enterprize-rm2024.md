# Low-Cost Swerve Module Without CNC Metal Parts, HKUST ENTERPRIZE, RM2024

<!-- source: https://bbs.robomaster.com/article/54153 -->
<!-- section: mechanical/chassis -->
<!-- about: HKUST's 2024 report on a cheap 1.5 kg swerve module without custom CNC metal parts, with wheel sizing, build choices and match results. -->

A short mechanical report from HKUST's ENTERPRIZE team on its first swerve chassis, built for the 2024 season and used on an infantry robot. The aim was a cheap, modular wheel unit with no custom CNC metal parts.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/669b798feb1746cdbdc66f384a638844/%E7%A0%94%E5%8F%91%E6%8A%A5%E5%91%8A-%E3%80%90RM2024%E9%A6%99%E6%B8%AF%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6ENTERPRIZE%E6%88%98%E9%98%9F%E3%80%91%E4%BD%8E%E6%88%90%E6%9C%AC%E6%97%A0CNC%E8%88%B5%E8%BD%AE%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/54153) · 13 pages · ENTERPRIZE, The Hong Kong University of Science and Technology · 2024

## Key points

- Cost target: under 100 RMB, not counting motors, fiberglass plate and other material the lab already has or can machine. No custom CNC metal parts allowed.
- Each module has its own suspension, weighs 1.5 kg with it, and is listed at 220 mm in size. A GM6020 steers; an M3508 with a 1:13.7 gearbox drives.
- Sizing: for a 25 kg robot to climb without a supercapacitor, they needed about 21 N of push per wheel and doubled it for margin. With 1:13.7 gearing that gives a wheel of about 105 mm (4 inch). The stock 1:19 gearbox would need about 143 mm, too big for a swerve module.
- Check the sizing before reuse: the text names a 20 degree slope but the formula prints 25 degrees. The 20.97 N result matches 20 degrees, so the 25 looks like a typo.
- Cost savers: a lazy-Susan style table bearing carries the steering load so the GM6020 does not, and a homemade clamp coupling holds M4 lock nuts. Only the 1:13.7 gears were bought; they sit in the original 1:19 housing, and the 2 mm gap left over takes a 3 mm structural plate.
- Prototype wheels were cast in 3D-printed molds from Shore 75A polyurethane: grippy and cheap, but bubbles can leave soft spots. The match robot used Shore 90A wheels CNC-cut on one side, about 20 RMB each and half the cost of cast ones, with less grip. The two were never compared on the match robot.
- Each module has one PCB above and one below the slip ring. The top board has two CAN ports and a power port, so a module unplugs quickly; the bottom board feeds the M3508 and keeps wires clear of the wheel.
- Results: 2.5 m/s on flat ground against a theoretical 3.57 m/s, the team's fastest infantry without a supercapacitor. It climbed slopes without one, made the ramp jump, and kept spinning on bumpy road.
- Reliability: in the week after the last overhaul on July 31, including 5 matches, there was one fault, fixed within 10 minutes. Most risk came from tight space, where mechanical repairs damaged electronics. They advise coating PCBs in polyurethane.
- Eight versions, February to July 2024. V1 was costly and weak. V2 to V4 tried self-adapting double wishbones, dropped after a visit to South China University of Technology. V5 and V6 used below-steering suspension; V6 was too tall. V7 moved it outside the steering. V8, more compact, went on the infantry.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Goals and review of other teams' swerve designs |
| 4 | Performance, cost and maintenance targets |
| 5 | Core specs: weight, size, motors |
| 6 | Wheel and gear ratio sizing, core structure |
| 7 | Wheel making, PCB and wiring layout |
| 8 | Match performance and reliability |
| 10 | Version history and main problems |
| 12 | Reference links to two RM2021 swerve releases |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
