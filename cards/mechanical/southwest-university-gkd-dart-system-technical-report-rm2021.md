# Southwest University GKD Dart System Technical Report (RM2021)

<!-- source: https://bbs.robomaster.com/article/8355 -->
<!-- section: mechanical/dart -->
<!-- about: 2021 report on a rubber-band dart launcher with drum reload and a guided dart, covering airframe, PCB, firmware, vision, testing and known faults. -->

Technical report by team GKD of Southwest University (Chongqing) on its 2021 dart launcher and guided dart: mechanics, dart PCB, firmware, OpenMV vision and test history. It relies on 2021 dart limits (200 x 120 x 80 mm, 150 g without the head), so check the current rules first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202106/30/184543vgggnzlyi5p6bxp5.attach/%E8%A5%BF%E5%8D%97%E5%A4%A7%E5%AD%A6-GKD-%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8355) · 27 pages · GKD, Southwest University · 2021

## Key points

- Launcher: 980 x 600 x 600 mm, 17.5 kg, single rail with a four-dart rotating drum. One M3508 pulls a slider against rubber bands; two GM6020 turn the yaw gear and the drum; two linear actuators set pitch; seven DS3119 servos handle grip, lift and release.
- Dart speed reached 16.8 m/s, which the team calls enough for the outpost. The minimal firing sequence for all four darts fits within 40 s.
- Final dart: 196.5 x 118 x 54 mm, about 125 g with head and battery. It has a small trapezoidal NACA6409 wing, 9 degree dihedral, a tail at -2 degrees and a large fin. With vision off, hits spread within a circle of about 0.8 m radius.
- They tried a powered biplane, a tailless delta and a wingless shell. Larger wings rolled in field airflow and landing points shifted a lot. The small-wing dart flew 3 to 5 m shorter but stayed stable even with servos off, so it was chosen.
- The body is PLA; wings and tail are flexible TPU. Simple repairs were needed only every 10 to 15 launches. Screws alone loosened under impact and darts broke apart on landing; two zip-tie slots, front and rear, fixed this.
- A 0.6 mm PCB shaped to the body holds an STM32F103C8T6, JY901B IMU, nRF24L01 radio, buzzer and regulators, so a damaged board swaps out quickly. The programming port is reachable from outside the dart.
- Dart servos kept burning out because 3.3 V servos were fed 5 V from the regulator. The radio also lost range inside the body; the team suggests adding an antenna.
- Firmware runs FreeRTOS with a Kalman filter and one single-loop PID per axis; dual-loop PID made little difference. The IMU stabilizes pitch and roll, while OpenMV target coordinates steer yaw. Fins move only after acceleration shows launch.
- Vision is color blob detection on a Mini OpenMV with 5 microsecond exposure, auto gain and white balance off. Raspberry Pi Zero was too slow and large, a neural network on MAIXBit had low frame rate and accuracy, and narrow-band filters made lights harder to tell apart.
- A Python/PyQt5 tool changes PID values over 2.4 GHz radio without reflashing or restarting, with a theoretical range of 10 m. Flight data streams back to a PC as live waveforms and can be saved as CSV.
- Admitted launcher faults: side load can jam the release, the steel cable wears and can snap if the M3508 misses its microswitch, and GM6020 play hurts yaw repeatability. They suggest a timing belt or lead screw, metal servo mounts and a yaw reduction stage.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Launcher overview, dimensions, sensors, motors and servos |
| 4-6 | Launcher assembly: yaw, pitch, slider, drum, electronics layout |
| 7-9 | Dart sizing, aerodynamics, materials and assembly |
| 9-11 | Dart PCB: 5 V and 3.3 V versions, layouts and schematics |
| 11-12 | Launcher control sequence and referee system link |
| 13-16 | Dart firmware tasks, Kalman filter and PID |
| 16 | OpenMV color detection |
| 17-19 | Wireless PID tuning tool, waveform viewer, test lamp |
| 19-21 | Test stages, choice of dart, servo burnout |
| 21-22 | Vision hardware that was tried and rejected |
| 22-24 | Dart shape iterations, zip-tie fix, foam-filled wing method |
| 24-26 | Release device, drum, known faults and proposed fixes |
| 27 | References, including the Xi'an Jiaotong launcher release |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
