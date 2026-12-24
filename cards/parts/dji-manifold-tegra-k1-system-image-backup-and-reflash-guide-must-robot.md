# DJI Manifold (Tegra K1) system image backup and reflash guide, MUST Robotic, 2017

<!-- source: https://bbs.robomaster.com/article/3668 -->
<!-- section: parts/compute -->
<!-- about: How to back up, restore and reflash the original DJI Manifold (Tegra K1) from an Ubuntu 14.04 host. The forum post concerns the error "download command failed NvError 0x120002". -->

Five-page how-to signed "Must_Robotic", posted in November 2017, for backing up and reflashing the first DJI Manifold onboard computer after a failed Ubuntu upgrade or boot hang. It is old: the commands target the jetson-tk1 board and an Ubuntu 14.04 host, so it only helps if you still own that unit.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201905/06/212031hchnv45b51mirmer.attach/Manifold_solution.pdf) · [Forum post](https://bbs.robomaster.com/article/3668) · 5 pages

## Key points

- Symptoms it addresses: an Ubuntu upgrade that fails halfway, then a reboot stuck on the startup screen or showing garbled text, or a crashed system that needs a reinstall.
- Host requirements: a 64-bit Ubuntu 14.04 computer with more than 16 GB of free disk. A virtual machine also works.
- Put the Manifold in recovery mode, connect it to the host and run lsusb. An NVIDIA entry means it is ready; if none appears, redo the connection steps.
- The tools come from DJI's Manifold download page as manifold_image_v1.0.tar.gz, unpacked with sudo tar into ~/manifold.
- To back up a unit, go to Linux_for_Tegra/bootloader, rename any old system.img, then run: sudo ./nvflash --read APP system.img --bl ardbeg/fastboot.bin --go. Allow about 3 hours in a virtual machine.
- To restore the factory system, run sudo ./flash.sh jetson-tk1 mmcblk0p1 from Linux_for_Tegra. It takes about half an hour and ends with a success message.
- To restore your own saved image, add the -r flag to the same flash.sh command. This takes about 3 hours.
- If reading the image fails, the authors blame missing system files or a system.img that was removed without a backup being made. Their fix is a factory restore first, then a new image; if that errors, try the -r restore, then the factory one.
- Loop-mounting system.img to check its contents is optional. The guide types the last command as "unmount"; the actual Linux command is umount.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Symptoms, host requirements, cable connection |
| 2 | Recovery mode check with lsusb, download and unpacking |
| 3 | Reading a backup image from the Manifold |
| 4 | Factory restore, restore from backup, optional image mount |
| 5 | Fixes when making the image fails |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
