# Helios (Southwest Jiaotong University) mecanum infantry technical report, mechanical, RM2022

<!-- source: https://bbs.robomaster.com/article/9129 -->
<!-- section: mechanical/infantry -->
<!-- about: Mechanical report on a 2022 mecanum infantry with a spring-balanced gimbal, low-jam feeder wheel, belt-driven wheels and a carbon plate shell chassis. -->

Mechanical technical report by team Helios of Southwest Jiaotong University on its 2022 mecanum infantry: gimbal, 17 mm shooter and feed, and chassis. It was written for the RMUC 2022 field and rules, so check terrain sizes and limits against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/07/202823g3i3n3root3quq4j.attach/%E8%A5%BF%E5%8D%97%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6-Helios%E6%88%98%E9%98%9F-%E6%AD%A5%E5%85%B5%E5%85%B5%E7%A7%8D%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%9C%BA%E6%A2%B0%E9%83%A8%E5%88%86%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/9129) · 34 pages · Helios, Southwest Jiaotong University · 2022

## Key points

- The magazine sits on the yaw stage (semi-bottom feed), so ammo count no longer shifts the pitch balance. Full bottom feed was rejected for its longer, higher-drag ammo path and the special slip ring it needs.
- Pitch balance took two tries. A four-bar drive with the GM6020 moved off-axis had high inertia, a high center of mass and a dead point. A zero-free-length spring replaced it and cured motor overheating (1.6 kg pitch mass, 73 mm arm, k = 0.829 N/mm).
- Pitch range is +75 to -45 degrees, with hard stops at 78 and 48. That is 30 degrees more up and 15 more down than the previous robot, made possible largely by vertically placed friction wheels.
- The gimbal comes off in about 30 s: loosen four shoulder bolts, twist the plate through keyhole slots and unplug one combined connector. The yaw GM6020 is mounted reversed, so its cables turn with the gimbal.
- At the yaw joint, a printed clamp around the GM6020 and a deep-groove ball bearing keep the motor screws out of shear. The gimbal frame is a carbon plate box with mortise-and-tenon joints, glued with epoxy thickened with fumed silica.
- The feeder wheel went from 12 to 8 teeth, with a ramped floor, an outlet baffle and spiral-cut teeth. The team reports jams falling from about 5% to under 0.2%, and empty shots under 0.3%.
- A square nut clamps the feeder fork to the 2006 motor shaft by friction, and a bearing supports the fork from below. This replaced a printed D-shaped hole that wore loose and sometimes broke.
- The ammo path follows a spline curve, with four internal rails to center the projectiles, a short straight tube at the pivot and bearings in tight bends. Straight runs use fiberglass and clear PC plate instead of resin prints.
- The suspension adds springs to a linked self-adapting layout. Timing belt drive and lightened arms cut unsprung mass to 831.2 g per wheel, about 50% less than usual; the 30% bumpy road speed gain is only a theoretical estimate.
- Pitch shake while spinning on bumpy road is reported within 0.75 degrees either way. A small arm angle limits body roll and sends about 0.9 of a ramp jump landing force into the spring and 0.4 into the arm pivot.
- A 20:16 belt stage raises estimated top speed from 3.63 to 4.6 m/s with 152 mm wheels, and lowers estimated launch acceleration from 16 to 12.8 m/s². The team says real values will be lower than both estimates.
- The chassis is a glued shell of 2 and 3 mm carbon fiber plate with no aluminum square tube, reinforced at openings. Rows of small bearings and polyurethane rollers on a curved guard stop it catching on steps.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Robot functions and core parameters |
| 7-10 | Modular gimbal, feed choice, pitch balancing with springs |
| 10-12 | Gimbal strength, yaw joint, glued carbon frame |
| 12 | Pitch angle range and reasons |
| 13-14 | Quick-release gimbal mount |
| 14-17 | Feeder wheel redesign and jam rates |
| 17-18 | Spline ammo path with centering rails |
| 18-19 | Vertical friction wheel layout |
| 19-24 | Suspension concept, sizing and static forces |
| 24-29 | Bumpy road, vibration and ramp landing analysis |
| 29-30 | Timing belt drive and speed estimates |
| 30-32 | Carbon plate shell chassis |
| 32-33 | Anti-catch guard and landing guide wheels |
| 34 | References to other open-source designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
