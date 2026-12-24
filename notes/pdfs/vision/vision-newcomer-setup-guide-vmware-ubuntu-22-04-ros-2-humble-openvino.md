# Vision newcomer setup guide: VMware, Ubuntu 22.04, ROS 2 Humble, OpenVINO

<!-- source: https://github.com/flairziv/Visual-Group-Training -->
<!-- section: vision/tutorials -->
<!-- about: Step-by-step setup of an Ubuntu 22.04 virtual machine for RoboMaster vision work, with ROS 2 Humble, camera driver, OpenVINO and disk repair. -->

A 37-page, screenshot-led setup manual (V1.0, dated 2025-08-08) for new vision group members in the 2026 season. It goes from a blank Windows PC to a virtual machine that can build and test the team's auto-aim code. The team is not named.

[Chinese PDF](https://raw.githubusercontent.com/flairziv/Visual-Group-Training/main/VMware_Ubuntu_Visual_Project_Template.pdf) · [Repo](https://github.com/flairziv/Visual-Group-Training) · 37 pages · 2026

## Key points

- Target setup: VMware Workstation 17 or later, Ubuntu 22.04 LTS and Python 3.8+, with CUDA 11.8 or 12.x optional. The suggested virtual machine size is 2 CPU cores and 8 GB of memory, on NAT or bridged networking.
- ROS 2 Humble (desktop version) and VS Code are both installed through the FishROS one-line menu script: option 1 for ROS, option 7 for VS Code. The ROS step takes about 5 to 6 minutes. The script can also switch to faster package mirrors.
- Other dependencies are the serial library built from source, the Hikvision industrial camera driver MVS 3.0.1, Ceres (libceres-dev), and two extra Humble packages: joint-state-publisher and asio-cmake-module.
- OpenVINO 2023.3.0 is unpacked into /opt/intel and renamed openvino2023, after a checksum test. The guide then also installs OpenVINO 2023.1.0 from Intel's APT repository, so two versions end up on the machine; check which one your build uses.
- If rosdep init or update fails, the fix given is a line in /etc/hosts that points raw.githubusercontent.com to 185.199.111.133. This is a workaround for blocked access and is probably not needed in the US.
- An appendix step enables the Intel GPU on a NUC onboard computer, using Intel compute-runtime 23.09.25812.14 and graphics compiler 1.0.13463.18 packages. It is not required inside a virtual machine.
- The final check is to build the team's code from its readme and run two test programs, one for armor plate detection and one for the power rune. That code and the supplied install packages are not included in the PDF.
- The recovery section covers a virtual machine that will not boot after a power cut damaged its ext4 disk: boot the Ubuntu ISO in Try mode, find the root partition with lsblk, and run fsck on it (/dev/sda3 in the example).
- Next the guide mounts the partition, checks that init exists, runs fsck again, then uses chroot to rebuild initramfs and GRUB. Unmount before that second fsck: checking a mounted disk can damage it. Some commands appear only in screenshots. Put the CD-ROM drive back in its normal boot position afterward.

## Where to look

| Pages | Topic |
|---|---|
| 3-11 | Version requirements and VMware Workstation install |
| 11-13 | Creating the virtual machine, installing Ubuntu, basic tools |
| 13-17 | ROS 2 Humble and VS Code through the FishROS script |
| 17-20 | Serial library, Hikvision MVS camera driver, Ceres |
| 21-24 | OpenVINO 2023 install |
| 24-27 | rosdep, the hosts file fix, and missing Humble packages |
| 27 | Intel GPU driver packages for a NUC |
| 28-29 | Building the team code and running the detection tests |
| 30-37 | Repairing a virtual machine that will not boot after a power cut |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
