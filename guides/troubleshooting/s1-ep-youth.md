# S1, EP and youth events: common problems

Covers the RoboMaster S1 and EP, the 2019 robot kit and youth events (RMYC). First update the robot firmware and check wheel positions and motor numbering. Event answers date from 2020-2022, so check the current rules.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Connection and assembly](#connection-and-assembly) · [Programs and sensors](#programs-and-sensors) · [Custom SDK skills](#custom-sdk-skills) · [Line following](#line-following) · [Shooting and power rune](#shooting-and-power-rune) · [Engineer robot](#engineer-robot) · [2019 robot kit](#2019-robot-kit)

## Connection and assembly

**S1 or EP stays on "connecting" when joining Wi-Fi by QR code, then the light breathes white**  
Check the Wi-Fi name and password, then retry several times. One user had the same loop with both the SDK and the app QR codes and got connected only after repeated attempts. They blamed an unstable connection. <sub>tested; 2021 · thread [1](https://bbs.robomaster.com/article/8050)</sub>

**S1 drives in the opposite direction to the controls**  
1) Check that each mecanum wheel is in its correct position; there are left-hand and right-hand versions. 2) Redo the motor numbering in the RoboMaster app and follow the prompt order exactly. 3) Compare motor mounting and wiring with the assembly video. If it is still reversed, contact after-sales support. <sub>2021 · thread [1](https://bbs.robomaster.com/article/7900)</sub>

## Programs and sensors

**A .dsp program will not import: "contains unsupported program modules"**  
Import it in the RoboMaster app while connected to the robot: Lab > My Programs > "DSP+" at the top right, then choose the file. The DJI education platform cannot import Python .dsp files. If it still fails, update the robot firmware and download the file again. In the S1 app, the second button at the top right shows the Python code. <sub>2020 to 2023 · threads [1](https://bbs.robomaster.com/article/9024), [2](https://bbs.robomaster.com/article/7099)</sub>

**EP infrared distance sensor always reads 0 in a program, but the app shows a value**  
Turn on infrared ranging first, wait about 0.05 s, and only then store the reading or use it in a condition. The sensor needs a moment after it is enabled; an immediate reading returns 0. <sub>tested; 2023 · thread [1](https://bbs.robomaster.com/article/9403)</sub>

**What can be programmed on the S1, and can it run libraries such as PyTorch?**  
Scratch and Python, only in the Lab section of the RoboMaster app. Programs can use the motors, hit sensors, LEDs, camera, microphone, speaker and gyros. Built-in recognition covers claps, body poses, other S1 robots, 44 official vision markers and blue, red or green lines about 15-25 mm wide. PyTorch probably will not run on the built-in controller; that is one user's opinion, not a test. <sub>2019 to 2020 · threads [1](https://bbs.robomaster.com/article/6168), [2](https://bbs.robomaster.com/article/6771)</sub>

## Custom SDK skills

**How do custom SDK skills work on the EP in the competition engine?**  
Add an onboard computer such as an Intel NUC or DJI Manifold 2; the skill runs there and is not imported into the EP. Press P to open the settings and select SDK mode. The engine then sends key information to your computer through the plaintext SDK protocol, and your program controls the robot. Press Tab to see the key layout. Keys without a skill of yours do nothing. <sub>staff; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/7880), [2](https://bbs.robomaster.com/article/9005)</sub>

## Line following

**EP line following misses turns or does not stop at set points**  
Where you can, avoid line following: place the robot carefully at the start and drive by set distances. Replies call this more stable, with a small error, though others expect drift without a line. Reflections and venue lamps can make line detection fail. If you must handle forks, change the logic that reads the line list. <sub>2021 · threads [1](https://bbs.robomaster.com/article/8404), [2](https://bbs.robomaster.com/article/7352)</sub>

**An extended gripper on the EP engineer blocks the camera, so line following fails**  
Move the camera further forward on the arm or below it with a 3D-printed adapter. Another idea is a servo at the end of the arm that folds the added gripper out of view. The EP takes only one camera, so a second one for the line is not possible. One reply warns that removing the stock arm largely breaks the automatic program. <sub>2021 · thread [1](https://bbs.robomaster.com/article/7352)</sub>

## Shooting and power rune

**Gel beads drop right after leaving the barrel of an RMYC infantry robot**  
Use the official gel beads; cheap ones tend to break inside the barrel. Remove the barrel, check it for blockage and refit it. Cotton swabs do not clean it fully. If it still fails, have the shooter motor checked: one team found out only during a repair that the motor was the fault. <sub>2022 · thread [1](https://bbs.robomaster.com/article/9000)</sub>

**How can a program hit the RMYC number tags in order or solve the 24-point rune?**  
2020-2022 season tasks. Number tag marker IDs: 11-15 for 1-5 (2020), 11-19 for 1-9 (2021). Loop through the IDs in order, skip absent ones, convert each tag's image coordinates to yaw and pitch, then fire. For 24 points (2022), brute-force all number orders and operations; one team found the time negligible. Operator marker IDs, per one author: plus 50, minus 51, multiply 43, divide 52. <sub>tested; 2021 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/8378), [2](https://bbs.robomaster.com/article/8761), [3](https://bbs.robomaster.com/article/8959)</sub>

## Engineer robot

**How can we modify an EP engineer for RMYC pickup tasks?**  
Check the current rules before you add or remove parts: one modified engineer was rejected at a regional inspection. In 2022 most teams used a mechanical gripper; a few used a suction cup driven by a DC motor. Ideas from 2021: a gripper servo turning -180 to +180 degrees, an SDK-controlled multi-axis arm or a roller intake. To line up with the resource island, try the EP's infrared sensor. <sub>2021 to 2022; older gear · threads [1](https://bbs.robomaster.com/article/8966), [2](https://bbs.robomaster.com/article/7935), [3](https://bbs.robomaster.com/article/7933)</sub>

## 2019 robot kit

**How do I connect my own camera or STM32 to the 2019 robot kit, and why does printf show nothing?**  
Camera or STM32: connect by UART. The 8 module connectors are CAN ports, but they run an internal protocol that users cannot call. printf: it compiles, but its output is not visible. Read values at a breakpoint in the IDE's debug mode, send them over serial to a PC terminal (competition kit only) or show them on the 7-segment display module. <sub>staff; 2019 to 2020; older gear · thread [1](https://bbs.robomaster.com/article/6645)</sub>
