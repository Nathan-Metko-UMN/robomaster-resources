# Motion Analysis and Simulation of a Mecanum Omnidirectional Platform (2013 journal paper)

<!-- source: https://bbs.robomaster.com/article/97 -->
<!-- section: papers/mechanical-electrical -->
<!-- about: Short 2013 paper deriving mecanum wheel speed equations and roller dimensions, with an ADAMS check of strafing bounce and spin-in-place drift. -->

A 4-page paper from a 2013 Chinese engineering journal, by engineers at the China Airborne Missile Academy, shared in a RoboMaster 2015 forum post. It covers four-wheel mecanum kinematics, roller sizing and an ADAMS simulation. It is general theory, not a robot report, and relies on no RoboMaster rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/27/173206rbxaxooevter3qqi.attach/%E5%85%A8%E6%96%B9%E4%BD%8D%E7%A7%BB%E5%8A%A8%E5%B9%B3%E5%8F%B0%E8%BF%90%E5%8A%A8%E5%88%86%E6%9E%90%E4%B8%8E%E4%BB%BF%E7%9C%9F_%E5%88%98%E4%B8%AD%E6%96%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/97) · 4 pages

## Key points

- Layout: four independently driven mecanum wheels, two left-handed and two right-handed, with matching hands on opposite corners of the chassis. Ground friction on each roller acts along the roller axis and moves the vehicle.
- Inverse kinematics with 45-degree rollers: each wheel speed is (vx ± vy ± (L1+L2)·w0)/R. R is wheel radius, and L1 and L2 are the wheel-center offsets from the chassis center. The full sign matrix is equation 8.
- To drive at speed v and angle a without turning, wheels 1 and 4 run at v(cos a + sin a)/R and wheels 2 and 3 at v(cos a - sin a)/R. To spin in place, all wheels run at (L1+L2)·w0/R in magnitude, with alternating signs in wheel order.
- The paper also derives roller spin speed. When all four wheels turn forward at the same speed, the rollers do not rotate; they start turning when wheel speeds differ.
- Roller angle: for n rollers per wheel, the mounting angle is arctan((n/pi)·sin(pi/n)). It is slightly below 45 degrees and approaches 45 as n increases.
- Roller size: for wheel radius r, contact length is 2·pi·r/(n·cos(angle)) and the profile bulge is r(1 - cos(pi/n)). Three points on this arc, revolved about the roller axis, give an approximate barrel shape. Neighboring rollers must not collide.
- Simulation method: model the wheel in Pro/E, import it to ADAMS, and give every roller a ground contact with stiffness, damping and friction. The authors warn that too low a stiffness lets parts sink through the floor. They do not list the values used.
- Simulated results: vertical bounce while strafing peaked at 1 mm on a 100 mm tall platform (1%). Center drift while spinning in place stayed within 1.2 mm on a 600 x 500 mm platform.
- Limits: the results come from simulation only, with no physical test. The paper gives no motor sizing, suspension, wheel-slip or control-loop design; sensors and closed-loop control are left as future work.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Abstract, with an English version; the top of the page is the end of an unrelated article |
| 2 | Wheel layout, force explanation and single-wheel kinematics |
| 3 | Four-wheel speed matrix, special motion cases, roller path and mounting angle |
| 4 | Roller cross-section sizing, ADAMS setup, simulation results and conclusions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
