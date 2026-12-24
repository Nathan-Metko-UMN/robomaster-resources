# Omni and mecanum wheel kinematics lecture notes (XMU-RM repository, December 2021)

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: embedded/chassis-control -->
<!-- about: Short derivation of omni and mecanum chassis inverse kinematics, with ready matrices for three-omni and four-mecanum layouts. -->

A 5-page theory handout, dated 2021-12-11, that derives the wheel speeds an omni or mecanum chassis needs for a given body velocity. It comes from the XMU-RM Technology Management repository; the file names no team or author. It is pure geometry, so rule changes do not affect it.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalLectures/infantry-posture-control/%E5%85%A8%E5%90%91%E8%BD%AE%E8%BF%90%E5%8A%A8%E5%AD%A6.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 5 pages

## Key points

- One derivation covers both wheel types. Only the roller angle gamma changes: 0 degrees for a usual omni wheel, plus or minus 45 degrees for mecanum.
- Single-wheel result: with vx and vy the wheel-center velocity in the wheel's own frame and r the wheel radius, wheel angular speed is u = (vx + vy*tan(gamma)) / r. The free roller sliding speed is vy / cos(gamma).
- Each wheel is described by its heading beta and position (x, y) in the chassis frame. The full formula chains four steps: field frame to chassis frame, chassis to wheel location, rotation into the wheel frame, then conversion to wheel speed.
- Stacking one row per wheel gives an m x 3 matrix H that maps chassis velocity (yaw rate, vx, vy) to m wheel speeds. Setting the chassis heading to zero gives the version for body-frame commands.
- Design check: at least three wheels are needed, and H must have rank 3. A poor choice of wheel positions, headings or roller angles drops the rank, and the chassis can no longer move in every direction.
- Three-omni layout, with wz the yaw rate, vx and vy the chassis velocity, and d the center-to-wheel distance: u1 = (-d*wz + vx)/r; u2 = (-d*wz - vx/2 - sin(60 deg)*vy)/r; u3 = (-d*wz - vx/2 + sin(60 deg)*vy)/r.
- Four-mecanum layout, with k = (l + w)*wz: u1 = (k - vx + vy)/r; u2 = (k + vx + vy)/r; u3 = (k + vx - vy)/r; u4 = (k - vx - vy)/r. The text does not define l and w (normally half the wheelbase and half the track width). Confirm wheel numbering and axis directions before coding.
- Not covered: a worked matrix for a four-omni chassis, wheel speeds back to chassis velocity (odometry), wheel slip, motor control and power limiting. The four-omni case can be built from the general row formula on page 4.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Omni and mecanum background, coordinate frames |
| 2 | Velocity conversion between field and chassis frames |
| 3 | Single-wheel model and roller angle |
| 4 | General wheel-speed formula and H matrix |
| 5 | Rank condition, three-omni and four-mecanum matrices |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
