# Step-by-step derivation of the SJTU balancing infantry dynamics model (beginner version)

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: embedded/balance-control -->
<!-- about: Six-page derivation of the linearized whole-body dynamics of a wheel-legged balancing infantry, following the SJTU model. -->

A 6-page worked derivation of the Shanghai Jiao Tong University (SJTU) whole-body model for a wheel-legged balancing infantry, written to be easy to follow. It comes from the infantry_balance_test repository; the author's team and the season are not stated.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/%E4%BA%A4%E8%85%BF%E5%BB%BA%E6%A8%A1_%E5%AE%9D%E5%AE%9D%E5%B7%B4%E5%A3%AB%E7%89%88_.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 6 pages

## Key points

- Its use is filling in the algebra between the raw Newton-Euler equations and the linearized equations a balance controller needs. It gives no controller gains, robot parameters, code or test results.
- The model covers the whole robot, with separate left and right wheels and legs plus one body. It handles yaw, forward motion, leg tilt and body pitch together, and the two legs may have different lengths.
- Four torques drive the model: one wheel motor torque per side, acting between leg and wheel, and one hip torque per side, acting between body and leg.
- Linearization assumes the robot is near upright: leg and body tilt are small, so sine becomes the angle and cosine becomes 1, and their angular rates are taken as about zero. Expect the model to lose accuracy at large leg angles or during fast leg swings.
- Method: solve the internal forces first (ground friction, then wheel-leg and leg-body forces), substitute them into the unused equations, then drop products of small angles as higher-order terms.
- To make the vertical forces solvable, the model assumes the left and right legs carry equal support force at the wheels. That is a simplification to remember for hard turns, side slopes or one-wheel contact.
- The result is five linear equations: yaw, left leg tilt, right leg tilt, body forward motion and body pitch. The unknowns are the two wheel angles, two leg angles and the body pitch.
- Check before use: in the final body pitch equation on page 6, the two leg acceleration terms appear to have the wrong sign. Expanding the page 5 expression gives plus, not minus. This is our reading of extracted text, so verify it in the PDF.
- It stops before the state-space matrices and controller design. The author says a stricter derivation was put off as too complex, and hopes to add it and the control model in a later full version.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Kinematic equations and their small-angle form |
| 2 | Newton-Euler equations for wheels, yaw, legs and body |
| 2-3 | Solving the internal forces |
| 4 | Yaw equation and start of the leg equation |
| 5 | Final leg tilt and forward motion equations |
| 5-6 | Body pitch equation |
| 6 | Closing remarks on what is missing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
