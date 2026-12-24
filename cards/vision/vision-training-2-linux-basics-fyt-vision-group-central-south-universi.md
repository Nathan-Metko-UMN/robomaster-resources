# Vision Training 2: Linux Basics, FYT Vision Group (Central South University), 2024 season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Short beginner Linux lesson from the FYT vision group: Ubuntu 22.04 setup, basic commands, a first CMake build and practice tasks. -->

A 7-page first Linux lesson for new vision group members of team FYT, Central South University, written in September 2023 for the 2024 season. It goes from installing Ubuntu 22.04 to building a small C++ program with CMake.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD2-linux%E5%85%A5%E9%97%A8%E6%93%8D%E4%BD%9C.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 7 pages · FYT, Central South University · 2024

## Key points

- The team uses Ubuntu 22.04 on all robot onboard computers, and recruits install the same version on their own computers.
- Install route: write the image to a USB drive with Rufus, then boot from it. Newer laptops may need Secure Boot turned off, and those with a discrete GPU may need the direct-GPU display mode turned off.
- Recruits install offline, then run the third-party FishROS script to switch to a faster Chinese package mirror and install ROS and VS Code. Teams outside China do not need the mirror step.
- Power warning: the author says ext4 file systems corrupt easily, so never cut power to a Linux computer. Use the shutdown command, or you may have to reinstall the system and the whole environment.
- The reasons given for Linux over Windows are easier environment setup through apt or Docker, and lower system overhead, which leaves more computing power for the algorithms.
- Most sections end with small tasks: install Ubuntu; install fzf with apt and join WiFi using only commands; write and build a C++ program. The last set covers proxy setup, NoMachine, an AI chat site and the shutdown command.
- The build exercise is a one-file hello-world project using CMake and make. The author notes that real robot code is usually built under ROS2 with tools such as colcon, but follows the same basic flow.
- Tool advice: use the clangd extension in VS Code instead of the official C++ one. NoMachine is suggested for remote desktop, Foxglove for viewing ROS data and htop for system load.
- Little here is specific to RoboMaster, and the last pages cover proxy setup for internet access in China. An English Ubuntu tutorial covers the same commands; the lesson order and tasks are the reusable part.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Installing Ubuntu 22.04 and the setup script |
| 1-2 | Why Linux, ext4 power warning, directory layout |
| 3-4 | Basic file commands, wildcards, text editors, apt |
| 4-5 | First C++ project with CMake and make |
| 6 | Recommended tools, terminal shortcuts, AI help, internet access in China |
| 7 | Final tasks and a sample proxy configuration |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
