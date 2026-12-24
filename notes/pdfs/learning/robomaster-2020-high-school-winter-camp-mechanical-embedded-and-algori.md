# RoboMaster 2020 High School Winter Camp: Mechanical, Embedded and Algorithm Study Guide

<!-- source: https://bbs.robomaster.com/article/6762 -->
<!-- section: learning/getting-started -->
<!-- about: Short 2019 study guide from DJI's RoboMaster 2020 high school winter camp, with step-by-step learning paths for mechanical, embedded and ROS beginners. -->

Two-page pre-camp study guide for students admitted to DJI's RoboMaster 2020 high school robotics winter camp, dated 2019-12-13. It sorts learners by experience and lists what to study next, plus hints for the application questions. It is old, so some links may be dead.

[Chinese PDF](https://rm-static.djicdn.com/robomasters/public/document/%E3%80%8ARoboMaster%202020%E6%9C%BA%E5%99%A8%E4%BA%BA%E4%B8%BB%E9%A2%98%E5%86%AC%E4%BB%A4%E8%90%A5-%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%8D%97%E3%80%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/6762) · 2 pages · DJI RoboMaster (organizer) · 2020

## Key points

- Mechanical beginners: read textbooks on machine design and mechanism theory, watch mechanism animations online, and take apart household appliances or toys, then put them back together.
- Mechanical students with contest experience: learn one 3D CAD tool well, preferably SolidWorks because the camp uses it. The target is drawing parts and assemblies fluently; practice on everyday mechanisms such as a folding table or drawer.
- Mechanical exercise: look at motor-driven machines around you and identify the prime mover, transmission, actuating parts and sensors, then ask whether a better design exists.
- Embedded path, step 1: complete beginners start with an Arduino Uno kit. All embedded students must also watch the RoboMaster open course on Bilibili.
- Embedded path, step 2: those at ease with Arduino move to STM32 on an ALIENTEK (Zhengdian Yuanzi) Mini board. Run the LED and serial examples first, then change how they work, for example by adding double buffering.
- No board yet? The guide suggests learning in the Keil MDK simulator, and warns that unlicensed MDK only compiles programs up to 2 KB.
- Embedded path, step 3: students from FRC, FTC or maker events port FreeRTOS to the Mini board, run two threads blinking two LEDs at different rates, and study serial timing at the hardware level.
- Embedded path, step 4: those who know low-level development write their own PID code and test it on a purchased PID practice rig, read the RoboMaster Type A board and motor manuals, and learn STM32 CAN.
- Application questions: answer 2-3 on drone uses, accelerometers versus gyroscopes, positioning sensors and algorithms, or data buses. The ROS task covers nodes, topics and the TF library, with links to the ROS wiki and cse.sc.edu/~jokane/agitr.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Mechanical study path by experience level, SolidWorks courses, practice exercises |
| 1-2 | Embedded study path: Arduino, STM32, FreeRTOS, PID, CAN |
| 2 | Hints for embedded and algorithm application questions: C, PID, drone sensors, ROS and TF links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
