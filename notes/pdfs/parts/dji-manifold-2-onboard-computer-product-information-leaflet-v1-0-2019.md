# DJI Manifold 2 onboard computer: product information leaflet v1.0 (2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814506 -->
<!-- section: parts/compute -->
<!-- about: DJI leaflet with specs, ports, power input and box contents for the Manifold 2-G (Jetson TX2) and 2-C (Core i7) onboard computers. -->

DJI's printed leaflet, dated May 2019, for the Manifold 2-G and 2-C onboard computers. It repeats a box list, warnings and one spec table in nine languages, English included. It is a 2019 product, so compare it with current onboard computers before buying.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d5625c4c214f45cd93ef30ace91ba4e81760865942095/Manifold_2_%E4%BA%A7%E5%93%81%E4%BF%A1%E6%81%AF_v1.0_Multi.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814506) · 27 pages · DJI

## Key points

- Manifold 2-G uses an NVIDIA Jetson TX2 with 8 GB of 128-bit DDR4 at 1333 MHz, 32 GB eMMC (about 28 GB usable) and a 128 GB SATA SSD. It weighs about 230 g.
- Manifold 2-C uses an Intel Core i7-8550U with 8 GB of 64-bit DDR4 at 2400 MHz and a 256 GB SATA SSD, with no eMMC. It weighs about 205 g. Both versions measure 91 x 61 x 35 mm.
- Power input differs: the 2-G takes 13.2-27.0 V and draws 3-25 W, while the 2-C takes 15.2-27.0 V and draws 5-60 W. Each has two independent power ports.
- I/O is the main wiring difference. The 2-G has 2 CAN, 2 UART, 1 I2C and 1 SPI port; the 2-C lists only 1 UART, so talking to a CAN bus from it needs an adapter or a separate controller.
- Both have gigabit Ethernet, two USB 3.0 Type-A ports and one USB 3.0 Micro-B port. Only the 2-G lists Wi-Fi (802.11a/b/g/n/ac, up to 866.7 Mbps), and its antennas ship only with that version.
- DJI warns that USB 3.0 devices plugged into the computer can interfere with GNSS or Wi-Fi signals and suggests shielding if needed. Parts also get hot in use; rated operating temperature is -25 to 45 C.
- The box includes a power distribution unit, USB 3.0 hub, button I/O extension unit, mounting brackets, AC adapter, and XT30, XT60-to-XT30, CAN/UART, I/O and OTG cables. The AC adapter differs between versions.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Box contents and cables, with pictures |
| 5 | English warnings, introduction and user guide link |
| 6 | English specification table for both versions |
| 7-8 | Chinese text and specifications |
| 9-22 | Same content in Japanese, German, Spanish, French, Italian, Dutch and Portuguese |
| 23-26 | FCC, Canadian and EU compliance, disposal, hazardous substances |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
