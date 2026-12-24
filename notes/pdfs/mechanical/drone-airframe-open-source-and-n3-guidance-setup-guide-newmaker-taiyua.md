# Drone airframe open source and N3/Guidance setup guide, NewMaker (Taiyuan UST), RM2023

<!-- source: https://bbs.robomaster.com/wiki/4571/9409 -->
<!-- section: mechanical/drone -->
<!-- about: RM2023 quadcopter airframe design notes plus DJI N3 and Guidance setup, with tuning values, crash lessons and weight-saving choices. -->

Write-up by the RM2023 drone designer and pilot of NewMaker, Taiyuan University of Science and Technology: DJI N3 and Guidance setup, then quadcopter airframe drawings. The latest gimbal is not included, only an older one. Check current size, power and inspection rules; corrected in October 2025.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5c213fe913024b819c0a292508cde9bd1761270118088/%E6%97%A0%E4%BA%BA%E6%9C%BA%E5%BC%80%E6%BA%90.docx) · [Forum post](https://bbs.robomaster.com/wiki/4571/9409) · NewMaker, Taiyuan University of Science and Technology · 2023

## Key points

- Software correction from 2025: the screenshots use DJI Assistant 2, which is the wrong program for the N3/A3 and causes failed parameter writes and unstable connections. Use DJI Assistant 2 For Autopilot instead.
- The N3 flew the regional in attitude mode only, where drifting with the wind is normal. A borrowed Guidance visual positioning unit gave near hands-off hover at the national finals.
- Interference fix: the team wrapped the N3's IMU and compass in foil and wired the foil to the negative side of the power distribution board. Another team that tried it reported no more sudden spinning near the outpost.
- Power bandwidth decided whether it flew: at 80 the first flight swung badly and crashed, at 70 it was steady. Setup was T-MOTOR P80III 120KV motors, 80 A ESCs and 30-inch folding props. The author calls this oversized and suggests the Hobbywing X6 set.
- Settings used: SBUS remote, 12S non-DJI battery, 3.6 V per cell low alarm, 20 m height and 15 m distance limits, hover on signal loss. The mode switch is set to A/P/A so either end returns to attitude mode in an emergency.
- Guidance runs on 24 V only; 48 V or reversed polarity destroys it, and DJI no longer repairs it. Older N3 units can be downgraded to firmware V1.7.1.5 to support it. Newer N3 or A3 units need custom firmware from the organizers; flashing old firmware on a newer N3 yourself causes a barometer error.
- Only one Guidance vision module is needed, on port 5. It sits at the lowest point, clear of the airframe's own parts, and is offset to the left to see field markings. A carbon tube brace between the landing gear legs stops it shaking.
- A one-piece propeller guard won on weight: a bit over 1 kg in total, against about 500 g for each separate guard. It is also stiffer. A snapped tube was fixed with carbon sleeves inside and outside plus epoxy.
- Long guard tubes fixed only at the ends bow inward when the net is tightened. Fiberglass strips, aluminum standoffs and a brace near the prop tip were added to keep the net off the blades at inspection.
- Admitted flaw: a through hole near the end of the arm tube concentrated stress, and one carbon arm broke in the first crash. Move that hole away from the tube end if you reuse the clamp.
- Weight savings: the battery holder is built into the center plate, a battery side forms part of the octagonal magazine wall, and wires that never need unplugging are soldered. A quick-release panel under the magazine clears jams.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
