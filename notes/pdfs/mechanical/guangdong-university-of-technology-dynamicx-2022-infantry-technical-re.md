# Guangdong University of Technology DynamicX: 2022 infantry technical report (center-feed, omni)

<!-- source: https://bbs.robomaster.com/wiki/4571/9449 -->
<!-- section: mechanical/infantry -->
<!-- about: Full 2022 infantry report from DynamicX: center feed, omni chassis, custom slip ring and pitch motor, supercapacitor, rm-controls software and vision. -->

Full technical report by team DynamicX (Guangdong University of Technology) on its RM2022 infantry: mechanics, circuits, ROS-based control and vision. Written April 2022, posted 2023. Power, muzzle speed and power rune details follow 2022 rules, so check them against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/15/000721u4euqvq7vsijvgpk.attach/%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%E4%B8%8B%E4%BE%9B%E5%BC%B9%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/9449) · 81 pages · DynamicX, Guangdong University of Technology · 2022

## Key points

- Robot: 15.2 kg, 543 x 543 x 497 mm, center of mass 120 mm above ground, omni wheels in an X layout. Listed top speeds are 4.5 m/s in translation and 20 rad/s spinning; pitch runs from -30 to +50 degrees.
- Ramp jump: 3 m of flat run-up, about 4 m/s at the ramp edge and a 300 W peak. The team notes that a longer run-up allows the jump at lower power.
- Slip ring built around the outside of the GM6020 yaw motor. The motor drives the gimbal directly, with no timing belt or offset, and the module mounts with 7 screws. The team admits low yield, so the V2.0 yaw layout also accepts a bought slip ring.
- Custom pitch motor: an M3508 with an 11:1 2K-H gearbox, about 170 g, about 3 N·m and under 30 arc-sec backlash. It has no absolute encoder, so it homes against a hard stop at power-up.
- Moving the pitch motor onto the gimbal frame and adding a zero-free-length spring for gravity compensation cut pitch inertia to about half that of the 2021 top-feed gimbal. Ball bearings replaced graphite bushings and rod ends, whose friction spoiled the balance.
- Center feeder: an M2006 through 2:5 gears, with three layers of preloaded projectiles; 20 Hz without jams is claimed with the anti-jam code. Early versions failed from weak U-groove bearings, a skipping timing belt and a divider plate set too high.
- Shooter: 60 mm friction wheels at 73 mm center distance, and a one-piece milled 6061 barrel. The earlier stacked-plate barrel threw many shots left or right in a 100-round test at 20 m/s, blamed on machining accuracy and part count.
- Supercapacitor pack: 15.9 V / 15 F (about 1,896 J), STM32H750 control, BQ24640 charger and a four-phase LTC3897 boost stage designed for 480 W. On the robot it gave 120 W for 17 s with the battery held at 50 W.
- Motor braking pushed the bus to about 50 V and burned out a 40 V PMOS high-side switch. A surge absorber cut the peak to about 40 V; an LM5050 ideal diode then replaced a Schottky losing 4.9 W at 240 W load.
- Control runs on an Intel NUC with the open-source rm-controls stack (ROS, 1 kHz loop, USB-to-CAN) and no separate embedded controller. The same binary runs in Gazebo and on the robot; the omni robot's code was tuned in under a day after assembly.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Functions, core parameters, ramp jump data |
| 9-12 | Chassis frame, omni wheels, hub motor, suspension |
| 12-17 | Gimbal, slip ring, pitch motor, gravity compensation |
| 17-18 | Shooter, barrel and projectile centering |
| 19-20 | Center feeder and ammo feed path |
| 21-25 | Machining choices, sensor mounting, FEA |
| 26-35 | Hardware diagram, supercapacitor, boost design |
| 35-37 | Center board, NUC supply, USB-CAN, IMU, UV charger |
| 38-49 | rm-controls architecture, configs, simulation |
| 49-52 | Soft limits, barrel heat and chassis power limits |
| 52-56 | Camera-IMU sync, Kalman prediction, CI, AprilTag tests |
| 57-63 | Armor plate auto-aim |
| 63-68 | Power rune vision |
| 69-76 | Real-time kernel, custom UI, rqt debug screens |
| 77 | Hand-eye and camera-IMU calibration |
| 78-79 | Version history and problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
