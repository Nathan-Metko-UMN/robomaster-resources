# UNNC infantry robot demo: electronics summary report (RoboMaster 2018)

<!-- source: https://github.com/eeyzl5/robomaster-competition-infantry-demo -->
<!-- section: electrical/wiring -->
<!-- about: Short bilingual parts list, labeled layout views and wiring diagram for UNNC's 2018 demo infantry robot. -->

A 6-page bilingual (Chinese and English) electronics summary by the UNNC team's electronic group for a demo infantry robot tied to RoboMaster 2018. The file is dated July 2019. It is old: check parts and rules against the current season before copying anything.

[Chinese PDF](https://raw.githubusercontent.com/eeyzl5/robomaster-competition-infantry-demo/master/RM%E6%AD%A5%E5%85%B5demo%E7%89%88%E7%94%B5%E5%AD%90%E7%BB%84%E6%B1%87%E6%80%BBSummaryReport.pdf) · [Repo](https://github.com/eeyzl5/robomaster-competition-infantry-demo) · 6 pages · UNNC (University of Nottingham Ningbo China) · 2018

## Key points

- Chassis: four RM3508 motors, each with a C620 ESC, run by one RoboMaster development board (STM32F427IIH6).
- Gimbal: a second board of the same type is the gimbal controller. Yaw uses an RM6623 motor and pitch uses a DSS-M15S servo. The author recommends replacing both with GM3510 gimbal motors.
- Shooter: two RM2312 friction wheel motors on Skywalker 30 A ESCs. The order of the three motor-to-ESC wires affects which way each wheel spins, so check it when wiring.
- Feeder: one RM2006 motor with a C610 ESC. Known flaw: the motor is not fixed to the bottom of the magazine, so its wires get wound up.
- Each C620 needs its own ID before first use. The number of green LED flashes on the ESC shows the ID.
- Remote: a DT7 transmitter with a DR16 receiver connected to the chassis controller. Linking the transmitter to a PC needs the DJI driver plus a manual install of the DJI USB Virtual COM driver.
- Power comes from one TB47-series battery (written as TB470). The battery holder was missing at the time of writing.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Chassis and gimbal parts list with setup notes |
| 3 | Remote control, battery, side view |
| 4 | Top and rear views with labeled parts |
| 5 | Zoom-in and bottom views: yaw motor, main switch, chassis controller, J-Link |
| 6 | Hardware connection diagram, including the link between the two controllers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
