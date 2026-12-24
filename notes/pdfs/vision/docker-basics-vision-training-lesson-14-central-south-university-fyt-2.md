# Docker basics: vision training lesson 14, Central South University FYT, 2024 season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Short beginner lesson on Docker for vision members, with run flags, a sample Dockerfile and a ROS 2 Humble camera exercise. -->

A 4-page beginner lesson on Docker from the FYT vision group at Central South University, dated December 2023 and part of its 2024 season training set. It covers the core ideas, everyday commands, a sample Dockerfile and a ROS 2 Humble homework task.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD14-docker.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 4 pages · FYT, Central South University · 2024

## Key points

- Why the team teaches it: installing and downgrading libraries directly on a PC causes conflicts that can break projects that used to run. A container keeps each setup separate from the host.
- Containers share the host's low-level system and isolate only the libraries above it, so they are lighter than virtual machines, which simulate the whole system.
- Its analogy for new members: the Dockerfile is source code, the image is the compiled program, and a container is that program running. One image can start several isolated containers.
- The example run command for a vision container uses --privileged, mounts /dev from the host so devices are visible inside, and maps port 8765 to the host.
- The sample Dockerfile starts from ubuntu:22.04 and installs Python 3.10. Do not copy it as is: it copies hello.py into /aaa but the start command runs /hello.py, and it puts comments on the same line as instructions, which Docker does not treat as comments.
- For editing, it uses the VS Code Remote Development extension and attaches to a running container.
- Homework worth reusing: build a ROS 2 Humble image, publish webcam frames to /image_raw, write a subscriber that draws the image size on each frame, and view the result in Foxglove from outside the container.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why use Docker; virtual machines vs containers; Dockerfile, image and container |
| 2 | Command table, installation, help commands |
| 3 | Run flags explained, build/run/exec steps, VS Code setup, sample Dockerfile |
| 4 | ROS 2 Humble homework and reference links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
