# STM32F4 omni-directional platform with on-chip color tracking and Android phone control (2015)

<!-- source: https://bbs.robomaster.com/article/122 -->
<!-- section: vision/tutorials -->
<!-- about: 2015 paper on an omni-directional robot with color tracking on an STM32F4 and tilt control from an Android phone. -->

A 16-page project paper, dated February 2015, on an omni-directional robot steered by tilting an Android phone, with color tracking running on an STM32F4 microcontroller. The author's team is not stated. It is a general embedded project, not a competition robot, and the hardware is old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/28/223915g10m70gig10m5150.attach/%E5%9F%BA%E4%BA%8ESTM32F4%E7%9A%84%E8%A7%86%E8%A7%89%E8%BF%BD%E8%B8%AA%E4%B8%8E%E6%89%8B%E6%9C%BA%E6%8E%A7%E5%88%B6%E8%BF%90%E5%8A%A8%E5%B9%B3%E5%8F%B0_%E8%AE%BA%E6%96%87.pdf) · [Forum post](https://bbs.robomaster.com/article/122) · 16 pages · not stated

## Key points

- One STM32F4 Discovery board (STM32F407VGT6, 168 MHz) handles both the camera tracking and the phone link. It sends commands over USART to separate motor driver boards.
- Tracking finds a colored block by hue in HSL space. The target hue comes from a histogram of the central half of the image, and the histogram is reused to retune parameters when light changes or fast motion loses the target.
- Reported search time is about 1 ms inside a region of interest and about 15 ms for the full image, short enough to fit between camera frames without an onboard computer.
- Two CMOS cameras worked: OV7725 (VGA at 60 fps) and MT9M111 (1280x960 at 15 fps, better color). The system target was only 15 fps, with a 102 degree view through a 3.1 mm lens.
- Listed targets: follow an object moving at 3 m/s from 2 m away, 5 ms control period, 10 m/s top speed, 200 W driver output. The test section shows photos and no measurements of these figures.
- Each brushed DC motor has a quadrature encoder and a driver board with an STM32F103CBT6 and a full H-bridge. The driver closes the speed loop itself after receiving a target speed or position.
- The phone (LG Nexus 4) fuses accelerometer, gyro and compass into yaw, pitch and roll with a complementary filter, chosen over an EKF for lower computing cost. The gyro gets the higher weight; the accelerometer corrects long-term drift.
- The author claims a 200 Hz attitude update rate and 0.5 to 1.0 degree Euler angle accuracy, looser than the 0.5 degree control accuracy in the target table.
- The phone connects by USB (Android ADK, with the STM32 as USB host) or Bluetooth. The Bluetooth version runs as a background service, so the link survives the screen turning off or an app switch.
- Limits: the paper has no source code listing, and the main software flowchart shows a frame-difference tracker that does not match the color method described in the text.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Target specifications |
| 3-4 | System layout, cameras, motor drivers |
| 4-5 | Color tracking method and timing |
| 5-6 | Phone attitude estimation and filter plot |
| 6-7 | Hardware and USB/Bluetooth schematics |
| 8 | Software structure and flowchart |
| 9-11 | Attitude, USB and tracking tests |
| 11-16 | Phone interface and driving demo photos |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
