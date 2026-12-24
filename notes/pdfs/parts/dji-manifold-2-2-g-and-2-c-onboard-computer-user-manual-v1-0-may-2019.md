# DJI Manifold 2 (2-G and 2-C) onboard computer user manual, v1.0, May 2019

<!-- source: https://bbs.robomaster.com/wiki/20204847/814506 -->
<!-- section: parts/compute -->
<!-- about: DJI's 2019 manual for the Manifold 2-G and 2-C onboard computers: pinouts, power limits, default login, recovery steps and mounting dimensions. -->

DJI's official Chinese user manual for the Manifold 2 onboard computers: 2-G (Jetson TX2) and 2-C (Intel i7-8550U). It covers ports, pinouts, power, setup and system recovery. It dates from 2019 and describes Ubuntu 16.04 software, so it mainly helps teams that own or inherit one.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/2d9a920fc454467b870359dd727878ea1760865888557/Manifold_2_%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E_v1.0_CHS.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814506) · 16 pages · DJI

## Key points

- Two versions share a 91 x 61 x 35 mm body and 8 GB DDR4. The 2-G has a Jetson TX2, 32 GB eMMC, 128 GB SSD and Wi-Fi, at about 230 g. The 2-C has an i7-8550U and 256 GB SSD, with no Wi-Fi, at about 205 g.
- Power input is 13.2-27 V for the 2-G (3-25 W) and 15.2-27 V for the 2-C (5-60 W). Each has two independent XT30 inputs and draws from whichever source has the higher voltage.
- The bundled power module takes a 4S-6S pack on XT60 (30 A continuous, 60 A peak) and feeds five parallel XT30 outputs. A sixth XT30 runs from the wall adapter, so the computer can stay on during a battery swap.
- Only the 2-G has working CAN: two ports, 3.3 V TTL, up to 2 M. On the 2-C the same connector is dead, so plan on a separate adapter if you need CAN.
- UART is 3.3 V TTL with no power output. The 2-G has two ports up to 3 M baud, but its 921600 setting really runs at 910000 and may fail with devices that also have baud error. The 2-C has one port, limited to 115200.
- UART0 (ttyS0) is the debug terminal at 115200 baud by default, so do not wire a flight controller to it. On the 2-G use UART1 (ttyTHS2); otherwise use a USB serial adapter.
- Default login is user dji, password dji. Both versions ship with Ubuntu 16.04, ROS, OpenCV 3.0, Eigen, Ceres and GCC 7; only the 2-G adds JetPack 3.3 and CUDA 9.
- To enter recovery on the 2-G, connect Micro-B USB to an Ubuntu host, hold RCV then RST on the switch board, and release both after 2 seconds. lsusb on the host should then list an NVIDIA device.
- Restore the 2-G with DJI's image, not NVIDIA's stock TX2 JetPack, which leaves most hardware ports not working. Unpack the image with sudo and keep over 32 GB free on the host. Backup and restore cover the eMMC only, not the SSD.
- A 2-C stored for a long time can lose its BIOS settings when the CMOS battery drains. Enter BIOS with Esc or Del, press F3 for defaults and F4 to save, then leave it powered for at least 30 minutes to recharge.
- Mounting holes are M2.5: 5.5 mm thread depth on the computer, 3.5 mm on the accessories. Longer screws can damage internal parts. Do not hot-plug anything on the I/O connector.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety warnings and product overview |
| 4 | Box contents and cables |
| 5-6 | Ports, UART/CAN/I/O pinouts and baud limits |
| 7 | Power module ports and current limits |
| 8 | USB hub and switch board buttons |
| 9 | Login, network setup and preinstalled software |
| 10 | 2-C BIOS reset; 2-G recovery mode |
| 10-12 | 2-G image backup and restore commands |
| 12-13 | Mounting and wiring to DJI flight controllers |
| 14 | Specification table |
| 15 | Power adapters and dimension drawing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
