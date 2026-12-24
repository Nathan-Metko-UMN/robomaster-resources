# STAR Club (HUST) RM2015 pole-climbing sentry technical report

<!-- source: https://bbs.robomaster.com/article/963 -->
<!-- section: mechanical/sentry -->
<!-- about: RM2015 report on an automatic pole-climbing camera sentry, with two dropped designs, the final claw and drive layout, and a three-camera video system. -->

Design report for the RoboMaster 2015 automatic sentry by the STAR club at Huazhong University of Science and Technology; the file name says it won a best sentry award. It is old: this sentry climbs a watchtower pole and carries only cameras, so later sentry rules do not match it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/09/112017sksxisjxdid5wzdd.attach/%E6%9C%80%E7%89%9B%E6%9C%BA%E5%99%A8%E5%93%A8%E5%85%B5%E5%A5%96%20STARI%E6%88%98%E9%98%9F%20%E5%8D%8E%E4%B8%AD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%20RM20153660.pdf) · [Forum post](https://bbs.robomaster.com/article/963) · 16 pages · STAR Club, Huazhong University of Science and Technology · 2015

## Key points

- Task in 2015: start from a zone away from the pole, drive to it, climb the watchtower without an operator, hang at the top and send video. The sentry could not shoot; it served as the eyes of the artillery robot.
- Version 1 crawled like an inchworm: two self-locking ball-and-cone clamps joined by four air cylinders. The upper clamp did lock in a test, but the parts needed very precise machining and the team dropped it for lack of time.
- Version 2 used a motor-driven barrel-shaped wheel and a worm-gear claw. Welded aluminum tube errors and worm backlash left the claw loose, and the all-machined body was heavy, so it shook and turned around the pole.
- Version 3, the final one, uses mostly plastic structural parts to save weight. The drive wheel mount is machined for stiffness, because the high wheel pressure puts a large twisting load on the chassis.
- The drive uses two model rubber tires fixed side by side for more contact area, powered by a maxon RE25 coreless gearmotor. The motor was picked from a torque calculation and then settled through climbing tests.
- Servos close the claws, and strong magnets at the tips keep them shut. The two-layer lower claw has 3D-printed sleeves matched to the pole, which press the drive wheel against it.
- A second, single-layer claw lined with rubber sheet closes at the top, and its friction holds the whole robot in place.
- Guide wheels did not stop the robot from turning around the pole. A light 3D-printed guide piece replaced them and solved it.
- Climb control: an STM32F103 main controller talks over CAN to an STM32F103 motor driver board and drives four claw servos by PWM. A 315 MHz radio gives the start signal, and an ultrasonic sensor stops the climb at the set height.
- Video: three USB cameras feed a Windows mini PC, which reads them through DirectShow and uses OpenCV to show the three 640x480 images as one picture. A 5.8 GHz video link sends it to the operators. Processor bandwidth limited the system to three cameras.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | 2015 match background and the sentry's task |
| 3-5 | Version 1: self-locking air cylinder climber |
| 5-6 | Version 2: worm-gear claw and why it failed |
| 6-7 | Version 3: final concept and photos |
| 7-8 | Chassis, drive wheel and motor choice |
| 8-10 | Claws, magnets, guide piece and camera mount |
| 11-12 | Climb sequence, control hardware and software |
| 12-13 | Three-camera video system and rejected options |
| 13 | Team's list of main innovations |
| 13-16 | Photos of the robot and the climb |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
