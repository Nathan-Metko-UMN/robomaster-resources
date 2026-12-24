# Operator client setup guide: connecting PC, remote, server and video link (V1.1, May 2023)

<!-- source: https://bbs.robomaster.com/article/9328 -->
<!-- section: strategy/operator-training -->
<!-- about: Step-by-step 2023 guide to connecting the operator client to the remote, match server and video link, with a fix for a missing picture. -->

A 7-page how-to signed only "CNZ", with no team named, dated May 2023, for getting the RoboMaster operator client running with a robot. It uses the RMUC client as its example. Client versions, download links and video link hardware may have changed since, so check the current official manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202305/08/195934a4hmwwzjzwwd4t4z.attach/%E6%93%8D%E4%BD%9C%E6%89%8B%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/9328) · 7 pages · 2023

## Key points

- Before starting, read the official user manual and install three things from the RoboMaster product pages: the remote control driver (the same one the main controller uses), the video link receiver driver, and the client. RMUL and RMUC have separate client downloads.
- Launch settings: 1920x1080 window size, the window box (which controls full-screen display) left unticked, and the high frame rate option. Then press PLAY.
- Without a server you can still test keyboard driving. Connect the PC to the remote's charging port by USB and switch the remote on; the remote icon at the lower left turns from gray to green once linked.
- Keyboard control only starts when the remote's lever is in the position your firmware assigns to keyboard mode. Plugging in the PC does not disable normal stick control.
- A server connection is needed to see the custom UI and power data. Join the robot's main controller to the server Wi-Fi, join the PC to the same Wi-Fi, then press P to open settings.
- The login ID must match the robot: R or B for the side plus the robot number, so red infantry 4 logs in as R4. The number can be read on the main controller.
- For video, connect the receiver to the PC by USB-C. It appears as a network adapter, and you must set its IP address in the Windows network properties.
- The settings panel shows two video states: the PC-to-receiver serial link and the receiver-to-robot-transmitter link. Both must be connected before a picture appears.
- If both states show connected but there is no picture after about 30 s, power-cycle the receiver while leaving the data cable plugged in.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Version log, driver and client download links |
| 2-3 | Client launch and display settings |
| 3 | Keyboard control without a server |
| 3-4 | Server connection and robot ID login |
| 5 | Video receiver connection and IP setup |
| 6-7 | Video link status checks and no-picture fix |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
