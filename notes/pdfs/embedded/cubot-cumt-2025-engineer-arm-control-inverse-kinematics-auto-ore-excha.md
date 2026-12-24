# CUBOT (CUMT) 2025 engineer arm control: inverse kinematics, auto ore exchange, gravity comp

<!-- source: https://bbs.robomaster.com/wiki/91166/814277 -->
<!-- section: embedded/engineer-control -->
<!-- about: How CUBOT's 2025 engineer solves 6-axis arm kinematics on an STM32H750, automates ore exchange with a D435i, and compensates gravity in its custom controller. -->

Partial technical report by team CUBOT, China University of Mining and Technology, shared for RM Award 2025. It covers the 6-axis engineer arm: analytic inverse kinematics, vision-guided ore exchange, and custom controller gravity compensation. The post title also names wheel-legged robots; this file has none.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/13cddcce06d744be8fee969af3b5a4391762344502417/%E5%B7%A5%E7%A8%8B%E6%8E%A7%E5%88%B6%E5%BC%80%E6%BA%90.docx) · [Forum post](https://bbs.robomaster.com/wiki/91166/814277) · CUBOT, China University of Mining and Technology · 2025

## Key points

- The arm is a serial 6-axis design; from base to tip the joints are yaw, pitch1, pitch2, roll1, pitch3, roll2. This layout meets the Pieper criterion, so a closed-form solution exists.
- Inverse kinematics runs geometrically on the STM32H750 main controller instead of the onboard computer, which avoids a communication link. The team finds this fast enough because it solves at a low rate. First drafted in the 2024 season, refined and deployed in 2025.
- Solve order: step back along the tool Z axis to find the pitch3 joint, get yaw from it, then pitch1 and pitch2 from the triangle of the two link lengths, then pitch3, roll1 and roll2.
- Roll1 is the hardest step: compute where the tip would be at roll1 = 0, take the angle to the real target, and use a cross product component for the sign. Roll2 comes from comparing the target rotation with the modified DH result at roll2 = 0.
- Slot detection targets the large triangle mark for level-four ore, using a RealSense D435i with ROS and OpenCV: threshold, filter contours by area, length and angle, fit a triangle, then add depth to its three corners to get the slot pose. The result goes out over serial.
- The camera sits on the pitch2 link, so the slot pose is chained through the DH model into the base frame. Advice: define the slot frame and the arm tip frame with the same orientation, or the embedded side needs an extra rotation.
- Motion has three stages: the chassis shifts to bring the slot in reach, the arm goes to a midpoint 300 mm back along the slot axis (the ore is 200 mm long), then it pushes in along that axis in small steps.
- The sideways chassis target is not a constant. It is offset using a 200 mm vector along the slot's facing direction, because a fixed value wastes workspace on one side and makes the midpoint more likely to fall out of reach.
- Admitted problem 1: D435i depth readings jump. Mean, median and sliding window filters did not remove the jumps in the final pose, so the ore sometimes scraped the slot edge during the straight push.
- Admitted problem 2: the arm is kept small to fit through the tunnel, so the midpoint can fall outside its workspace and have no valid solution. They point to Shanghai Jiao Tong University's method of rotating the ore in about one edge, which also lowers the chance of scraping.
- Custom controller gravity compensation uses virtual work: a Jacobian for each link's center of mass turns link weight into joint torque. Only the three pitch joints and roll1 are compensated; yaw and roll2 need none, and roll1 is solved separately.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
