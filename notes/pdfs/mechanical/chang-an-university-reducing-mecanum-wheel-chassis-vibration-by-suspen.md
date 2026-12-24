# Chang'an University: Reducing Mecanum Wheel Chassis Vibration by Suspension Tuning (2020)

<!-- source: https://bbs.robomaster.com/article/7585 -->
<!-- section: mechanical/chassis -->
<!-- about: Method for choosing suspension stiffness and damping to cut mecanum wheel vibration, with a simulated drop from 2.776 mm to 0.376 mm. -->

A 13-page paper-style study by an author at Chang'an University's School of Engineering Machinery, shared in October 2020. It models the vertical shaking of a mecanum chassis (engineer robot example) and picks spring stiffness and damping to reduce it. Results are MATLAB simulation only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202010/30/010434usw22qxfjxaggfaz.attach/%E9%BA%A6%E5%85%8B%E7%BA%B3%E5%A7%86%E8%BD%AE%E7%9A%84%E6%8C%AF%E5%8A%A8%E5%88%86%E6%9E%90%EF%BC%88%E6%8A%80%E6%9C%AF%E5%BC%80%E6%BA%90%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/7585) · 13 pages · Chang'an University

## Key points

- Cause of the shaking: roller bearing fit errors, roller deformation and fast roller wear from sliding mean the wheel's outer edge is no longer a true circle. A badly chosen spring and damper can then amplify the vibration instead of absorbing it.
- Model: a wheel with N rollers is treated as a rigid regular N-sided polygon, and the chassis as a quarter-vehicle with one degree of freedom. The axle height rises and falls by up to R(1 - cos(180°/N)) each time a roller passes.
- Excitation frequency: N times wheel speed, or NV/R in rad/s. For 16 rollers at 20 rad/s, the MATLAB spectrum is dominated by about 51 Hz, so the input is approximated as a single sine wave at that frequency.
- Stiffness rule: isolation only starts when excitation frequency exceeds 1.41 times the suspension's natural frequency. The author aims for a ratio above 2, which gives an upper limit of K < M0(NV/R)²/4, where M0 is the sprung mass per wheel.
- Damping rule: the text cites a damping ratio of 0.3 to 0.7 for good overall behavior, then allows 0.2 to 0.7 for this chassis. The chosen damper works out to a ratio of about 0.3 (our calculation).
- Before: 8 kg per wheel, K = 500,000 N/m and no damper gave a simulated peak of 2.776 mm. By our calculation the frequency ratio was only about 1.3, which is inside the amplifying range.
- After: K = 128,000 N/m and c = 607 N·s/m gave a simulated peak of 0.376 mm, 13.5% of the original. By our calculation the frequency ratio is about 2.5.
- Limits: there is no test on a real robot, and the tuning is for one driving speed. Since excitation frequency falls with speed, a slower robot can drop back into the resonance range, so recalculate with your own mass, wheel radius, roller count and speed.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | English abstract, introduction and causes of vibration |
| 3-5 | Quarter-vehicle model and polygon wheel simplification |
| 5-8 | Excitation function, Fourier series and MATLAB spectrum |
| 9-10 | Avoiding resonance and the spring stiffness limit |
| 10-11 | Damping ratio choice and transmissibility curves |
| 11-13 | Simulated response before and after tuning |
| 13 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
