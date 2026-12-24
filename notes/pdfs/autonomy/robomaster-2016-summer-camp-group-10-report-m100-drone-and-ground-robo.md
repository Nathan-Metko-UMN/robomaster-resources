# RoboMaster 2016 summer camp, Group 10 report: M100 drone and ground robot pick-and-place

<!-- source: https://bbs.robomaster.com/article/3180 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: 2016 summer camp report on an M100 drone and ground robot that cooperate to deliver dolls, covering positioning, tag detection, visual servoing and electronics. -->

Technical report by Group 10 (11 people) of the 2016 RoboMaster summer camp. In 4 weeks they built a ground robot and a DJI M100 drone that work together to put dolls into baskets. It is old and covers a camp task, not a RMUC or RMUL match, so use it for methods only.

[Chinese PDF](https://cdn-hz.robomasters.com/robomasters/public/document/%E7%AC%AC%E5%8D%81%E7%BB%84%E4%BC%98%E7%A7%80%E9%A1%B9%E7%9B%AE%E6%8A%A5%E5%91%8A-RoboMasters.pdf) · [Forum post](https://bbs.robomaster.com/article/3180) · 15 pages · RoboMaster 2016 Summer Camp, Group 10 · 2016

## Key points

- Task: in a 10-minute match, the drone and ground robot move dolls or golf balls into four kinds of baskets. The group put all dolls in zone 4, judging it high-scoring and less likely to get the drone lost.
- Role split: the drone grabs small dolls itself (6 on the first trip, 3 after a restart). The ground robot collects two large dolls, acts as a landing pad and hands them to the drone.
- Drone gripper: small dolls measure 85-90 mm across and the zone 4 basket is 300 mm, so six dolls leave little margin. Crossbars under the frame redirect falling dolls, and toothed claws improve grip.
- A funnel was added to the ground robot's landing pad later. It guides the M100 into place and lowers the precision the landing algorithm needs.
- Power mistake: the 2596 regulator on the drone claw board was chosen without allowing for servo stall current. They replaced it with a bought isolated 24 V to 5 V module rated 6 A, used only for the servos.
- Ground robot electronics: an STM32F103VET6 main controller runs FreeRTOS, and an STM32F103C8T6 reads two encoders and a GY86 IMU, then sends position over SPI. Two separate 24 V to 5 V modules feed logic and servos.
- Ground positioning used two perpendicular encoder wheels plus a gyro. Their own sensor fusion drifted badly over 10 minutes, so contact switches and distance sensors were added to correct the heading.
- The FreeRTOS port had a bug that broke everything based on queues. They kept only basic task switching, with one thread for the chassis and one for the arm, and passed data using a simple software lock.
- Drone positioning: DJI Guidance visual odometry leads on long flights. Image processing leads in task zones and resets the position there, which removes accumulated Guidance error. Images also correct IMU yaw.
- The Manifold onboard computer was too slow for many processes, so a message-based state machine runs only two: flight control and image processing.
- Vision used only the Guidance camera and modified AprilTags code. Ground tags are found by pairing perpendicular lines into rectangles, then checking a 14x14 grid for a 102:42 black-to-white ratio.
- Basket approach: PnP on the four basket corners gives the drone's relative pose, and PID drives its velocity to a calibrated drop pose. They found this height steadier and more accurate than ultrasonic over task zones.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Schedule and project overview |
| 2-3 | Task split and drone gripper design |
| 3-4 | Ground robot, landing pad and claw |
| 4-6 | Drone claw circuit board and power fix |
| 7-9 | Ground robot electronics |
| 9-11 | Embedded software, positioning and RTOS problems |
| 11-12 | Drone sensor fusion and state machine |
| 13-14 | Tag and basket detection |
| 14-15 | Visual servoing to the basket, source file names |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
