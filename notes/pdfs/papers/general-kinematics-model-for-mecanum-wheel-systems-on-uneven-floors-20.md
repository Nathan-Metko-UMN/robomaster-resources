# General kinematics model for mecanum wheel systems on uneven floors (2009 journal paper)

<!-- source: https://bbs.robomaster.com/article/234 -->
<!-- section: papers/control -->
<!-- about: 2009 theory paper that extends mecanum wheel kinematics from flat floors to steps, bumps and ramp edges with a six-dimensional model. -->

A 2009 Journal of Mechanical Engineering paper from Shanghai University and Qingdao University of Science and Technology, shared on the RoboMaster forum in 2015. It extends the usual flat-floor mecanum model to six dimensions for uneven ground. It is general theory, not tied to any robot or season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/10/100559obz9k6qtt1ppbio1.attach/%E4%B8%8D%E5%B9%B3%E5%9C%B0%E9%9D%A2%E4%B8%8AMecanum%E8%BD%AE%E5%85%A8%E6%96%B9%E4%BD%8D%E7%B3%BB%E7%BB%9F%E8%BF%90%E5%8A%A8%E5%AD%A6%E9%80%9A%E7%94%A8%E6%A8%A1%E5%9E%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/234) · 7 pages · Not a team document; authors from Shanghai University and Qingdao University of Science and Technology

## Key points

- Main idea: on uneven ground a mecanum chassis also pitches, rolls and heaves, so the usual three-variable model (forward, sideways, yaw) is incomplete. The paper maps all six body velocities to the wheel speeds.
- Uneven floors are sorted into four types: slow undulation from wear, small steps (usually lower than the roller radius), local dents or bumps such as tile joints, and the edge where a ramp meets flat floor.
- Four contact patterns follow: one line directly under the axle (flat floor), one line offset from under the axle, two parallel lines (wheel bridging a ramp edge), and a patch at a random position (soft floor such as carpet).
- The key added variable is the contact normal angle of each wheel, meaning how far the contact point sits from directly below the axle. Wheel radius, roller offset angle and wheel position are the other inputs.
- If every contact normal angle is zero, the six-dimensional equation reduces to the standard flat-floor model, so one formula covers both cases.
- To use the model live, the robot must measure each wheel's contact angle in real time. The authors say a combination of sensors could do this but do not name or test one.
- Omnidirectional motion on uneven ground stays possible, but the condition shown is necessary, not sufficient. Wheel structure and layout must be checked for each specific chassis.
- Stated limits: roller slip is ignored although it is unavoidable and worse on uneven ground. The contact point also shifts along the axle as rollers change, which adds a small error even on flat floors.
- The paper is purely analytical: no experiment, simulation or controller is included. Treat it as a base for your own derivation, not as proof of performance.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, introduction and earlier flat-floor models |
| 2 | Floor types and wheel contact patterns, with figures |
| 2-3 | Derivation: roller, wheel and body velocity relations |
| 3-4 | Six-dimensional model, equation 13 |
| 4 | Flat-floor special case, omnidirectional condition, limits and conclusions |
| 4-5 | References |
| 6-7 | Database listing with related mecanum papers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
