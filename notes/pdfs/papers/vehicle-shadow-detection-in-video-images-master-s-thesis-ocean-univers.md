# Vehicle Shadow Detection in Video Images: Master's Thesis, Ocean University of China, 2007

<!-- source: https://bbs.robomaster.com/article/1710 -->
<!-- section: papers/vision -->
<!-- about: 2007 Chinese master's thesis on removing vehicle shadows from fixed-camera video with background subtraction and an HSV brightness test; general vision reading, not RoboMaster-specific. -->

A 2007 computer science master's thesis from Ocean University of China on removing car shadows from fixed-camera video of driving tests. It is not a RoboMaster document; it was shared on the forum as vision reading. The methods are classical and predate deep learning.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/18/165627mrs5fh1tk9er5oos.attach/%E5%9F%BA%E4%BA%8E%E8%A7%86%E9%A2%91%E5%9B%BE%E5%83%8F%E7%9A%84%E8%BD%A6%E8%BE%86%E9%98%B4%E5%BD%B1%E6%A3%80%E6%B5%8B%E6%96%B9%E6%B3%95%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1710) · 58 pages

## Key points

- Problem: background subtraction keeps the shadow attached to the car, because the shadow moves with it and differs from the background. This distorts the outline and spoils later steps such as finding the wheels.
- Pipeline: update the background, subtract it, binarize, remove noise, box the area where shadow is likely, then test only the pixels in that box for shadow in HSV color space.
- Background model: average about 100 frames, then update only inside the moving region. Pixels close to the old background are taken from the new frame; the rest keep their old value. This image is blended in with a weight of 0.1, which the author found best by experiment.
- The binarization threshold is set automatically by fitting three Gaussian curves to the histogram of the color difference image. The author chose this over a histogram-peak method that can erode object edges.
- Noise removal uses labels: large white background is 1, black objects are 2, and white specks inside objects are 4. Changing every 4 to 2 fills the holes. The author says filtering and morphology often leave such specks.
- Shadow test: divide a pixel's V (brightness) by the background's V. A ratio between about 0.2 and 0.7 means shadow. These limits were set by experience for one time of day and need retuning for other light.
- The original HSV method also checks hue and saturation. The author dropped both checks after tests showed little benefit for the extra computation, and reports that hue even made results worse.
- The likely shadow box comes from a simple model of shadow direction by time of day. Shadow under the car is ignored on purpose, since it hardly affects locating the vehicle.
- Tests used 352 x 288 video on a 1.7 GHz Pentium 4 with 256 MB of memory. Shadow results are shown as pictures of three frames only, with no accuracy rate or frame time, so the speed and accuracy claims are not backed by numbers.
- Limits for RoboMaster: the method assumes a static camera, a flat background and strong light. That could suit a fixed camera such as a radar station, but not a camera on a moving gimbal. The author suggests adding edge detection.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | English abstract |
| 11-14 | Motion detection: frame difference, background subtraction, optical flow |
| 15-18 | Background update methods, including Gaussian mixture |
| 18-22 | The author's background update and automatic threshold |
| 22-23 | Label-based noise removal |
| 24-26 | Physics of shadows |
| 26-31 | Color spaces and RGB to HSV conversion |
| 31-40 | Survey of shadow detection methods |
| 41-43 | HSV shadow detection theory |
| 44-46 | Flowchart, likely shadow box and simplified shadow test |
| 47-49 | Test setup and result images |
| 51 | Conclusions and limits |
| 52-55 | References, many in English |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
