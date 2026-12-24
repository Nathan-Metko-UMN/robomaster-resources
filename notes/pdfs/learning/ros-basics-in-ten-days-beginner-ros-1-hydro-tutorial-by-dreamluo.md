# ROS Basics in Ten Days: beginner ROS 1 (Hydro) tutorial by dreamluo

<!-- source: https://bbs.robomaster.com/article/4740 -->
<!-- section: learning/robotics-courses -->
<!-- about: Chinese beginner tutorial for ROS 1 Hydro covering install, catkin, topics, services and simple C++ nodes; dated, and close to the official English tutorials. -->

A 53-page beginner course on ROS 1 by Luo Zhenhua (dreamluo), shared in a 2018 list of ROS learning material. It targets ROS Hydro on Ubuntu 12.04, both long out of support, and is not specific to RoboMaster. It largely follows the official ROS wiki beginner tutorials, which are in English.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201807/23/163811h5wvvvvh5v3h5c5v.attach/ROS%E5%8D%81%E5%A4%A9%E5%AD%A6%E5%9F%BA%E7%A1%80%EF%BC%88by%20dreamluo%29.pdf) · [Forum post](https://bbs.robomaster.com/article/4740) · 53 pages

## Key points

- For an English reader the official tutorials at wiki.ros.org are the better choice: the author works from that site, and the example packages, code and comments here match it.
- Despite the ten-day title, the file holds seven lessons: package mirrors, installing ROS, workspaces and packages, core concepts, launch/msg/srv files, a C++ publisher and subscriber, and a C++ service and client.
- The install steps are dated. They cover Ubuntu 12.04, 12.10 and 13.04 with the ros-hydro-desktop-full package, so do not copy the mirror lists or apt commands onto a current machine.
- Lesson 1 covers only Ubuntu package mirrors in China. The author stresses this step because his own ROS install was still unfinished after two days when he skipped it.
- Workspace rules that still hold for ROS 1: every catkin package needs package.xml and CMakeLists.txt, each folder holds one package, packages cannot be nested, and catkin_make runs from the workspace root.
- Core concepts are taught with the turtlesim demo: nodes, topics, services and the parameter server, inspected with rosnode, rostopic, rosservice, rosparam and rqt_graph.
- The C++ talker publishes a string at 10 Hz with a queue of 1000 messages. The author advises keeping ros::spinOnce() in the loop, because callbacks added later will not run without it.
- The service example adds two integers. It shows the full path from .srv file to generated header, server, client and the CMakeLists.txt entries.
- It stops at the basics: no Python nodes, tf, URDF, navigation, robot simulation or ROS 2.

## Where to look

| Pages | Topic |
|---|---|
| 1-5 | Ubuntu package mirrors in China (outdated) |
| 6-8 | Installing ROS Hydro and setting up the shell |
| 9-15 | Catkin workspace, creating and building a package |
| 16-21 | Nodes and topics with turtlesim |
| 21-24 | Services |
| 24-25 | Parameter server |
| 27-30 | Log levels and roslaunch |
| 30-36 | Defining msg and srv files |
| 37-47 | C++ publisher and subscriber, with build and run |
| 49-53 | C++ service and client |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
