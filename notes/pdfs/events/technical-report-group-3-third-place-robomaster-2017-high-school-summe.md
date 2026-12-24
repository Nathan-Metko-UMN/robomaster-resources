# Technical Report, Group 3 (third place), RoboMaster 2017 High School Summer Camp

<!-- source: https://bbs.robomaster.com/article/5979 -->
<!-- section: events/rmyc -->
<!-- about: 2017 high school summer camp report on an infantry-type robot with a lead screw side claw, chain-driven lift, foam board ammo bin and camera gimbal. -->

Report by the third-place group at the 2017 RoboMaster high school summer camp on adding a side claw, ammo bin and camera gimbal to an infantry-type robot. The camp game (grab obstacle blocks, tip out projectiles, then duel) is old and is not RMUC or RMUL, so only the mechanism lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/120926o3qo9ql43qo1y566.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-3%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5979) · 23 pages · RoboMaster 2017 High School Summer Camp, Group 3 · 2017

## Key points

- Task: stage 1 gave 7 minutes to collect projectiles from obstacle blocks; stage 2 added shooting between robots. The best practice run was 12 blocks in 5 minutes. They report 28 projectiles (written as 'balls') in stage 1, then one win and one loss in stage 2.
- Claw: two toothed jaws on parallelogram links (16 rods from a carbon fiber center seat) stay parallel while a motor-driven lead screw closes them. The jaws can shift sideways together, which forgives poor alignment. A stop screw keeps the links from locking.
- Screw drive: a trial with a 1300 rpm electric screwdriver took about 10 s to close, against a target under 2 s. They chose a 2814 1000 kv brushless motor with a 4 mm rear shaft, a bidirectional BLHeli ESC and a 12 V, 30 A regulator.
- Lift: measured arm about 40 cm and load under 1 kg; sizing at 0.5 m and 1 kg gave about 50 kg·cm. They used a 45 kg·cm, 180 degree servo on a 5 A adjustable regulator, with a 14T to 24T chain reduction to gain torque.
- The lift had to swing more than 90 degrees so that all projectiles fall into the bin. A belt drive failed testing and was replaced by 25H chain, which they found stable and free of slipping.
- Jaw versions: one acrylic layer with 25 cm teeth was too weak; then two layers at half length, vertical acrylic supports, and extra teeth at the root where load concentrates. It still broke in stage 1, so the final jaws were shorter and carbon fiber.
- Sensors: ultrasonic rangefinders for block alignment had more error than the claw could tolerate and were dropped. The operator aligned by eye through a video link camera on a two-servo gimbal. Two limit switches on the screw nut stop the motor at open and closed.
- Ammo bin: foam board covered in tape so projectiles do not punch through, chosen because it is easy to recut. Cardboard slopes lead to the feed inlet, and a spring there orders the projectiles and prevents jams.
- Software: one added task (new_task.c) drives the lift servo, ESC and two camera servos by PWM from the RoboMaster board. The operator steps through a fixed grab sequence, which limits wrong commands. Full code is in a separate attachment.
- Team lessons: the project manager admits losing track of the programming group, which stalled and changed the mechanical plan. Splitting the mechanism into claw and lift got more ideas from members. They claim claw damage could be repaired within 10 minutes.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Task needs, match plan and feed changes |
| 5-6 | Overall concept, motor, servo and sensor selection |
| 7-10 | Claw structure and CAD views |
| 10-11 | Claw materials and failed versions |
| 11 | Ammo bin design |
| 12-14 | Two-servo camera gimbal |
| 14-15 | Full robot renders and photos |
| 16-17 | Control task, PWM setup and program diagram |
| 18 | Hardware section (almost no text) |
| 19-20 | Project log, rejected ideas and results |
| 21-23 | Summary and member reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
