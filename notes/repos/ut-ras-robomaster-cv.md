# UT Austin Stampede vision coprocessor code (ROS 2, Jetson Orin Nano)

<!-- source: https://github.com/ut-ras/robomaster_cv -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of ut-ras/robomaster_cv. -->

ROS 2 code in C++ for a Jetson Orin Nano coprocessor. Has detection, preprocessing, UART, SPI and DJI serial folders, one sentry source file, a RealSense submodule and a Docker dev container. README says build_all is likely broken.

[Repository](https://github.com/ut-ras/robomaster_cv) · C++ · Stampede (University of Texas at Austin) · 2026 · license: not stated · last change 2026-04-19

## Known problems and fixes

- **Which labeling tool and classes did the team use, and what are the free tier limits?** Roboflow with classes 2, 7, red, blue, robot, layered on each image. 30 images were enough for a first trial model. The free tier was said to allow 10k images, or 100K with approved credits; premium features are a 14-day trial. ([issue 3](https://github.com/ut-ras/robomaster_cv/issues/3))
- **How to run a YOLO model in ROS 2 on the Jetson?** Suggested, not confirmed: NVIDIA's isaac_ros_yolov8 package, documented at nvidia-isaac-ros.github.io under isaac_ros_object_detection. ([issue 5](https://github.com/ut-ras/robomaster_cv/issues/5))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
