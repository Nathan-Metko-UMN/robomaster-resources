# Control algorithms: common problems

Covers tuning gimbal and chassis loops, limiting chassis power, auto-aim control and balancing robots. Before you change any gain, check that feedback signs are right, the IMU is firmly fixed and the mechanics have no play.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Gimbal shakes or runs away](#gimbal-shakes-or-runs-away) · [Gimbal tuning](#gimbal-tuning) · [Spinning and chassis follow](#spinning-and-chassis-follow) · [Chassis and position loops](#chassis-and-position-loops) · [Power and heat limits](#power-and-heat-limits) · [Auto-aim control](#auto-aim-control) · [Balancing and wheel-legged robots](#balancing-and-wheel-legged-robots)

## Gimbal shakes or runs away

**The gimbal runs away or swings hard to one side at power-on or at random. What should I check?**  
Send zero current first, then watch target, feedback and output in the debugger. Likely causes: motor direction opposite to the gyro direction (positive feedback, so flip the sign), a wrong stored center encoder value, a loose CAN cable, or a gyro that dropped out and left frozen data. Detect gyro loss in code. Read the center value again after swapping a motor or board. <sub>tested; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5749), [2](https://bbs.robomaster.com/article/4639), [3](https://bbs.robomaster.com/article/4129), [4](https://bbs.robomaster.com/article/4532)</sub>

**The GM6020 speed loop oscillates at high P but feels weak at low P. How do I fix it?**  
Use the IMU gyro rate as speed feedback, not the motor's own speed. The GM6020 reports whole rpm, which is too coarse for slow gimbal motion. A low-pass filter on motor speed hides some of the shake but adds delay. Speed computed from encoder angle differences is a fallback: one reply says it works, others got very small values. <sub>2018 to 2025 · threads [1](https://bbs.robomaster.com/article/1316663), [2](https://bbs.robomaster.com/article/9395), [3](https://bbs.robomaster.com/article/8934), [4](https://bbs.robomaster.com/article/8726)</sub>

**The gimbal still shakes whatever gains I use. What else can cause it?**  
Check the mechanics: backlash, flexible parts, a loose IMU, a weak mount to the chassis, or a cable bundle dragging on the joint. These limit the usable P gain, and no controller can add stiffness. Then check the software: control period (one reply advises 1 ms), gyro bandwidth and filters, timestamps and axis directions. Do not copy yaw gains to pitch. <sub>tested; 2018 to 2026 · threads [1](https://bbs.robomaster.com/article/1944677), [2](https://bbs.robomaster.com/article/8934), [3](https://bbs.robomaster.com/article/4049), [4](https://bbs.robomaster.com/article/4488)</sub>

**The gimbal motor clicks or makes a high-frequency noise while I tune the PID. Why?**  
Most likely too much D. Set D to 0 and see if the noise stops. If you need D, low-pass filter the output; DJI staff advised this for a GM6020 with Kd in the hundreds, and it removed the noise, though a small oscillation remained. Also log the PID output, add an output limit, and check for a slow control loop (5 ms in one case) or an unbalanced gimbal. <sub>staff; 2019 · threads [1](https://bbs.robomaster.com/article/5716), [2](https://bbs.robomaster.com/article/5610)</sub>

**Yaw turns the long way round or draws a huge current when the angle crosses 180 degrees. How do I fix it?**  
Wrap the error inside the PID to the range -180 to 180 degrees, so the gimbal takes the shortest path. Example: 0 and 270 differ by -90, not 270. Counting full turns to get a continuous angle also works. Treat target and feedback the same way. If it still shakes at one point after correct wrapping, suspect the gyro. <sub>2020 to 2022 · threads [1](https://bbs.robomaster.com/article/8914), [2](https://bbs.robomaster.com/article/7444)</sub>

**The robot turns by itself or the gimbal twitches with the sticks centered. What causes this?**  
Two likely causes. Gyro drift: the robot was moved during power-up, so the zero point is wrong; keep it still while it starts. Stick offset: calibrate the remote with its PC software, or subtract the zero offset in code. <sub>tested; 2018 · thread [1](https://bbs.robomaster.com/article/4202)</sub>

## Gimbal tuning

**In what order should I tune a cascaded gimbal PID?**  
Fix play and balance first. Tune the inner speed loop alone, starting with P only, until the axis holds still and resists a push. Then add the outer angle loop and raise its P slowly. If small changes show nothing, change a gain by 2 or even 10 times to see what it does. Plot target and feedback of both loops, for example in J-Scope on the same scale, to see which loop is at fault. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/8367), [2](https://bbs.robomaster.com/article/4294), [3](https://bbs.robomaster.com/article/4107), [4](https://bbs.robomaster.com/article/4417)</sub>

**The gimbal reaches its angle but feels soft and can be pushed by hand. How do I stiffen it?**  
Use a position loop outside and a speed loop inside, then raise the speed loop Kp and add a little Ki, so a small error gives a larger current. If it starts to shake, check speed feedback noise and backlash before you add more gain. Limit the integral term. A hand can still overcome a motor at full output if its peak torque is low. <sub>tested; 2015 to 2022 · threads [1](https://bbs.robomaster.com/article/8934), [2](https://bbs.robomaster.com/article/4049), [3](https://bbs.robomaster.com/article/4589), [4](https://bbs.robomaster.com/article/4082)</sub>

**The pitch axis sags because it is not balanced. How do I add gravity compensation?**  
Add G = m * 9.8 * cos(pitch - offset) * d to the speed loop output. m is the mass that moves with pitch, d the distance from the axis to the center of mass, offset the angle between that line and the IMU direction. Use the IMU pitch (0 when level, positive up) so it stays right on slopes. G is a torque, so convert it to a command value for a GM6020 (next question). Speed loop Ki also removes sag. <sub>tested; 2018 to 2026 · threads [1](https://bbs.robomaster.com/article/1894463), [2](https://bbs.robomaster.com/article/4417)</sub>

**How do I turn gravity torque into a GM6020 command value?**  
Treat torque as proportional to current. Use the maximum torque, current and command value in the motor manual to get command units per unit of torque. Then check it on the robot: hold the gimbal near level with PID and compare the output, using the measured angle, not the target. CAD mass and worn motors cause errors. Torque-controlled motors such as Damiao take the torque directly. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/1894463)</sub>

**How do I drive one axis with two motors, for example two GM6020 on pitch?**  
Close the loop on the feedback of one motor only and send that PID output to both motors. Do not run a separate loop on each motor: the two loops can fight each other and damage the mechanism. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8160)</sub>

**Do we need ADRC, auto-tuning or system identification instead of PID?**  
Usually not; tune PID well first. On an unloaded GM6020, ADRC was barely faster and had many more gains. After a shot, friction wheels recovered in about 100 ms with PID and 300 ms with a briefly tuned LADRC. Genetic tuning gives a starting range, then you finish by hand. One identified gimbal loop reached 0.1 s rise time, but a new identification diverged after a mechanical change. <sub>tested; 2018 to 2024 · threads [1](https://bbs.robomaster.com/article/99348), [2](https://bbs.robomaster.com/article/8805), [3](https://bbs.robomaster.com/article/7538), [4](https://bbs.robomaster.com/article/6480)</sub>

## Spinning and chassis follow

**How does the gimbal hold its heading while the chassis turns, and do we need two IMUs?**  
Use the IMU yaw angle, not the yaw motor encoder angle, as feedback for the yaw position loop. The gimbal then holds its heading and the chassis is controlled separately. One IMU on the gimbal is enough: the yaw motor encoder gives the angle between gimbal and chassis, so you can calculate the chassis heading. <sub>tested; 2018 to 2023 · threads [1](https://bbs.robomaster.com/article/7103), [2](https://bbs.robomaster.com/article/7675), [3](https://bbs.robomaster.com/article/6341), [4](https://bbs.robomaster.com/article/4069)</sub>

**The robot drives in circles instead of a straight line while it spins. How do I fix it?**  
Rotate the stick command from the gimbal frame into the chassis frame in every cycle, before the wheel speed calculation. With a = minus the yaw motor's relative angle: vx_set = cos(a)*vx + sin(a)*vy, vy_set = -sin(a)*vx + cos(a)*vy. Then add the spin rate. If it still circles, check the sign of the angle. An off-center shooter is probably not the cause. <sub>tested; 2019 to 2022 · threads [1](https://bbs.robomaster.com/article/8974), [2](https://bbs.robomaster.com/article/6642), [3](https://bbs.robomaster.com/article/6427), [4](https://bbs.robomaster.com/article/6279)</sub>

**How do I make the chassis follow the gimbal without swinging around the center?**  
First get the gimbal yaw stable on the IMU. Then let an outer loop drive the yaw encoder's relative angle to 0, with an inner speed loop on the chassis gyro rate. Rotate the Vx/Vy commands by the same angle. If the robot swings around center, look for backlash first, then output zero below a small error. Vary the follow target to make the chassis twist while the gimbal stays on target. <sub>2016 to 2020 · threads [1](https://bbs.robomaster.com/article/7103), [2](https://bbs.robomaster.com/article/4926), [3](https://bbs.robomaster.com/article/3972), [4](https://bbs.robomaster.com/article/2141)</sub>

**When the chassis starts to spin, it drags the gimbal off target or makes it tremble. What helps?**  
The yaw loop is too slow. Before you add gain, check the control period, the gyro sampling rate, and the feedback signs in both loops; plot wx, wy and wz to see how fast they react. Then retune yaw and add compensation from the chassis rotation. Mount the gimbal at the center of the chassis. Low-pass filters on speed feedback reduce trembling but add lag. <sub>staff; 2020 · threads [1](https://bbs.robomaster.com/article/6909), [2](https://bbs.robomaster.com/article/7675), [3](https://bbs.robomaster.com/article/7414)</sub>

## Chassis and position loops

**How do I control M3508 speed when the C620 CAN command only sets current?**  
Run a speed PID on your own board: compare the speed in the CAN feedback with the target and send the PID output as current. One team got steady rotation with Kp 0.75, Ki 0.02, Kd 0; another found these did not suit its setup. Keep the output and integral limits inside the command range in the C620 manual. Keep some I. With P only, wheels can run at different speeds in each direction and the robot can slide on slopes. <sub>2016 to 2020 · threads [1](https://bbs.robomaster.com/article/7536), [2](https://bbs.robomaster.com/article/6917), [3](https://bbs.robomaster.com/article/6919), [4](https://bbs.robomaster.com/article/3961)</sub>

**How do I move an M3508 to a set angle when its encoder only covers one turn?**  
Count turns: total = now + 8192 * turns - offset. On every frame, if now - last > 4096 subtract one turn; if it is below -4096 add one. This is the rotor angle, so include the gearbox ratio for the output shaft. Then put a position loop around the speed loop. If the response is slow, check that angle and speed units match. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5241), [2](https://bbs.robomaster.com/article/5081)</sub>

**The chassis position loop overshoots and brakes badly, but lower P makes it slow. What should I do?**  
Check whether the wheels slip after the motors stop. Log torque current while braking: if it is already at the reverse maximum, software cannot help, so cut weight or change motors. Otherwise tune the speed loop first; it matters more than the position loop. If the motor rebounds when it locks, add a deceleration stage before the position hold. The M3508 needs no extra acceleration loop. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8618), [2](https://bbs.robomaster.com/article/5747)</sub>

## Power and heat limits

**How do I keep the chassis under the power limit in software without a supercapacitor?**  
Close a loop on power: read chassis power and buffer energy from the referee system and scale down the total C620 current as the buffer drains. In 2021, HP was lost only over the limit with an empty buffer; check your season's rules. A fixed current from 80 W / 24 V fails, because the real motor voltage is often far below 24 V. Too hard a limit makes the chassis slow and drift. Handle lost referee data. <sub>2017 to 2021 · threads [1](https://bbs.robomaster.com/article/7893), [2](https://bbs.robomaster.com/article/7887), [3](https://bbs.robomaster.com/article/5646), [4](https://bbs.robomaster.com/article/4053)</sub>

**The chassis goes over the power limit mainly when it starts and stops. Must we drive slowly?**  
No. Limit acceleration, not top speed. The peaks come from hard starts and stops, because current mainly follows torque. Slopes stay the hard case: after tuning, one team still climbed at a fair speed and another could not climb at all. <sub>2016 · thread [1](https://bbs.robomaster.com/article/2606)</sub>

**Can I use referee system serial data directly as feedback for barrel heat or buffer energy?**  
Not as the only feedback. DJI staff say the serial data is just an aid and teams must build their own real-time heat control. One team saw data below 100 Hz in 2025 while its loops ran at 500-1000 Hz, and direct buffer feedback gave a triangle-wave output. Run an estimate at your control rate and use the referee data to correct it. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/719437)</sub>

**Power control by buffer energy stopped working after we fitted a supercapacitor. What replaces it?**  
The capacitor covers power above the limit, so the buffer no longer shows motor power. Three options: a motor power model that limits torque commands; a loop that holds capacitor voltage at a target level by limiting chassis output; or a simulated buffer run from estimated power, set about 20 W above the limit in one 2022 robot. Use the real buffer energy to control capacitor charging. <sub>tested; 2022 to 2023 · threads [1](https://bbs.robomaster.com/article/9438), [2](https://bbs.robomaster.com/article/9092)</sub>

**How do I build the motor power model for power limiting?**  
Model input power as mechanical power plus losses in speed and in torque squared, then fit the constants from test data. For the speed loss, an exponent near 1.5 is more accurate, but a linear or squared term is good enough. Xi'an Jiaotong-Liverpool University's 2023 report on GitHub shows the method for the C620. In the HUST 2023 code, K0 can be calculated as about 0.3/19.2/9.8; check the units. <sub>2023 · threads [1](https://bbs.robomaster.com/article/9438), [2](https://bbs.robomaster.com/article/9456)</sub>

**The robot stalls or slides on a slope under the power limit. How should the wheels share power?**  
Give the rear wheels more. Take the total output current of the four motors, split it into front and rear pairs, then scale the rear up and the front down by the same ratio. One team reports a 55 W infantry climbing 21 degrees without a run-up, with software limiting only. ESC current feedback is fine for sharing between wheels, but use referee power for the actual limit. <sub>2021 · thread [1](https://bbs.robomaster.com/article/7893)</sub>

## Auto-aim control

**Auto-aim detects the target, but the gimbal shakes, overshoots or lags behind it. What comes first?**  
Work in this order: balance the gimbal with all vision parts mounted, retune the PID until it is stable, then add prediction. Old gains no longer fit once the vision hardware adds load. Filter the target data to reduce shaking. Limit the controller output, because a target at the image edge gives a large error that whips the gimbal. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6269), [2](https://bbs.robomaster.com/article/5933), [3](https://bbs.robomaster.com/article/4485)</sub>

**How do I use a Kalman filter to predict target motion?**  
Use a state model of the target's motion. A one-dimensional filter without one settles to a fixed gain and acts like a low-pass filter. Method from Harbin Engineering University's 2019 code: turn the vision result into angles and distance, add gyro data to get a 3D position, run the filter, predict ahead by a time T and tune T, then convert back to gimbal angles and add trajectory compensation. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7166)</sub>

## Balancing and wheel-legged robots

**Where can a new team learn LQR for a balancing infantry?**  
Two packages on the RoboMaster forum. Thread 9533: a PDF on moving from PID to a simple LQR, with simulation and MATLAB code. Thread 9603: a robot with coaxial mecanum wheels, with model_b.m to derive the A and B matrices, notes on theory and tuning, and three papers. 9533 warns of possible errors and 9603 is by a self-described beginner, so check the derivations. Commercial use of 9603 needs permission. <sub>2023 to 2024 · threads [1](https://bbs.robomaster.com/article/9603), [2](https://bbs.robomaster.com/article/9533)</sub>

**Can a balancing infantry use M3508 wheel motors, or is gearbox backlash a problem?**  
Teams disagree. Several ran M3508 with LQR and no special backlash handling. Others barely stood, fell when pushed, and advise direct-drive motors. Before tuning, balance the frame mechanically, with the center of mass close to the axle and little flex. Check torque too: the M3508 may be too weak for ramp jumps. <sub>tested; 2023 · thread [1](https://bbs.robomaster.com/article/8339)</sub>

**Does the leg center-of-mass offset matter in a wheel-legged LQR model?**  
Yes, mostly at short leg lengths. HKU measured about 45 degrees between the hip-to-leg-mass line and the hip-to-wheel line at 0.2 m, and shared MATLAB code that includes the offsets. If the body mass is above the hip axis, correct the computed pitch balance point by 180 degrees. The model is not fully tested; one reader questions its use of hip-midpoint acceleration. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1448924)</sub>

**Which framework should we use to train reinforcement learning for a wheel-legged robot?**  
Fudan's team chose Wheel-Legged-Gym (github.com/clearlab-sustech/Wheel-Legged-Gym), based on legged_gym, for its simple layout and tutorials. They dropped Isaac Sim because closed linkages need USD files and behaved oddly. For transfer, get an accurate URDF, do system identification and use sensible domain randomization. Their code: github.com/yly-true/fudan_rl_wheel_leg; deployment: forum article 1941627. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1940342)</sub>

**Our RL policy takes milliseconds per step on an STM32H7. Can it run faster?**  
Yes, on an FPGA. A Beijing Institute of Technology team ran Fudan's network on a ZYNQ-7010 in 45 us per step, at about 1.5 W for the board. Use INT16, not INT8: without quantization-aware training, INT8 clearly changed the robot's behavior compared with FP32, while INT16 showed no obvious difference. The project, rl_on_fpga, is marked experimental. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1941956)</sub>
