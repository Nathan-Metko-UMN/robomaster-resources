# Vision Training 7: Computer Vision Basics, Central South University FYT, 2024 season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: learning/vision-courses -->
<!-- about: Beginner lesson on cameras, lenses, exposure, image data and matrix basics for new RoboMaster vision members, with lens and shutter values used in matches. -->

Lesson 7 of the 2024-season vision training by team FYT of Central South University, dated 2023-12-23. It introduces new vision members to cameras, lenses, image data and basic matrix math, limited to what RoboMaster needs. It contains no auto-aim code.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD7-%E8%AE%A1%E7%AE%97%E6%9C%BA%E8%A7%86%E8%A7%89.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 23 pages · FYT, Central South University · 2024

## Key points

- Lens choice: 6, 8 and 12 mm are the common focal lengths in matches. Infantry normally get a wide-angle or 6 mm lens for close combat; infantry that shoot the power rune get 8 or 12 mm for a better image at long range.
- Field of view depends on both focal length and sensor size. Industrial camera sensors are far smaller than photo camera sensors, so the same view needs a much shorter focal length. Lob shots at the outpost call for a narrow view that enlarges the armor plate.
- Exposure time is usually set between 500 and 3000 us. Longer exposure brightens the image, but motion blur then deforms the armor plate light bars.
- Exposure also caps frame rate: at 5000 us the camera must run below 200 fps.
- Opening the aperture (smaller f-number) lets in more light but reduces depth of field, so the range of distances in focus shrinks. The two must be balanced.
- Gain brightens short-exposure images but also amplifies noise.
- Higher resolution keeps more detail but lowers frame rate and slows processing. On the same sensor size it also darkens the image, because each pixel is smaller and collects less light.
- Hardware triggering gives fixed frame intervals and helps align images with the control timeline. Delays from vision, data transfer, control, actuation and projectile flight add up, so prediction needs fast code and a known delay.
- Lens distortion must be removed by calibration with a target board before real positions can be recovered. This lesson only introduces the idea and leaves the procedure for later.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Classical computer vision compared with deep learning |
| 3-7 | Vision tasks and their uses in RoboMaster |
| 7-10 | Pinhole and lens imaging |
| 11 | CCD and CMOS sensors |
| 12-13 | Focal length, field of view, lens choice per robot |
| 14 | Distortion and shutter speed |
| 15-16 | Aperture, depth of field, gain |
| 17-18 | Resolution, frame rate, hardware trigger, white balance |
| 18 | Stereo and depth cameras |
| 19-21 | Pixels, bit depth, channels, color spaces |
| 21-23 | Matrix basics and block matrices |
| 23 | Homework: install the camera driver |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
