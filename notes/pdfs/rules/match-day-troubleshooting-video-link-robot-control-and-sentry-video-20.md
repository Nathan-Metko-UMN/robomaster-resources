# Match-day troubleshooting: video link, robot control and sentry video (2015)

<!-- source: https://bbs.robomaster.com/article/904 -->
<!-- section: rules/referee-system -->
<!-- about: 2015 match-day checklist for lost or corrupted video, robots that ignore operator input, and sentry video faults. -->

Short troubleshooting sheet for faults seen at matches, shared as a forum post dated 2015-07-09; no team is named. It covers the 2015-era video link and remote control setup, so indicator lights and channel handling may not match current referee system hardware.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201507/09/190310lm9cqg95nh99q9nn.attach/%E6%AF%94%E8%B5%9B%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98%E8%A7%A3%E5%86%B3%E5%8A%9E%E6%B3%95.docx) · [Forum post](https://bbs.robomaster.com/article/904) · 2015

## Key points

- PC shows a steady "connecting" but no picture: the receiver is fine and the fault is on the robot side. Check that the robot is powered and on the matching channel, then restart it.
- If that restart does not help, look for a nearby robot on the same channel. Switch that one off, restart your own robot and wait for it to finish booting.
- A flashing "connecting" message means another robot on the same channel is active nearby. No "connecting" message and no picture points to the receiver: unplug its power and plug it back in.
- Corrupted, green, stuttering or torn video means interference at the transmitter. Check the channels of robots close by first, then those of all robots on and off the field.
- Gun-carrying turret vehicles (a separate robot type in the source) should normally have no video channel at all. One set by mistake is a listed cause of interference, so check for it.
- Keyboard and mouse do nothing: the remote's right-hand switch must be in the middle position. If it is, move it to the top to drive by remote; if that works, replace the micro USB cable.
- Remote does nothing either: check that you picked up the right remote and that it is switched on, then restart the robot.
- Sentry has no video: both receiver lights steady means check the HDMI cable and adapter to the PC. Network steady but video flashing means a faulty camera or a bad connection from camera to transmitter. Both flashing means restart the sentry's transmitter.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
