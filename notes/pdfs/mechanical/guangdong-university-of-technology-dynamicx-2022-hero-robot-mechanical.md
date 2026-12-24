# Guangdong University of Technology DynamicX: 2022 Hero Robot Mechanical Design Notes

<!-- source: https://bbs.robomaster.com/article/9116 -->
<!-- section: mechanical/hero -->
<!-- about: Design notes for DynamicX's 2022 hero: center-fed shooter, direct-drive pitch with spring gravity compensation, tube frame, linked suspension, and fixes for jams and slope climbing. -->

A 12-page mechanical write-up of the 2022 hero robot by DynamicX (Guangdong University of Technology), released with the team's open-source design. It covers the shooter, center ammo feed, gimbal, chassis and suspension. It dates from October 2022, so check its limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/05/153315cxqgg2mzj2rxx29z.attach/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_2022%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9116) · 12 pages · DynamicX, Guangdong University of Technology · 2022

## Key points

- Robot figures: 23.2 kg including the referee system, 710 x 580 x 530 mm, 4.1 m/s and 3 m/s2 in translation, 10 rad/s and 8 rad/s2 in rotation.
- Shooter targets: 80 large projectiles with the lid closed, reliable single shots, up to 5 Hz without jams, muzzle speed capped at 16 m/s, and 90% hits on a small armor plate at 8 m. These are design goals; no test data is given.
- The shooter uses 3508 motors with the gearbox removed, 60 mm friction wheels and 98 mm motor spacing. The barrel is open, and stacked carbon fiber plates hold the wheels.
- Reamed-hole bolts locate the shooter parts, which cut machining time and cost. Two bearings in the projectile stop center each ball to improve accuracy.
- Ammo feeds up through the robot's center, based on earlier Beijing Institute of Technology and Shanghai Jiao Tong University designs. A 3508 drives the feeder wheel through a coupling and gear, and bearings line the feed path.
- Jam lesson: the feed path narrowed sharply at the chute at maximum upward pitch. The team reshaped the chute plate, replaced the feeder's timing belt with gears, used aluminum for key parts, and sprayed WD-40 on high-friction spots.
- Yaw: a GM6020 with a timing belt, since the ammo path occupies the center, on a crossed roller bearing. The belt pulley was outsourced because in-house tool wear could spoil its size and belt mesh.
- Pitch: a 6020 drives the axis directly, with an expansion sleeve locking an 8 mm shaft inside the motor. This avoids a linkage. The pitch axis sits further back to bring the center of mass toward yaw and lower the inertia.
- A spring mechanism that acts like a zero-free-length spring balances the heavy pitch axis, avoiding motor overheating and added counterweight. The team admits it did not balance at every angle because the real robot differed from the calculations.
- The frame joins thin-wall aluminum square tube to carbon tube with clamps and rivet nuts. Guide wheels at the front and rear stop the robot from nosing over or catching when it lands a ramp jump.
- At the regional, the hero could not climb all the slopes. The cause was a badly tuned power limit that left available power unused; retuning it fixed the problem.
- The mecanum chassis uses trailing arms with a linked, non-independent suspension adapted from a 2019 Shanghai Jiao Tong infantry. An adjustable linkage with dampers levels the chassis and reduces gimbal shake while spinning.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Hero's role in a match |
| 4 | Robot figures, shooter targets, shooter and feed design |
| 5 | Shooter, center feed and feed path views |
| 6 | Gimbal requirements, yaw and pitch design |
| 7 | Yaw drive, pitch drive and gravity compensation figures |
| 8 | Frame, bumper and landing guide wheels |
| 9 | Chassis views |
| 10 | Wheels, suspension and leveling linkage |
| 11 | Problems found and fixes |
| 12 | References to the designs it builds on |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
