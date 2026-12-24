# Cygnomatic ros2-workspace: VS Code dev container template for ROS 2 with WSL2 and CUDA

<!-- source: https://github.com/cygnomatic/ros2-workspace -->
<!-- section: tools/other -->
<!-- about: VS Code dev container template for ROS 2 with built-in CUDA, covering WSL2 and Linux setup and USB passthrough for cameras and serial ports on Windows. -->

A Docker-based ROS 2 workspace template for VS Code by Cygnomatic (Beijing University of Posts and Telecommunications). It is a fork of athackst/vscode_ros2_workspace with better WSL2 support. It provides a development environment only; the README describes no robot code.

[Repository](https://github.com/cygnomatic/ros2-workspace) · Shell · Cygnomatic (Beijing University of Posts and Telecommunications) · license: Apache-2.0 · last change 2025-01-25

## What you need

- Windows with WSL2, or Linux
- Docker Desktop on Windows; Docker Engine on Linux
- VS Code with the Dev Containers extension (`ms-vscode-remote.remote-containers`)
- At least 5 GB free on the system drive
- Windows USB passthrough only: usbipd-win 4.0 or newer
- Windows USB passthrough only: a separate Ubuntu-22.04 WSL distribution

## Build and run

1. Windows: in an administrator terminal run `wsl --install`, then `winget install Docker.DockerDesktop`, and start Docker Desktop. Login can be skipped. Linux: follow the Docker Engine install docs.
2. Clone the repository and open its folder in VS Code. Press Ctrl+P and enter `ext install ms-vscode-remote.remote-containers`.
3. Press Ctrl+Shift+P and choose `Dev Containers: Rebuild and Reopen in Container`. The first image build can take up to 10 minutes.
4. Check the result: a new VS Code terminal should show the user name `ros`, and the bottom left corner should say "Dev Container".
5. USB on Windows: run `winget install usbipd` and `wsl --install Ubuntu-22.04`. Keep the Ubuntu window open until the USB setup is finished.
6. In an administrator terminal run `usbipd list` and note the BUSID of the camera or serial device. Then run `wsl --set-default Ubuntu-22.04`.
7. Run `usbipd bind --busid=<BUSID>` and `usbipd attach --wsl --busid=<BUSID>`. Repeat this step after every reboot of the Windows host.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cygnomatic/ros2-workspace/blob/main/README.md) | Setup guide in mixed Chinese and English: Docker, dev container, USB passthrough, CUDA, team image pipeline |
| [`.devcontainer/`](https://github.com/cygnomatic/ros2-workspace/tree/main/.devcontainer) | Container definition, including `Dockerfile` and `Dockerfile.l4t35` |
| `.devcontainer/requirements/` | Dependency lists to edit when adapting the image |
| [`.vscode/`](https://github.com/cygnomatic/ros2-workspace/tree/main/.vscode) | VS Code workspace settings folder |
| [`src/`](https://github.com/cygnomatic/ros2-workspace/tree/main/src) | Source folder of the workspace; contents not shown in the material read |
| [`.gitmodules`](https://github.com/cygnomatic/ros2-workspace/blob/main/.gitmodules) | Git submodule list; check it before cloning |

## Good to know

- The README does not name the ROS 2 distribution or the CUDA version. Check the Dockerfiles in `.devcontainer/` before you commit to it.
- CUDA is already inside the Docker image. The README says not to install CUDA in WSL or CUDA for WSL2 separately.
- Turn off the TUN mode of any proxy software when opening the container, or the VS Code extensions fail to install automatically.
- USB passthrough on Windows is a workaround: usbipd-win cannot attach directly to the `docker-desktop` distribution, so a separate Ubuntu 22.04 is used. The authors call it usable but not elegant. Linux needs no extra USB steps.
- The section on adapting the template is marked as not open to outsiders. It relies on the team's CodeUp and CircleCI setup to build images when a tag is pushed.
- The team customizes by editing `.devcontainer/requirements/`, building an image in CircleCI, and setting it as the base image in both Dockerfiles. The README gives no method without that pipeline.
- The name `Dockerfile.l4t35` suggests a variant for NVIDIA Jetson (L4T 35), but the README does not explain it or give deployment steps.
- License is Apache-2.0. The repository was last changed on 2025-01-25; the upstream project is athackst/vscode_ros2_workspace.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
