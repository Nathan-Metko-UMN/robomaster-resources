# Vision Training 16: Kalman Filter, CSU FYT team (2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Short beginner lesson on the Kalman filter and EKF from Central South University's FYT vision group, with a car tracking example. -->

Lesson 16 of the 2024-season vision training set from team FYT at Central South University, dated 2023-12-23. In 5 pages it introduces the Kalman filter to new vision members, from an everyday example to the extended version (EKF).

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD16-%E5%8D%A1%E5%B0%94%E6%9B%BC%E6%BB%A4%E6%B3%A2.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 5 pages · FYT, Central South University · 2024

## Key points

- The opening example is guessing a robot's weight: start with a rough guess and its error, weigh the robot, then correct both the guess and the error. Repeated averaging is shown as the special case where the estimate does not change between measurements.
- The filter is summed up as five equations. Two predict the state and its error covariance; three update the Kalman gain, the state and the covariance. A symbol list covers the transition, control, observation and noise matrices.
- Covariance is explained with a 3x3 matrix of student grades in math, English and sports: the sign gives the direction of the relation, and zero means no linear relation.
- The worked example tracks a car on flat ground with position and velocity as the state. It assumes constant velocity, treats real acceleration as process noise, and measures position only, by satellite. The numbers are in a separate Excel file whose password is the answer to the page 4 practice question.
- Practical starting point: state variables are usually assumed to be uncorrelated, so the covariance matrices hold only each variable's own variance on the diagonal.
- The gain derivation is only a sketch, as the authors admit: minimize the trace of the posterior error covariance by setting its derivative with respect to the gain to zero. For covariance and data fusion they point to Dr_can's Bilibili videos.
- The EKF part is short: linearize the nonlinear model with a Taylor expansion around an estimated point, since the true state is unknown, then run the same predict and correct steps. The text has no worked EKF example, code or tuning advice for auto-aim.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Robot weight example and the estimate-update loop |
| 2 | The five Kalman equations and symbol list |
| 2-3 | Covariance matrix explained with student grades |
| 3 | Data fusion and the car tracking example |
| 4 | Practice question, state space model and gain derivation sketch |
| 4-5 | Extended Kalman filter equations |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
