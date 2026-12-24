# Cameras and lenses: common problems

Choosing, mounting, setting up and calibrating cameras for auto-aim and the power rune. If detection fails, check exposure first, then white balance. Most advice dates from 2018-2020.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Exposure and color](#exposure-and-color) · [Motion blur](#motion-blur) · [Choosing a camera and lens](#choosing-a-camera-and-lens) · [Mounting and cables](#mounting-and-cables) · [Calibration and distance](#calibration-and-distance) · [Drivers and software](#drivers-and-software)

## Exposure and color

**Armor light bars look white in the center and light bar detection fails. Why?**  
Lower the exposure moderately, then set the white balance. The usual cause is overexposure, sometimes with wrong white balance. Do not try to remove all the white: an exposure that does so leaves the surroundings almost black. Make the detector tolerate a white core. On a Daheng camera, one user had to turn off the built-in white balance before the image was usable. <sub>2019 to 2020 · threads [1](https://bbs.robomaster.com/article/6732), [2](https://bbs.robomaster.com/article/7165)</sub>

**Should exposure for armor plate detection be automatic or fixed?**  
Fixed. Set it by hand from tests on the actual field. The weak point is a sudden change in lighting. If you use adaptive exposure, set it once from the venue light at the start of the match and then leave it: on one team's camera each change needed a slow camera reset. Recheck the color thresholds after any change, because exposure shifts object colors. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5933)</sub>

## Motion blur

**Auto-aim loses armor plates when the gimbal or target moves fast. What helps?**  
Use a global shutter camera with a fixed, manually set exposure. Most USB webcams have a rolling shutter, which distorts the shape in fast relative motion. A RealSense D435 set up this way still blurred in very fast motion; one user says a better camera solved it. For a neural detector, add many blurred armor plate images to the training data. <sub>2019 · threads [1](https://bbs.robomaster.com/article/6383), [2](https://bbs.robomaster.com/article/6144), [3](https://bbs.robomaster.com/article/6147)</sub>

## Choosing a camera and lens

**Which type of camera should we buy for auto-aim?**  
An area-scan CMOS industrial camera with global shutter, high frame rate, small body and USB 3.0. Teams named Daheng, Hikvision and Dahua (Huaray), for example a Dahua USB3 model of about 1.3 MP with a separate lens. Low budget: a clear UVC camera with a fairly high frame rate can do basic detection if the image processing is good, but one team found industrial cameras more stable. <sub>2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7165), [2](https://bbs.robomaster.com/article/6492), [3](https://bbs.robomaster.com/article/6144), [4](https://bbs.robomaster.com/article/6147)</sub>

**How do we choose the lens and focal length?**  
Work in this order: high frame rate and a large image sensor first, then a lens with as large an aperture as you can find, then the focal length for the task. The power rune is seen from a longer distance than armor plates, so choose a lens to suit that distance. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/6367), [2](https://bbs.robomaster.com/article/4908)</sub>

## Mounting and cables

**USB camera connections come loose on the robot. How do we stop it?**  
Fix the plugs with plenty of hot glue, both at the USB port and where the cable enters the camera. Several teams do this. <sub>tested; 2019 · thread [1](https://bbs.robomaster.com/article/6116)</sub>

**Should the auto-aim camera sit on the barrel (pitch and yaw) or on the yaw-only part of the gimbal?**  
Replies lean towards yaw-only: one less moving axis means less relative motion between camera and target, but the view is usually poorer. On the barrel the camera moves with the aim, but it needs a good global shutter camera or good image processing. Check in CAD and on the robot that the barrel does not block the view, and compensate for the camera offset in software. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5742)</sub>

## Calibration and distance

**Calibration gives fx and fy values that differ by hundreds between runs. Which do we use?**  
Use a proper standard calibration board and repeat the calibration many times. Then take one complete run whose result lies near the median, not the median of each matrix entry. Use the result to undistort the image as well: every lens distorts, and correction matters most with cheap cameras. The OpenCV site has a tutorial on calibration and undistortion. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5640), [2](https://bbs.robomaster.com/article/5240)</sub>

**Single-camera distance to the target is wrong by tens of centimeters. Why?**  
Check how many pixels the target covers, because that limits accuracy. In one power rune setup, an error of one pixel gave about 16 cm of distance error. A higher-resolution camera should in theory reduce this. If the error is several tens of centimeters, look for a separate cause too. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5640)</sub>

**How do we make two cameras capture at the same moment for stereo ranging?**  
Use industrial cameras with an external trigger input and fire both from the same trigger signal. Two separate cameras, or two cameras sharing one USB cable, gave unsynchronized images. Multithreaded capture was suggested but not tested. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6482)</sub>

## Drivers and software

**The galaxy_camera ROS driver for Daheng fails to build: galaxy_camera/CameraConfig.h not found**  
Put the package inside your catkin workspace and build it there. CameraConfig.h is not in the repository: ROS dynamic_reconfigure generates it during the build. When posted in 2020, the driver had been tested only with the MER-139. Source: https://github.com/QiayuanLiao/galaxy_camera <sub>staff; 2020 · thread [1](https://bbs.robomaster.com/article/7341)</sub>
