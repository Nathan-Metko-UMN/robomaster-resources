# DJI RoboMaster 2020 Self-Assembly Robot Type A: User Manual V2.0 (Nov 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811010 -->
<!-- section: mechanical/infantry -->
<!-- about: DJI's official manual for the 2020 Type A kit robot: controls, fault beep codes, calibration steps, and motor and ESC list. -->

DJI's official manual for its 2020 kit robot, a mecanum-wheel, 17 mm infantry-style robot with a two-axis gimbal. It covers start-up, operation, fault codes and calibration, not assembly or CAD. It is a 2020 document; check speed and heat limits and referee system details against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f9461964600a45feb032b38eb680a7621758958249815/RoboMaster%20%E7%AB%9E%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%202020%E8%87%AA%E7%BB%84%E8%A3%85%E7%89%88%20A%E5%9E%8B-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811010) · 26 pages · DJI RoboMaster (official) · 2020

## Key points

- Drive and gimbal hardware: M3508 P19 chassis motors with C620 ESCs, and GM6020 gimbal motors. The robot measures 600 x 500 x 420 mm.
- Shooter hardware: Snail 2305 friction wheel motors with C615 ESCs, and an M2006 P36 feeder motor with a C610 ESC. It carries 300 projectiles.
- Default software limits: 2 m/s forward, 1.5 m/s sideways, 6 rounds/s and 25 m/s muzzle speed. These are firmware settings the user can change, not hardware limits.
- Gimbal travel is -25 to 25 degrees in pitch and -97.5 to 97.5 degrees in yaw. The chassis normally follows the gimbal, so turning the gimbal steers the robot.
- Fault beeps, by count: 1 receiver, 2-5 chassis motors 1-4, 6 yaw, 7 pitch, 8 feeder motor, 9 gyro, 10 accelerometer, 11 magnetometer. The same device status is available over USB serial or an add-on OLED, which also show battery level and the referee link.
- Remote switch S1: up uses gyro Euler angles with chassis follow, middle uses gimbal motor encoder angles, down stops everything. Keyboard and mouse control is meant for the middle position.
- Remote switch S2: middle to up starts the friction wheels. A quick flick down and back then fires one projectile, and holding it down fires continuously.
- To calibrate, set S1 and S2 down, hold both sticks down and inward for 2 s, then make the next stick gesture within 20 s: down-outward for gyro, up-outward for gimbal, up-inward for chassis.
- Gyro calibration takes about 1 minute with the robot still: the BMI088 is heated to 10 C above the current controller temperature, then sampled for about 20 s. That target is saved in flash as the constant working temperature.
- Chassis calibration reassigns motor IDs: turn the wheels by hand in the order front right, front left, rear left, rear right. Redo gimbal calibration after refitting a gimbal motor, because its absolute zero may no longer match the saved center.
- Check the pin order of the 3-pin serial port on the power management module and update the referee system firmware. Otherwise barrel heat and chassis power control will not work properly.
- Safety advice: test shots into a box lined with soft material, run shooting matches only inside a closed area with 2 m fencing, and empty the magazine after each use. Threadlocker is single-use, so reapply it after disassembly.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Safety and handling warnings |
| 5 | Pairing the DT7 remote with the DR16 receiver |
| 6-8 | Battery, power-on, hardware wiring diagram, first start |
| 8-11 | Fault reporting: beeps, USB serial, OLED |
| 12-14 | Remote control modes and firing |
| 14-16 | Keyboard and mouse control, servo PWM keys |
| 16-17 | Gyro calibration |
| 18-19 | Gimbal calibration |
| 20-22 | Chassis motor ID calibration |
| 23-25 | Specifications: motors, ESCs, battery, remote, projectile |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
