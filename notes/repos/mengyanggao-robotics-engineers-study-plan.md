# Robotics Engineers Study Plan: six-year self-study guide by Shuo Yang (Zhihu article copy)

<!-- source: https://github.com/MengyangGao/Robotics-Engineers-Study-Plan -->
<!-- section: learning/robotics-courses -->
<!-- about: Copy of Shuo Yang's 2016 Zhihu article: a year-by-year robotics study plan from freshman year to the second year of graduate school, with book lists and project ideas. -->

A long Chinese article, copied into one README, that lays out what to learn and build from freshman year to the second year of graduate school to become a robotics engineer with a slight software focus. It is reading material only: no code, CAD or robot design.

[Repository](https://github.com/MengyangGao/Robotics-Engineers-Study-Plan) · license: not stated · last change 2025-03-09

## Build and run

1. Year 1: calculus, linear algebra (`Linear Algebra Done Wrong`, first 6 chapters, about 200 pages), Python with Numpy, then C on Linux, makefiles, basic HTML and JavaScript.
2. Year 2: SolidWorks, digital circuits, STM32, UART/SPI/I2C/CAN, motor drive, PID, moving a four-wheel chassis, basic sensors, soldering, machining, CMake, Simulink inverted pendulum. Join a Robocon or RoboMaster team.
3. Year 3: build one complete robot alone, such as a RoboMaster robot or a quadrotor. Study real-time operating systems and software engineering, keep a parts list and a bug list, then choose a research direction.
4. Year 4: ROS, Gazebo, V-REP, Simulink, convex optimization, numerical computing, rotation representations, LaTeX. Sample the 10-book reading list and do a graduation project of 3 months or more.
5. Graduate year 1: read the books for your field closely, run PTAM, viso2, SVO, LSD-SLAM and ORB-SLAM if you work on visual localization, and learn Kalman filtering, arm control and simulation.
6. Graduate year 2: finish 4 or 5 books and more than 50 papers, write papers, try FPGA or GPU optimization or reinforcement learning, and practice presenting by teaching the robot team.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MengyangGao/Robotics-Engineers-Study-Plan/blob/main/README.md) | The whole article: introduction, one section per study year (four undergraduate, two graduate), and a closing note. The numbered book list is in the fourth-year section. |

## Good to know

- The plan assumes 6 to 8 hours of study per day, all year, on top of classes and coursework.
- The text dates from 2016, with a last edit in 2018. It recommends Ubuntu 14.04, original ROS and the DJI M100 drone, so replace the tool versions with current ones and treat the theory and book advice as the lasting part.
- RoboMaster appears as a practice project, not as a technical topic. The article names gimbal control, shooter control, power control and OpenCV target recognition as skills to learn, but does not explain how to build them.
- The quadrotor path has 5 steps: fly a kit with an STM32F405 flight controller, read its schematics and code, add an ultrasonic height loop, learn the attitude math, then design your own board for under 1000 yuan.
- It warns that competitions give weak theory training and encourage quick fixes, such as hammering a bent load-bearing part straight or tuning PID by trial and error without a dynamic model.
- Most of the listed books are in English, and several have free PDF links, including Convex Optimization and A Mathematical Introduction to Robotic Manipulation. Links were not checked for this note.
- Some advice is specific to students in China, such as VPN access, Taobao shops, Chinese forums and graduate school admission.
- The author describes himself as having run DJI's RoboMaster competition and summer camp, and says the plan is mainly a summary of how he studied.
- No license is stated. The repository was created and last changed on 2025-03-09 and credits the original article at zhuanlan.zhihu.com/p/22266788.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
