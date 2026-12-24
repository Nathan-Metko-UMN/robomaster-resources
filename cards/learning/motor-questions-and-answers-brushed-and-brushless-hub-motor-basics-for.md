# Motor questions and answers: brushed and brushless hub motor basics (forum share, 2015)

<!-- source: https://bbs.robomaster.com/article/1491 -->
<!-- section: learning/electrical-courses -->
<!-- about: General motor FAQ from 2015, based on e-bike hub motors: commutation, Hall wiring, lost phases, heating, no-load current tests and motor sizing. -->

A 9-page motor FAQ shared on the forum in November 2015, author and team not stated. It is written for electric bicycle hub motors, not RoboMaster motors, so use it for general theory and fault finding only. It has no robot data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/28/202013vr33krrrll3lrert.attach/%E7%94%B5%E6%9C%BA%E7%9A%84%E2%80%9C%E5%8D%81%E4%B8%87%E4%B8%AA%E4%B8%BA%E4%BB%80%E4%B9%88%E2%80%9D%EF%BC%8C%E4%BD%A0%E4%B8%8D%E6%87%82%E7%9A%84%E5%85%A8%E5%9C%A8%E8%BF%99%E9%87%8C%E3%80%82.pdf) · [Forum post](https://bbs.robomaster.com/article/1491) · 9 pages · not stated

## Key points

- Commutation: a brushed motor switches coil current with a commutator and carbon brushes, which wear and need cleaning and replacement. A brushless motor leaves the switching to its controller.
- Three Hall sensors tell the controller when to switch phases. They give six valid states, and each one moves the stator field on by 60 electrical degrees. The sensors draw roughly 6 to 20 mA.
- A lost phase, either a power phase or a Hall signal, shows up as shaking without turning, or weak and noisy rotation. Running the controller in this state can easily burn it out.
- Matching an unknown brushless motor to a controller: connect Hall power and ground correctly first, then try the 36 combinations of Hall and phase wires at low throttle. Confirm the final choice under high current.
- To reverse a motor that runs backward, the text swaps Hall wires a and c, and also phase wires A and B.
- Heat: the FAQ calls a rise under 20 °C above ambient normal and over 25 °C abnormal. Winding enamel fails near 150 °C, when the case reads about 100 °C. These are e-bike figures, so check your own motor's datasheet.
- No-load current test: put a multimeter on the 20 A range in series with the controller supply. Subtract the reading at standstill from the reading after 10 s or more at full speed. A high result suggests friction, shorted turns, weak magnets or carbon buildup.
- Motor sizing: calculate the load power, pick a rated power, then check temperature rise, overload capacity and, if needed, starting ability. Too large wastes efficiency at light load; too small overheats and shortens life.
- Rated torque in N·m is 9.55 times power in W divided by speed in r/min. At equal power, the slower motor gives more torque.
- Treat some statements with care: the text defines motor power as output energy over input energy, which is actually efficiency. The insulation class and motor comparison tables are missing from the extracted text.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Basic terms: windings, magnetic field, stator, rotor, brushes, commutator |
| 2-3 | Brushed, brushless, geared and gearless motors; commutation; lost phase |
| 4 | Power selection, Hall sensors, temperature limits |
| 5 | Heating, insulation limits, measuring Hall phase angle |
| 5-6 | Matching Hall and phase wires to a controller, reversing direction |
| 6-7 | Rated torque, starting current, speed trade-offs |
| 7-8 | No-load current limits and how to measure them |
| 8-9 | Comparing 250 W and 350 W motors, sizing steps, 60 and 120 degree motors |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
