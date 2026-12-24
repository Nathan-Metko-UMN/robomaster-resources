# Harbin Engineering University 2021 Infantry Technical Report (Chuangmeng Zhiyi team)

<!-- source: https://bbs.robomaster.com/article/8525 -->
<!-- section: mechanical/infantry -->
<!-- about: Full 2021 infantry report from Harbin Engineering University covering chassis, gimbal, shooter, custom boards, supercapacitor, firmware and vision, with ramp jump failures. -->

48-page open-source technical report on the 2021 mecanum infantry of Harbin Engineering University's Chuangmeng Zhiyi team: mechanics, boards, supercapacitor, firmware and vision. It dates from August 2021, so check its power limits and power rune details against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/30/225817e5r0fwwrd2kfzlf2.attach/%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A6%20%E5%88%9B%E6%A2%A6%E4%B9%8B%E7%BF%BC%E6%88%98%E9%98%9F%202021%20%E6%AD%A5%E5%85%B5%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8525) · 48 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2021

## Key points

- The robot weighs 18 kg, measures 555 x 520 x 488 mm, and has a pitch range of -26 to 60 degrees. The center of gravity sits 160 mm above ground and 10 mm from chassis center, which is meant to make forward and backward ramp jumps behave alike.
- Chassis: 20 x 20 mm aluminum square tube, 2 mm wall for the main beams and 1 mm wall for bumpers that crush first. Bumpers are riveted on so the joint fails before the beams. Quick-swap loads use M5 screws because smaller hex sockets strip under power tools.
- Yaw uses an HTD5M timing belt (35 to 70 teeth) and an RA7008 crossed roller bearing. The ratio went from 1:1.5 to 1:2 because the gimbal could lose its center after a power cycle and need manual adjustment.
- Ramp jumps were tested on a 1:1 ramp with a 98% success target and lasted over 100 jumps. Two failures appeared: suspension arm holes tore where plates were ground down to 4 mm, and the yaw axis developed play because a stacked bearing clamp spread.
- Projectiles are centered by stamped battery spring contacts (AK810-05, about 0.5 yuan each) instead of ball plungers. They need accuracy on two faces rather than four, and the team reports 8 m spread within a small armor plate.
- The supercapacitor bank is nine 2.7 V 60 F cells (6.67 F) with BW6101 balancing, a BQ24640 charger and an STM32F405. Usable energy is about 1250 J above 14.5 V; the team reports over 94% charge and 98% discharge efficiency.
- Custom STM32F405 controller boards cost about 100 yuan. Version 4 moved from the MPU6500 to the ICM42605 for less drift, from the HT7533 to the 2 A SY8089 because wireless debuggers overloaded the 3.3 V rail, and added ESD diodes.
- Snail 2305 friction wheel motors have no encoder, so the team put three magnets in the wheel hub and read them with a Hall sensor and comparator. This gives closed-loop speed control at lower cost than 3508 rotors.
- Chassis power is estimated from motor output, speed and capacitor voltage before each command is sent. If it exceeds the limit, all four wheel currents are scaled down equally; the code is printed in the report.
- Gimbal control treats the GM6020 as voltage-driven and adds a PI torque loop using its current feedback. Chassis motion compensation, gravity compensation and angle feedforward sit on top; the gimbal holds any pitch with the outer loops off.
- A Kalman filter estimates gravity so robot acceleration does not corrupt attitude (C library on GitHub: WangHongxi2001/kalman-filter-C-implementation). Vision is classic OpenCV: armor plates in 2-4 ms with an SVM digit check, and power rune blades by Hu moment matching.
- Admitted problems: the miniPC still lost vision under heavy vibration, with the slip ring as the remaining suspect. Sending CAN messages inside the remote's serial interrupt callback could block and stop gimbal motor commands.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Design goals and main parameters |
| 3-6 | Chassis structure and wiring layout |
| 6-9 | Yaw and pitch axes, ammo feed |
| 9-10 | Shooter and projectile centering |
| 10-12 | Suspension and mecanum wheel assembly |
| 12-13 | Ramp jump tests, failures and fixes |
| 13-16 | Hardware topology and center board |
| 16-20 | Custom controller boards |
| 20-27 | Supercapacitor balancing, charging and results |
| 27-28 | Snail motor speed feedback |
| 28-35 | Firmware tasks with code |
| 35-37 | Power limiting and Kalman filter library |
| 38-40 | Attitude estimation and gimbal control |
| 40-41 | Operator UI |
| 41-47 | Armor plate and power rune vision |
| 47-48 | Debug plotting and CAN blocking issue |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
