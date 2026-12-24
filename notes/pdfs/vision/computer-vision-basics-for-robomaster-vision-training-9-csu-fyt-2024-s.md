# Computer Vision Basics for RoboMaster, Vision Training 9 (CSU FYT, 2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Beginner lesson from Central South University's FYT team on camera settings, lens choice, coordinate transforms, calibration and PnP for RoboMaster vision. -->

Lesson 9 of the 2024-season vision group training by team FYT of Central South University, dated December 2023. It teaches new members how cameras form images, how coordinate frames chain together, and how calibration and PnP work.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD9-%E8%AE%A1%E7%AE%97%E6%9C%BA%E8%A7%86%E8%A7%892.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 44 pages · FYT, Central South University · 2024

## Key points

- Lens choice: 6 mm, 8 mm and 12 mm are the common focal lengths in matches. Infantry usually carry a wide or 6 mm lens for close fights; infantry that shoot the power rune use 8 or 12 mm for a better distant image.
- Field of view depends on both focal length and sensor size. Industrial cameras have much smaller sensors than photo cameras, so they need much shorter focal lengths for the same view.
- Exposure: the team typically runs 500 to 3000 us. Longer exposure gives a brighter image, but motion blur then deforms the light bars. Exposure also caps frame rate: at 5000 us the camera stays below 200 fps.
- Other brightness controls have costs: a wider aperture reduces depth of field, more gain amplifies noise, and higher resolution on the same sensor size gives darker pixels and slower processing.
- Hardware triggering gives evenly spaced frames that can be aligned in time with robot control. The authors treat fast algorithms and a known, fixed delay as the basis for target prediction.
- The authors call optical center error the most important calibration parameter for hitting targets. The offset from the image center can reach about 30 pixels.
- Calibration check: the notes accept a reprojection error below 0.1. To improve it, add more images, shoot the board from more angles, or raise the order of the distortion model. They state the unit as mm; check this against your tool.
- PnP: P3P uses three known points and gives up to four solutions, so a fourth point picks the right one. DLT needs at least six points and suits cases where camera parameters are unknown.
- Known PnP weakness: the rotation estimate jumps near 0 degrees and is very inaccurate at long range, where the plate covers few pixels. The team warns against using it directly as the armor plate tilt angle.
- The coordinate section builds the full chain from world to camera to image to pixel frame with homogeneous matrices, then explains radial and tangential distortion. It ends with gimbal lock and why quaternions avoid it.

## Where to look

| Pages | Topic |
|---|---|
| 1-7 | What computer vision is, classic methods versus deep learning, uses in RoboMaster |
| 7-11 | Pinhole and lens imaging, CCD and CMOS sensors |
| 12-13 | Focal length, field of view, lens choice by robot |
| 14-18 | Distortion, shutter, aperture, gain, resolution, frame rate, stereo and depth cameras |
| 19-21 | Pixels, bit depth, channels, color spaces |
| 21-23 | Matrix basics |
| 24-29 | Homogeneous coordinates, 2D and 3D transforms |
| 30-34 | Camera model and the world-to-pixel chain |
| 35-37 | Distortion types, optical center error, calibration links |
| 37-38 | Reprojection error and how to judge a calibration |
| 38-43 | Back-projection, PnP, P3P geometry and algebra, OpenCV functions |
| 43-44 | PnP weaknesses, Euler angles, quaternions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
