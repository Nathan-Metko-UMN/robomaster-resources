# Dart simulation and theory notes: impact FEA, Datcom aerodynamics, Simulink flight (RM2020)

<!-- source: https://bbs.robomaster.com/article/7108 -->
<!-- section: mechanical/dart -->
<!-- about: Guide to simulating a dart's crash strength, aerodynamics and flight path, with a worked fix for pitch tumbling by moving the center of gravity. -->

Step-by-step guide to simulating a RoboMaster dart, shared as an RM2020 open-source document (February 2020); the team is not named. It covers crash strength, aerodynamic coefficients, flight path and one pitch-stability failure. It is old, so check dart size, mass and target rules against the current manual.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202002/28/001207wryicu0xbu23xxu2.attach/%E6%9C%89%E5%85%B3%E4%BA%8E%E9%A3%9E%E8%A1%8C%E5%99%A8%E7%9A%84%E4%BB%BF%E7%9C%9F%E5%88%86%E6%9E%90%E4%B8%8E%E7%90%86%E8%AE%BA%E5%88%86%E6%9E%90%281%29.docx) · [Forum post](https://bbs.robomaster.com/article/7108) · 2020

## Key points

- Crash strength: ANSYS Explicit Dynamics is used to simulate the dart hitting the ground or base. The guide goes from material data and IGS import to local mesh refinement, initial velocity, fixed target edges and reading stress maps to find spots to reinforce.
- The same ANSYS setup can check a robot driving over the dart, once body-to-body contacts are defined. If solving is slow, raise the core count or switch the analysis preference to low speed, which needs a minimum CFL time step.
- For lift, drag and moment coefficients, the authors prefer Digital Datcom or Missile Datcom over a wind tunnel or CFD, because they only need basic geometry and airfoil data and run very fast.
- Missile Datcom walkthrough (run on Ubuntu): fill in for005.dat with flight conditions, reference sizes, center of gravity, body, wing, tail and control surface limits, then read for006.dat. Numbers need a trailing ".0", and airfoil tables hold at most 50 points.
- Check against Fluent CFD: drag nearly matches at low angle of attack, but Datcom reads higher at high angles. Lift differs by around 10% across the angles, which the authors accept.
- Flight path: import the Datcom output into MATLAB with datcomimport, then strip down the asbSkyHogg Simulink example to an unpowered 3DOF model. It outputs pitch, angle of attack, height and speed over time.
- Failure case: a 148 g dart with 120 mm wingspan and an E387 airfoil tumbled continuously in pitch after leaving the launcher. Simulation reproduced this with the center of gravity 10 cm from the nose.
- Fix: adding ballast to move the center of gravity to 7 cm from the nose made pitch settle toward 0° and the dart land level in simulation. Launch speed was 11.5 m/s; the authors say 16.5 m/s would reach the enemy base.
- Reason: the cambered E387 has a zero-lift pitching moment coefficient of about -0.08, so it always pitches nose down. Lift can only balance that if the center of gravity is ahead of the aerodynamic center.
- Design advice: keep the center of gravity ahead of the aerodynamic center, but not too far, or maneuverability drops. Without a horizontal tail, choose a symmetric airfoil; EPP foam sheet is suggested for wings.
- Targets before handing the dart to embedded control, with no active attitude control: angle of attack stays between -2° and 20°, roll is under one turn for the whole flight, and it covers at least 70% of the distance to the target.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
