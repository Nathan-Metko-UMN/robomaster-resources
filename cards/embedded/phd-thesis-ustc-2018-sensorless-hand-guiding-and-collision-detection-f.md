# PhD thesis (USTC, 2018): sensorless hand-guiding and collision detection for a 6-axis arm

<!-- source: https://github.com/WRtidE/Robot_Arm_1.0 -->
<!-- section: embedded/engineer-control -->
<!-- about: 2018 PhD thesis on gravity and friction compensation, hand-guiding, inverse kinematics and collision detection for a 6-axis arm without torque sensors. -->

A 2018 doctoral thesis from the University of Science and Technology of China on a 6-axis collaborative arm called JITRI5. It is not a RoboMaster document, but it is shared in the Robot_Arm_1.0 repository and its methods suit engineer arms and custom controllers.

[Chinese PDF](https://raw.githubusercontent.com/WRtidE/Robot_Arm_1.0/main/doc/%E5%8D%8F%E4%BD%9C%E6%9C%BA%E5%99%A8%E4%BA%BA%E9%9B%B6%E5%8A%9B%E6%8E%A7%E5%88%B6%E4%B8%8E%E7%A2%B0%E6%92%9E%E6%A3%80%E6%B5%8B%E6%8A%80%E6%9C%AF%E7%A0%94%E7%A9%B6_%E9%99%88%E8%B5%9B%E6%97%8B.pdf) · [Repo](https://github.com/WRtidE/Robot_Arm_1.0) · 151 pages

## Key points

- Main idea: cancel gravity and friction with motor current alone, so a person can push the arm by hand without joint torque sensors. The drives run in torque mode and need current sensing; here it is a Hall sensor on each driver.
- The compensation current is the sum of four parts: gravity, static friction, viscous friction and Coulomb friction. Each joint needs its own friction identification.
- To split gravity from friction, swing the joint slowly both ways through the same position. The average of the two currents gives gravity, and half the difference gives friction, assuming friction is equal in both directions.
- Joint 2 was identified by least squares from a slow 100 s back-and-forth motion sampled every 10 ms. Torque constant came out at 0.0874 and 0.0922 Nm/A for the two directions, but static friction differed widely: 8.12 Nm against 1.52 Nm.
- Friction compensation only switches on above about 3 deg/s, which the author takes as the sign that someone is moving the arm. Viscous friction current is fitted with a cubic in speed, Coulomb friction current with a quadratic in measured current.
- Collision method 1 is a generalized momentum observer. It needs no acceleration signal or force sensor. The gain is set to 10, and a collision is flagged when the residual passes a threshold, 2 Nm in the two-joint test. Accuracy depends on the dynamics and friction models.
- Collision method 2 compares an 1800-line incremental encoder on the motor with a 65536-count absolute encoder on the output. The harmonic drive flexes like a spring, so an impact shows up as a position difference between them.
- To cut false alarms, method 2 uses a 17-sample sliding window and two thresholds that add points across all six joints. A collision is declared at 4 points, with about 25 ms allowed for the impact to reach other joints.
- After a collision the arm can yield like a spring and damper, drift away in zero-torque mode, or stop. In tests, hand-guiding worked with a 1937 g end weight, a hand-held balloon was detected about 0.6 s after contact, and a light tap stopped the arm moving at 0.3 m/s.
- Arm design: 5 kg payload, 900 mm reach, 19 kg own mass, frameless motors with 100:1 harmonic drives. Peak torque with a 1.5 safety factor is about 19.5 Nm at joint 4 (reducer limit 34 Nm) and 183 Nm at joint 1 (limit 194 Nm).
- The inverse kinematics is closed-form with 8 solutions and is checked in Matlab. The shoulder, elbow and wrist singularities are listed. The derivation can be reused for arms with the same joint layout.
- Limits the author admits: the dual-encoder joint is complex and needs precise encoder mounting, gravity terms rely on SolidWorks masses and would be better identified by test, and no single formula covers joint friction.

## Where to look

| Pages | Topic |
|---|---|
| 37-48 | Arm layout, motor and reducer sizing, joint and brake design |
| 49-57 | Forward and closed-form inverse kinematics |
| 58-60 | Shoulder, elbow and wrist singularities |
| 60-67 | Matlab checks and workspace simulation |
| 67-77 | Lagrange dynamics and ADAMS joint torque simulation |
| 79-87 | Zero-force control: position-based against torque-based, controller design |
| 88-93 | Torque constant and static friction identification |
| 94-98 | Gravity compensation and separating friction current |
| 98-102 | Viscous and Coulomb friction fits, total compensation current |
| 103-112 | Momentum observer collision detection and two-joint tests |
| 112-119 | Dual-encoder joint, flexible joint model, scoring algorithm |
| 119-121 | Three reactions after a collision |
| 123-127 | Hand-guiding and path replay tests, gravity terms |
| 127-133 | Collision tests on the full arm |
| 135-137 | Conclusions and known limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
