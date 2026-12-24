# Plain-Language Multirotor Notes: Euler Angles and Quaternions (forum tutorial, 2016)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/state-estimation -->
<!-- about: Short 2016 tutorial on rotation matrices, Z-Y-X Euler angles, quaternions and reading an MPU6050 accelerometer correctly. -->

A 9-page tutorial on attitude math for multirotors, dated January 2016 and shared in a forum post; author and team are not stated. It is general theory, not tied to a RoboMaster robot or rule set, so its age matters little.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112926jgfk6fkefkkh8c46.attach/%E5%A4%A7%E8%AF%9D%E5%A4%9A%E6%97%8B%E7%BF%BC%E9%A3%9E%E8%A1%8C%E5%99%A8--%E6%AC%A7%E6%8B%89%E8%A7%92%E4%B8%8E%E5%9B%9B%E5%85%83%E6%95%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 9 pages · not stated

## Key points

- Builds the rotation matrices from a 2D case: rotating the frame about one axis gives a matrix whose inverse is its transpose. The same step is then repeated for the Z, Y and X axes in 3D.
- Body frame used: x toward the nose, y to the right, z down, paired with a north-east-down world frame. The author notes that other frames are equally valid and that published quadrotor papers differ, so check the frame before copying formulas.
- Uses Z-Y-X Euler angles (yaw, then pitch, then roll) about the moving body axes, with right-hand-rule signs. Body axes are preferred because torques on a vehicle act about its own axes, which makes control more intuitive.
- There are 12 valid Euler sequences, and one attitude gives different angles in each. The quaternion conversion formulas on page 7 hold only for Z-Y-X; two English papers are named as sources for all 12.
- Explains a unit quaternion as a single rotation about one axis, built from the half angle and the axis direction cosines. It shows that the Wikipedia form and the rotation-vector form in a strapdown inertial navigation textbook are the same thing.
- Accelerometer lesson, using the MPU6050: the sensor reads non-gravity acceleration only. Lying flat on a table it shows +1 g on z because of the table's support force; in free fall it would read zero.
- To get true acceleration, add the gravity component on each axis to the reading as a vector sum, with care over signs. The result is then rotated into a level frame that keeps only the current yaw, by setting yaw to zero in the matrix.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Single-axis rotation matrices for Z, Y and X |
| 2-3 | Coordinate frames and body frame choices |
| 3-4 | Euler angle definitions, 12 sequences, Z-Y-X convention |
| 5 | World-to-body rotation matrix |
| 6 | Quaternion definitions compared |
| 7 | Z-Y-X Euler and quaternion conversion, references |
| 8 | What an accelerometer measures, MPU6050 example |
| 8-9 | Acceleration in the level frame |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
