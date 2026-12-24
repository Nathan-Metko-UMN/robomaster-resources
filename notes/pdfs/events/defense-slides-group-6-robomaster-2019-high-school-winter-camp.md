# Defense slides, Group 6, RoboMaster 2019 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5651 -->
<!-- section: events/rmyc -->
<!-- about: High school camp slides on a block-carrying engineer robot and a QR decoder robot, covering gripper choice, line following, PID turns and path search. -->

Slides by a high school group at DJI's 2019 winter camp. They built two robots: an engineer that carries QR-coded blocks and a decoder that turns and scans them. The task was specific to that camp, so its rules do not match RMUC or RMUL; the control and mechanism lessons still apply.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/111000zu4aah134h4www3h.attach/%E7%AD%94%E8%BE%A9PPT-6%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5651) · 61 pages · Group 6, 2019 RoboMaster High School Winter Camp · 2019

## Key points

- Gripper choice: friction wheels could handle several blocks but dropped them imprecisely and needed long tuning. A clamp reused kit parts and handed blocks over accurately. The rules capped a grab at two blocks, so they chose the clamp.
- The final rotating clamp can hold several blocks and lifts quickly and simply. Admitted flaws: high load on a small area of the rotating shaft, which shortens motor life, and clamp wires that tangle.
- The decoder went from aluminum beams to joined acrylic sheets, so the stops no longer blocked the camera, and from kit parts to a one-piece 3D print. A funnel shape made the block's ejection path controllable.
- Path planning first ran as a FreeRTOS task on the main controller, but it disturbed chassis control timing and caused lag. They moved it to a PC or DJI Manifold, and finally to a Manifold 2 over UART so routes could be replanned after operator input.
- Line following by differential angular speed suited mecanum wheels poorly. They corrected with sideways speed instead and locked heading with a single-axis IMU, which reduced line loss.
- Turning used a cascaded PID loop: angle, angular speed, motor speed, then current. A dedicated function made fixed 90 degree turns. While RFID could not be read, position came from counting black line crossings.
- Operator controls were reworked after feedback: arm servo moves became one-button actions, and the two small claws were split across two sticks because sharing one stick's x and y axes caused accidental inputs.
- The decoder's first constant-current motor sequence turned the block but with large error, and it had to run very slowly for the QR code to be read. Closed-loop PID on angle was used to steady the rotation.
- The route planner uses breadth-first search on preloaded maps for each door state. It estimates arrival time to predict the door position, then sends steps to the STM32 one by one. It needs accurate cell-to-cell motion and at least an ARMv7 computer.
- Fixes to the sample QR decoder: store ciphertext scanned before the key, ignore empty reads, and show several results at once. The original froze on failed decoding and needed the key rescanned for every block.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Engineer robot: gripper options and rotating clamp |
| 6-8 | Decoder robot: turntable, stops and design iterations |
| 11-17 | Engineer firmware: three versions of interface, controls and motion |
| 20-27 | Decoder firmware: motion sequence and PID |
| 37 | Decoder fixes: bridge, hopper and microswitch idea |
| 38-46 | Path planning with breadth-first search, in English; page 46 puts this presentation under CC BY-SA 4.0 and its code under GPLv3 |
| 50-56 | QR decoding sample: faults and fixes |
| 57-58 | Serial link logic between scanner and decoder robot |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
