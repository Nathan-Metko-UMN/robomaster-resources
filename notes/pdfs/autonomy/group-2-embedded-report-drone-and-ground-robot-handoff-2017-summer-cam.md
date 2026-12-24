# Group 2 embedded report: drone and ground robot handoff, 2017 summer camp

<!-- source: https://github.com/eleboss/DJI_robomaster_car -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Short 2017 summer camp report on STM32 and ROS software for a drone that lands on a ground robot to hand over toys. -->

A 7-page report by summer camp Group 2 on the STM32 and ROS software of a drone and a ground robot that grab and hand over plush toys. The repository labels it the 2017 ground robot challenge. The task is not a standard RoboMaster match, so use it for architecture ideas only.

[Chinese PDF](https://raw.githubusercontent.com/eleboss/DJI_robomaster_car/master/%E5%BC%80%E6%BA%90%E5%8F%82%E8%80%83/2%E7%BB%84%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%BD%AF%E4%BB%B6/2%E7%BB%84%E5%B5%8C%E5%85%A5%E5%BC%8F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/eleboss/DJI_robomaster_car) · 7 pages · 2017

## Key points

- The ground robot splits work over two boards on a CAN bus. An STM32F405 handles PC serial, remote receiver, MPU6050 and chassis motors (on a separate CAN bus); an STM32F103 runs the DC gear motors, servos and limit switches.
- The drone gripper needs only an STM32F103 minimum board driving two servos. With the left remote switch down, the remote overrides the PC, which helps with testing, maintenance and safety.
- The STM32 part uses position plus speed PID loops for the chassis, with motor position sent by the ESCs over CAN. The slide motor (quadrature encoder) and yaw alignment use a position loop only. Yaw feedback comes from the Kalman-filtered MPU6050 and from the camera angle computed on the PC.
- For global positioning, the robot's NUC runs ORB-SLAM on an external camera and sends speed commands by serial. The chassis board then closes only the speed loop, because its own position loop had larger errors and suffered from wheel slip.
- The drone flies to pre-recorded ORB-SLAM coordinates under PID. To land on the robot it aligns over a QR code, descends once horizontal error is within 0.023 m, stops to realign if error passes 0.035 m, and aligns a last time 0.65 m from the code.
- A finite state machine on the robot orders each step: drive to zone 3, grab, go to the landing spot, permit landing, release the toy, permit takeoff, return. The robot checks that each step is complete before it starts the next.
- Drone and robot share one local network using ROS multi-machine mode, with the drone as master. ROS topics needed repeated publishing before a message arrived and added delay, so the team switched to ROS services for request and reply.
- The firmware runs communication and motion control in the SysTick interrupt, keeps the state machine in the main loop, and uses DMA and a watchdog timer for robustness.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Drone gripper controller and remote override |
| 2-3 | Ground robot two-board design, control loops, PC data exchange |
| 4 | ROS overview and drone flowchart |
| 5 | Drone positioning and QR code landing thresholds |
| 6 | Ground robot state machine, ORB-SLAM positioning |
| 6-7 | ROS multi-machine link, topics versus services |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
