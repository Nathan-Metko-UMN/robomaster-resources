# Pole-climbing lookout sentry design, North China University of Technology, RoboMaster 2015

<!-- source: https://bbs.robomaster.com/article/1259 -->
<!-- section: mechanical/sentry -->
<!-- about: Short 2015 note on a pole-climbing lookout sentry: three-camera view, 1:90 drive motors, clamp grip and ultrasonic height hold. -->

Very short text write-up of a RoboMaster 2015 sentry by North China University of Technology, posted in a showcase of finals technical reports. The sentry climbs a round pole and acts as a camera lookout. The design is from 2015, so check current rules before reusing any of it.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/04/171646mhzdcuhbamhdyyia.attach/%E5%8C%97%E6%96%B9%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6-%E5%93%A8%E5%85%B5%E8%AE%BE%E8%AE%A1.docx) · [Forum post](https://bbs.robomaster.com/article/1259) · North China University of Technology · 2015

## Key points

- Vision: three cameras spaced 120 degrees apart around the body, so the pole and the robot itself block as little as possible. A Raspberry Pi combines the three images into a near-360-degree view for the team's commander.
- Drive motor ratio: 1:90, chosen after testing. Lower reductions lacked torque, drew too much current and overheated, which overloaded the power supply and could burn it out. Higher reductions climbed too slowly.
- Grip: a 775-motor servo with a high-reduction gearbox closes two clamps on the pole. Holding at stall overheats it, so the team cuts servo power at the target height and relies on the unpowered gearbox's resistance to keep the grip.
- Height hold: an ultrasonic sensor on the underside switches the drive motor on below the set height and off once it is reached. If the robot slips down, the motor restarts. The text describes only this on/off logic, with no other control method.
- Structure: the body is carbon fiber plate, chosen to save weight and to resist cracking or bending when hit by projectiles high on the pole. The team also credits it with helping prevent a fall if the control board fails, but does not explain how.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
