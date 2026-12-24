# FishROS install: menu-driven one-line installer for ROS, Docker and Chinese mirrors

<!-- source: https://github.com/fishros/install -->
<!-- section: tools/other -->
<!-- about: Menu-driven one-line installer for ROS 1 or ROS 2 on PC, Raspberry Pi or Jetson, plus Docker, VS Code, common ROS packages and Chinese package mirrors. -->

A Python and shell script by Xiaoyu (FishROS) that sets up ROS 1 or ROS 2 on a PC, Raspberry Pi or Jetson from a numbered menu. It also installs developer tools and switches package sources to mirrors in China. It is general ROS tooling, not robot code for RoboMaster.

[Repository](https://github.com/fishros/install) · Python · license: not stated · last change 2026-12-15

## What you need

- Ubuntu or Debian Linux (the system source tool lists all versions of both)
- PC, Raspberry Pi or Jetson; VS Code and Docker entries support amd64 and arm64
- Network access to fishros.com, or your own HTTP server hosting the files
- `wget`
- For Dockerfile use: `python3-yaml`; the Ubuntu 22.04 example also installs `python3` and `python3-distro`
- Ubuntu 16, 18 or 20 with ROS 1 for the Cartographer entry

## Build and run

1. Start the menu in a terminal: `source <(wget -qO- http://fishros.com/install)`
2. Enter `1` for ROS. Then pick `1` (beginner mode: detects the system, speed-tests mirrors, picks the ROS version) or `2` (expert mode: you choose mirror and version).
3. If your OS version does not match the ROS version you want, enter `11` to install ROS in Docker.
4. Optional entries: `4` ROS environment, `3` rosdepc, `22` common ROS packages (Nav2, slam_toolbox, Cartographer, teleop), `7` VS Code, `8` Docker, `5` system package mirror, `13` Python mirror, `17` Docker proxy.
5. To repeat an install unattended, run it once by hand, then copy the recorded choices: `cp /tmp/fish_install.yaml ./`
6. In a Dockerfile, write `fish_install.yaml` first, then run `wget http://fishros.com/install -O fishros && /bin/bash fishros`. The README has two full examples.
7. To self-host, set line 1 of `install` to `export FISHROS_URL=http://<server IP>:8080/` and run `python3 -m http.server 8080` in the repository folder.
8. On the target machine, run `wget http://<server IP>:8080/install -O fishros && . fishros`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/fishros/install/blob/master/README.md) | Tool list with menu numbers, usage, Dockerfile examples, contribution guide (Chinese) |
| [`install`](https://github.com/fishros/install/blob/master/install) | Shell entry point; line 1 sets the download address `FISHROS_URL` |
| [`install.py`](https://github.com/fishros/install/blob/master/install.py) | Main Python program; holds the `tools` list where menu entries are registered |
| [`tools/base.py`](https://github.com/fishros/install/blob/master/tools/base.py) | Shared helpers: printing, files, apt, menus, command execution, OS and architecture info |
| [`tools/tool_install_ros.py`](https://github.com/fishros/install/blob/master/tools/tool_install_ros.py) | ROS installer |
| [`tools/tool_install_ros_with_docker.py`](https://github.com/fishros/install/blob/master/tools/tool_install_ros_with_docker.py) | ROS in Docker installer |
| [`tools/tool_install_ros_pkgs.py`](https://github.com/fishros/install/blob/master/tools/tool_install_ros_pkgs.py) | Common ROS packages installer |
| [`tools/tool_config_system_source.py`](https://github.com/fishros/install/blob/master/tools/tool_config_system_source.py) | System package source (apt mirror) switcher |
| [`tools/tool_config_rosenv.py`](https://github.com/fishros/install/blob/master/tools/tool_config_rosenv.py) | ROS environment setup |
| [`tools/translation/translator.py`](https://github.com/fishros/install/blob/master/tools/translation/translator.py) | Translation module; the README does not describe it |
| [`tests/`](https://github.com/fishros/install/tree/master/tests) | Test runner, ROS architecture test, report generator and a sample choices file |
| [`Dockerfile`](https://github.com/fishros/install/blob/master/Dockerfile) | Dockerfile at the repository root |

## Good to know

- The mirror features target users in China. From the US, the default package servers may be the better choice; use expert mode (`2`) to choose the mirror yourself.
- The start command runs a script fetched over plain HTTP in your current shell, and the tool scripts are then downloaded from the same address. Read `install` and `install.py` first, or self-host a reviewed copy.
- Menu numbers are fixed because unattended setups select by number; new tools only get new numbers.
- The Dockerfile examples answer nested menus by number. The sub-menu choices may differ between versions, so record a fresh `/tmp/fish_install.yaml` rather than copying the README values.
- The standalone Cartographer entry (`9`) is ROS 1 only. Entry `22` lists Cartographer among the common ROS packages.
- rosdepc (entry `3`) is the author's version of rosdep for use in China.
- To add a tool, create `tools/tool_install_xxx.py` or `tools/tool_config_xxx.py` from the README template, put the logic in `run()`, and register it in `install.py`.
- The README is in Chinese. A translation module exists in `tools/translation/`, but the README does not say whether the menu can be shown in English.
- No license is stated, and the README gives no uninstall steps for ROS and no list of supported ROS versions.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
