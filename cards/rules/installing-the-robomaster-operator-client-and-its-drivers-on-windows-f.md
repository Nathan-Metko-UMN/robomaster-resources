# Installing the RoboMaster operator client and its drivers on Windows (forum share, 2020)

<!-- source: https://bbs.robomaster.com/article/7556 -->
<!-- section: rules/referee-system -->
<!-- about: Short 2020 guide to installing the RoboMaster operator client, its drivers and the video link network settings on Windows, with basic fixes. -->

A 4-page setup guide shared on the forum in October 2020 for getting the RoboMaster operator client and video link running on a PC. No team is named. It covers client v6.2.0.12, so versions and links may be outdated; check current DJI documents first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202010/20/000132a84npknioke82k2e.attach/%E6%93%8D%E4%BD%9C%E6%89%8B%E5%AE%A2%E6%88%B7%E7%AB%AF%E5%AE%89%E8%A3%85%E6%96%B9%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/7556) · 4 pages

## Key points

- Two drivers are needed before the client: DJI Phantom 4 Drivers 1.2 and DJI_WIN_Driver_Installer (the remote controller driver). The guide links to RoboMaster product pages for both, and for client v6.2.0.12 (Chinese and English).
- DJI_WIN_Driver_Installer may refuse to install with an expired-time error. The author's workaround is to set the PC clock back to the year 2000, install, then restore the current date before using the client.
- Wiring: the video link receiver connects to the PC over USB Type-C and the remote controller over micro USB. The remote can be plugged in last.
- With the receiver plugged in, change the IP address of the network adapter named "Remote NDIS based Internet Sharing Device", then reboot. The address values are not in the extracted text; look at page 3 of the PDF.
- Start the client as administrator, power the robot and video link, then press P in the client and log in. A working link shows a green connection status and a live data rate.
- If there is no picture, restart the video link, the client and the PC. If the video stutters, move to a USB 3.0 port or replace the cable.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Drivers, client download links, clock workaround, cabling |
| 2 | Choosing the correct network adapter |
| 3 | IP address settings, first launch and login |
| 4 | Fixes for no picture or stuttering video |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
