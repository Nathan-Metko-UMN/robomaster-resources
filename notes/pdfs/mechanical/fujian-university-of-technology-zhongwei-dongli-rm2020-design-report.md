# Fujian University of Technology (Zhongwei Dongli) RM2020 Design Report

<!-- source: https://bbs.robomaster.com/article/7176 -->
<!-- section: mechanical/engineer -->
<!-- about: 2020 team design report covering engineer grabber sizing, infantry frame analysis, gimbal PID tuning, a rubber-powered dart launcher and auto-aim. -->

A 44-page whole-team design report for the 2020 season, dated March 2020. It works through an engineer ammo-box grabber, an infantry chassis frame, gimbal control, a dart launcher and auto-aim. It is old: the ammo-box pickup and rail sentry follow 2020 rules, so check them against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202003/21/220355i48766li6lhbd6bb.attach/%E7%A6%8F%E5%BB%BA%E5%B7%A5%E7%A8%8B%E5%AD%A6%E9%99%A2-%E4%B8%AD%E7%BB%B4%E5%8A%A8%E5%8A%9B-%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/7176) · 44 pages · Zhongwei Dongli, Fujian University of Technology · 2020

## Key points

- Targets are set per robot. Infantry: at least 2.5 m/s, 17° climb, 90% hits on a small armor plate at 5 m, at most 50 ms firing delay, power rune done in 10 s. Engineer: four ammo boxes in 8 s. Darts: four shots with over 28 m range. These are goals, not test results.
- Engineer grabber: air cylinders extend and clamp, two motors flip the box, and a motor with timing belt lifts. For a 1.36 kg box, friction 0.5 and safety factor 1.5, they need about 40 N at 0.8 MPa and pick a 16 mm bore, 6 mm rod, 50 mm stroke cylinder.
- Flip motor sizing: the full box at 268 mm plus a 0.575 kg claw at 95 mm gives about 4.1 N·m, or about 0.22 N·m through a 19:1 RM3508, which they place near peak efficiency. An Adams motion simulation supports the concept, but it assumes a lighter box of about 0.8 kg in total.
- Infantry frame ANSYS check: 100 N gimbal load, 1000 N squeeze from the side and front, 10 mm mesh. Peak displacement is 0.804 mm. The report accepts a peak stress of 1564.6 MPa, far above the strength of common aluminum alloys, so treat this analysis with caution.
- Topology optimization with a 20% material removal target showed little to trim from the frame. They instead reinforced the high-stress points with black fiberglass plates on both faces.
- Gimbal control: they drove the gimbal with a swept sine, fitted a model in MATLAB (76.24% fit), then tuned a two-loop PID in Simulink. The model showed 13.5% overshoot and 53 ms rise time. Final simulated gains: speed P 35; position P 13, I 0.4, D 10.
- Dart launcher: they tried friction wheels, air cylinders, rubber bands and an electromagnetic gun, and chose long rubber strips. Friction wheels suited winged darts poorly. Pitch uses a motor-driven lead screw because direct drive was slow; four darts sit in stacked parallel rails to avoid resetting.
- Auto-aim runs on an Intel NUC i5 with a Dahua A5201M/CU150 camera under ROS: gamma boost, OpenCV light bar matching, a small Caffe digit classifier, then KCF tracking. They report about 120 fps without tracking and over 190 fps with it.
- Vision trade-off: OpenCV alone was fast but gave many false detections, and YOLOv3 was accurate but barely ran without a GPU. They kept YOLOv3 for the radar station, where a strong GPU is available and speed matters less.
- Cost control: only precision parts such as wheel shafts are outsourced; simple armor supports are milled in the school shop. One shared wheel module on all ground robots cuts spare parts, machining cost and lead time.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | Requirements and performance targets for each robot |
| 6-10 | Engineer ammo-box grabber: cylinder and motor sizing |
| 11-14 | Adams motion simulation of the grabber |
| 14-20 | ANSYS analysis and reinforcement of the infantry frame |
| 20-22 | Parts redesigned for easier machining |
| 22-24 | Firmware structure: STM32F407, FreeRTOS, task priorities |
| 25-28 | Gimbal system identification and PID tuning |
| 28-30 | Dart launcher design |
| 30-33 | Auto-aim pipeline |
| 33-34 | Power rune and radar station vision |
| 35 | Comparison of vision methods |
| 35-37 | Cost control and shared wheel module |
| 37-38 | Appearance and drone frame |
| 38-40 | Sentry quick-release steps |
| 40-42 | Wiring, wireless tuning software, error buzzer |
| 43-44 | Coupling drawing and machining process card |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
