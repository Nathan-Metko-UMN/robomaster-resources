# DJI RoboMaster M3508 Accessories Kit User Guide V1.0 (2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809954 -->
<!-- section: electrical/power -->
<!-- about: Official DJI guide, with English section, to the M3508/C620 cable kit and terminal board: port current ratings, cable lengths, mounting and wiring steps. -->

DJI's official guide, V1.0 of August 2017, to the cable and terminal board kit that wires four M3508 P19 gear motors and C620 ESCs into one drive system. It already contains a full English section on pages 3-7, so no translation is needed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/23e578c26093477394efc821f8122c9b1760804489254/RoboMaster%20M3508%E9%99%84%E4%BB%B6%E5%8C%85%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8EV1.0%EF%BC%88%E4%B8%AD%E8%8B%B1%E6%97%A5%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809954) · 20 pages · DJI RoboMaster

## Key points

- The terminal board is a combined power and CAN splitter: one XT60 input rated 40 A continuous feeds XT30 outputs rated 20 A continuous each. Four ESCs at their full port rating would exceed the input, so budget total chassis current.
- An 8-pin port, rated 20 A continuous, powers a RoboMaster Development Board and puts it on the same CAN bus as the ESCs. Bare CAN pads let you solder on one more 2-pin CAN lead for another device.
- Mounting: the holes are 3.20 mm in diameter for M3 screws. The drawing gives 60, 45, 32 and 16 mm dimensions; check the figure to see which is which. Leave access to the ports and pads so cables can still be plugged in.
- Cable lengths for layout planning: development board cable 40 cm, XT60 lead 30 cm, XT30 extension 15 cm, long C620 CAN cable 43 cm, 3-phase motor extension 15 cm, long M3508 7-pin cable 32 cm.
- The box holds four each of the XT30 extensions, long CAN cables, long 7-pin cables and 3-phase extensions, plus one terminal board, one insulation patch, one XT60 lead and one development board cable.
- Assembly order: disconnect all power, solder any extra CAN lead, stick the insulation patch on the logo side without covering ports, wire ESCs and motors, screw the board down, then connect the battery side and recheck for shorts.
- The XT60 lead's connector gender is inconsistent: the English box list and the Chinese text say female, while the English and Japanese spec tables say male. Check the real part before making a mating cable.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | English: warnings, box contents, terminal board ports and current ratings |
| 5 | English: mounting hole dimensions and first wiring steps |
| 6 | English: ESC, motor and power wiring steps with diagram |
| 7 | English: cable length, pin count and current table |
| 8-12 | Chinese version |
| 13-17 | Japanese version |
| 18 | FCC, EU and IC compliance, disposal |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
