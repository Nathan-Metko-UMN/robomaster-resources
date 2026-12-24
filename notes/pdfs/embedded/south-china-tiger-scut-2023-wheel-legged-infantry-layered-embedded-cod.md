# South China Tiger (SCUT) 2023 wheel-legged infantry: layered embedded code framework

<!-- source: https://github.com/WhiteNightyu/23_WheelManipulator_Infantry_code_struct -->
<!-- section: embedded/frameworks -->
<!-- about: How SCUT's 2023 wheel-legged infantry code uses three layers plus motor and IMU wrappers to move between simulation and different robots. -->

Design note from the balancing infantry embedded control developers of South China University of Technology's South China Tiger team, 2023 season. It explains how they split robot code into layers and wrapped motors and IMUs in C++ templates so one controller runs in simulation and on several robots.

[Chinese PDF](https://raw.githubusercontent.com/WhiteNightyu/23_WheelManipulator_Infantry_code_struct/main/RM2023%2B%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%2B%E5%8D%8E%E5%8D%97%E8%99%8E%2B%E8%BD%AE%E8%B6%B3%E6%AD%A5%E5%85%B5%E7%94%B5%E6%8E%A7%E4%BB%A3%E7%A0%81%E6%A1%86%E6%9E%B6%E8%AE%BE%E8%AE%A1%E6%80%9D%E6%83%B3%E5%88%86%E4%BA%AB.pdf) · [Repo](https://github.com/WhiteNightyu/23_WheelManipulator_Infantry_code_struct) · 15 pages · South China Tiger, South China University of Technology · 2023

## Key points

- Why they built it: porting simulation code to the real robot was slow and error-prone, moving from a first balancing infantry with 3508 wheel motors to a second with 9025 motors cost much time, and syncing code between robots had to be done by hand.
- The top layer holds only control algorithms, in ideal axes and motor directions, so it runs unchanged in simulation or on a similar robot. The bottom layer is the team's existing device drivers, or the simulator API (Webots is the example).
- The middle layer converts raw motor and IMU data to the ideal frame and sends commands back down. It is written once per platform; later tuning should touch only the top layer.
- For syncing robots, the top layer's calculation code is its own repository, added to each robot's main repository as a git submodule. PID parameters and loop enable flags sit in a per-robot 'data pool' file made from a shared template.
- The motor wrapper combines a base class of pure virtual functions with template specialization. A new motor type needs only four small functions: multi-turn angle, single-turn angle, speed and current output. The 9025 is the worked example.
- Swapping wheel motors from 3508 to 9025 on a balancing chassis means changing the template type in the middle layer. Going from a 19:1 to a 14:1 swerve wheel motor means changing one speed factor, set to the inverse of the reduction ratio.
- One polarity setting per motor corrects angle, speed and torque together, since on nearly all motors positive torque increases both speed and angle. This makes sign bugs less likely, such as those from left and right wheels turning opposite ways when driving forward.
- The IMU wrapper remaps axes, flips signs and adds angle offsets, so a sensor mounted rotated or reversed still matches the model frame. The example supports the LPMS-BE2 IMU.
- Both wrappers check that a device pointer was bound before using it, so a forgotten binding returns default data or does nothing instead of causing a hardware fault.
- Check before reusing the IMU code: the acceleration getter multiplies by the angle unit factor, so changing that factor to convert degrees to radians would also scale acceleration.
- Limits: the note gives no timing, overhead or measured time savings, and does not cover the balance control algorithm. The authors say the framework still needs work. They planned to promote it in the 2024 season and later open-source middle layers for several common chassis types.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Motivation, structure diagram and top layer |
| 5-6 | Middle and bottom layers, with the wheel-legged middle layer class |
| 6-7 | Abstract motor base class code |
| 8 | 9025 motor example and motor swapping |
| 8-9 | Polarity, unit conversion and gear ratio changes |
| 9 | IMU abstraction idea, conclusions and 2024 plans |
| 10 | Code repository name |
| 10-13 | Abstract IMU base class code |
| 13-15 | LPMS-BE2 IMU specialization |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
