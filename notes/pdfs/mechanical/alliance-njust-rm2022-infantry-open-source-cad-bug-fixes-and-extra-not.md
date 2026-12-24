# Alliance (NJUST) RM2022 infantry open-source CAD: bug fixes and extra notes

<!-- source: https://bbs.robomaster.com/wiki/4571/9351 -->
<!-- section: mechanical/infantry -->
<!-- about: Seven known faults and suggested changes for the Alliance (NJUST) RM2022 open-source infantry CAD, covering battery fit, suspension, rails and bumpers. -->

A 3-page errata sheet from Alliance, Nanjing University of Science and Technology, for its open-source RM2022 infantry mechanical design. It lists known faults and suggested changes. No corrected drawings are supplied, so you must edit the released CAD yourself.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202306/16/171604qiceoirmlriuzmzr.attach/RM2022-%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-Alliance-%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E5%BC%80%E6%BA%90-%E6%AD%A5%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA-Bug%E4%BF%AE%E5%A4%8D%E4%B8%8E%E8%A1%A5%E5%85%85%E8%AF%B4%E6%98%8E.pdf.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/9351) · 3 pages · Alliance, Nanjing University of Science and Technology · 2022

## Key points

- Battery does not seat fully: the clip in the team's battery and holder library assembly was not drawn pushed all the way in, leaving a 2 mm error. Correct the sketches of the related plates yourself.
- Lower shock absorber mount: break out the rod-end (fisheye) joint and use an M5 bolt. The alternative is an M3 bolt 7 to 8 cm long, which the author strongly advises against.
- Chassis side rails: leave out the slot cutouts in the horizontal faces of the aluminum tubes, except those at the center carbon fiber plate. With the slots, the rails are too weak in a side impact.
- Four-bar suspension upper hard stop does not work: a triangular bump under the upper arm should hit a copper sleeve, but the shock absorber bottoms out first. That load bends the machined shock mount.
- Bumpers: use bent aluminum tube instead of plates sandwiching 3D-printed parts. The author rates it lighter, stronger and very good value; the tube bender is named in the main open-source document.
- Gimbal: the author suggests fitting the Shanghai Jiao Tong University gimbal instead, because it has lower inertia.
- Interference: the lock nuts collide with the guide wheel part taken from Shanghai Jiao Tong University's open-source design. Move the holes or cut the machined part.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Battery fit, lower shock absorber bolt, side rail slots |
| 2 | Suspension hard stop, aluminum tube bumpers, gimbal suggestion |
| 3 | Lock nut interference; no corrected drawings supplied |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
