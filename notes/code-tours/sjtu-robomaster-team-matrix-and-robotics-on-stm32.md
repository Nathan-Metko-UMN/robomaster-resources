# Code tour: STM32 matrix and robot arm math library, Jiaoloong (SJTU), season 2023

<!-- source: https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32 -->
<!-- section: embedded/engineer-control -->
<!-- about: C++ matrix and robot arm library for STM32 with DH models, kinematics, Jacobian, iterative IK and Newton-Euler dynamics, plus a C board demo. -->

C++ library for matrices, pose conversion, DH arm models, kinematics, Jacobian and inverse dynamics on STM32. The demo targets the RoboMaster C board (STM32F407). It is math only: no motor, CAN, trajectory or safety code. The authors used it for their 2023 engineer arm.

[Repository](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32) · Jiaoloong (Shanghai Jiao Tong University) · 2023 · license: MIT · commit `181abd9` of 2023-09-10 · [README notes](../repos/sjtu-robomaster-team-matrix-and-robotics-on-stm32.md)

## How it runs

1. Start-up, `demo/Src/main.cpp`: `HAL_Init`, `SystemClock_Config`, then `MX_GPIO_Init`, `MX_TIM5_Init` and `MX_USART1_UART_Init`. TIM5 channel 1 is set to 0xffff, which drives the `LED_B` pin (PH10). There is no RTOS.
2. Model, `demo/Src/main.cpp`: inside `while (1)`, six `robotics::Link` objects get theta, d, a, alpha, joint type, offset, qmin, qmax, mass, centroid and inertia. `robotics::Serial_Link<6> p560(links)` joins them into the PUMA560 arm.
3. Forward kinematics, `demo/toolbox/robotics.h`: `fkine(q)` multiplies each `Link::T(q)`. `Link::T` in `robotics.cpp` adds the offset, clamps to the limits if set, and calls `DH_t::fkine` (standard DH matrix).
4. Jacobian, `robotics.h`: `jacob(q)` returns a 6 x n matrix in the base frame, linear rows first and angular rows last. It handles revolute (`R`) and prismatic (`P`) joints.
5. Inverse kinematics, `robotics.h`: `ikine(Td, q0, tol, max_iter)` iterates dq = inv(J'J) J' err from the guess `q0`. It halves the step when the error does not drop. Defaults: `tol` 1e-4, `max_iter` 50.
6. Inverse dynamics, `robotics.h`: `rne(q, qv, qa, he)` runs Newton-Euler and returns one torque per joint. It finds link motion first, then forces. `he` is the end load [force; moment] in the base frame. Gravity defaults to -9.81 on base z.
7. Matrix layer, `demo/toolbox/matrix.h`: `Matrixf<rows, cols>` operators call `arm_mat_add_f32`, `arm_mat_mult_f32` and similar CMSIS-DSP functions. `matrixf::inv` is a hand-written Gauss-Jordan inverse with row pivoting.
8. Output, `demo/Src/main.cpp`: `T`, `J`, `q_ikine` and `torq` are local variables and are not sent anywhere. Read them in a debugger and compare with `demo/matlab/puma560.m`, which uses the same arm and inputs.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/README.md) | Chinese overview: function list, timing figures, safety notes and textbook references |
| [`demo/Src/main.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/demo/Src/main.cpp) | Usage examples: PUMA560 is active, UR and SCARA are commented out |
| [`src/robotics.h`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/src/robotics.h) | Main file: `DH_t`, `Link` and the `Serial_Link` template with `fkine`, `jacob`, `ikine` and `rne`; comments are in English |
| [`src/robotics.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/src/robotics.cpp) | Conversions between rotation matrix, yaw-pitch-roll, axis-angle, quaternion, transform and twist; `Link` constructors and `Link::T` |
| [`src/matrix.h`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/src/matrix.h) | `Matrixf` template, plus `matrixf::zeros`, `ones`, `eye`, `diag` and `inv` |
| [`src/matrix.cpp`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/src/matrix.cpp) | `vector3f::hat` (skew matrix) and `vector3f::cross` |
| src/utils.h, src/utils.cpp | `math::limit`, `limitMin`, `limitMax`, `loopLimit` (angle wrap) and `sign` |
| [`demo/toolbox/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/181abd988da4a57c6e48ee27da8413af320d6112/demo/toolbox) | Copy of the `src` library files that the demo uses |
| [`demo/matlab/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/181abd988da4a57c6e48ee27da8413af320d6112/demo/matlab) | `puma560.m`, `ur.m` and `scara.m`: the same arms in Peter Corke's MATLAB Robotics Toolbox, for checking results |
| demo/Src/tim.c, demo/Src/usart.c | CubeMX set-up: TIM5 PWM on PH10 to PH12 (LED), USART1 at 115200 baud on PA9 and PB7 |
| [`demo/robotics.ioc`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/blob/181abd988da4a57c6e48ee27da8413af320d6112/demo/robotics.ioc) | STM32CubeMX project (contents not shown) |
| [`demo/MDK-ARM/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/181abd988da4a57c6e48ee27da8413af320d6112/demo/MDK-ARM) | Keil project folder: start-up file and options (contents not shown) |
| [`demo/lib/Inc/`](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32/tree/181abd988da4a57c6e48ee27da8413af320d6112/demo/lib/Inc) | CMSIS headers, including `arm_math.h`; the DSP headers shown are V1.4.5 |

## To run it on your robot

- Arm geometry: replace the `robotics::Link(theta, d, a, alpha, ...)` rows in `demo/Src/main.cpp` with your own standard DH table. The PUMA560 example uses metres and radians.
- Joint count and type: set `_n` in `Serial_Link<_n>`, and pass `robotics::R` (revolute) or `robotics::P` (prismatic) for each link. Vector sizes such as `Matrixf<6, 1>` must match.
- Zero offsets and limits: set `offset`, `qmin` and `qmax` per link. Limits act on q + offset, not on q. Limits are off when `qmin` >= `qmax`, which is the default (0, 0).
- Dynamics: enter mass (kg), centroid in the link frame (m) and inertia (kg m^2) for each link, for example from CAD. The demo values for links 4 to 6 are placeholders: mass 0 with inertia 3, 2 and 1.
- Mounting: if base z does not point up, pass your own gravity vector to the second constructor, `Serial_Link(links, gravity)` in `robotics.h`.
- Hardware layer: write your own motor feedback, torque output, gear ratios, motor directions and control loop. None of these are in the repository.
- Inverse kinematics: write a closed-form solver for your arm and assign it to the `ikine_analytic` function pointer in `robotics.h`. The README also leaves singularity handling, pose interpolation and trajectory planning to you.
- Clock: `SystemClock_Config` in `main.cpp` uses an external crystal with PLLM 6, PLLN 168 and PLLP 2, which gives 168 MHz from a 12 MHz crystal. Change it for another board.

## Worth reusing

- `src/matrix.h` and `src/matrix.cpp`: fixed-size matrix class with no heap use. Needs only CMSIS-DSP (`arm_math.h`). README: multiplication takes about 1.6 times as long as plain arrays and 1/40 as long as Eigen.
- `Serial_Link::fkine` and `jacob` in `src/robotics.h`: work for any serial arm with a DH table. README timing for 6 axes: 0.14 ms and 0.59 ms. Need `matrix` and `utils`.
- `Serial_Link::rne`: joint torque feedforward or gravity compensation (set `qv` and `qa` to zero) for arms with only revolute joints. Needs real mass data.
- Pose helpers in `src/robotics.cpp`, such as `rpy2r`, `r2rpy`, `quat2r`, `rpy2quat` and `invT`. Need `matrix` and `utils`. Avoid `r2quat` until it is fixed.
- `src/utils.cpp`: clamp, angle wrap and sign functions with no dependencies beyond `stdint.h`.
- `demo/matlab/*.m`: reference models to check your DH table before flashing. Need Peter Corke's Robotics Toolbox.

## Watch out

- No safety code. The README warns that every motor must be able to lose power by software or hardware before you move a real arm, and that motors can suddenly run fast near singular poses.
- `ikine` reports no success flag: it returns the last q even if it did not converge. README time is 3 to 20 ms, and it calls the results numerically unstable. Check the result with `fkine` before using it.
- The singular-pose fallback in `ikine` looks unreachable: it tests `dq[0][0] == INFINITY`, but `matrixf::inv` returns all zeros for a singular matrix. The solver then shrinks its step and returns an unsolved q.
- `r2quat` (and `t2quat`) clamps the matrix trace to 1, but a trace can reach 3. Most results are wrong: 60 degrees about z gives q0 of about 0.816, not 0.866. An exact 180 degree turn divides by zero.
- `rne` never checks joint type and treats every joint as revolute, so results for a prismatic joint (such as SCARA joint 4) are wrong. Link mass defaults to 1 kg if you leave it out.
- `ikine` can return angles outside `qmin` and `qmax`, because only `Link::T` clamps, and it does so silently. The header comment on when limits are off is also reversed; the code disables them when `qmin` >= `qmax`.
- `ikine_analytic` is an uninitialized function pointer, so calling it before you assign it is likely to crash. The `QR` and `SVD` classes in the comments of `main.cpp` are marked unfinished and are not in the source shown.
- Matrices are returned by value on the stack, and `rne` alone holds eight 3 x (n+1) matrices, so check stack size in an RTOS task. The repository is MIT, but ST and ARM files carry their own license headers.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
