# Vision software: common problems

This page covers armor plate and power rune vision, model training, onboard computers and the link to the control board. First check exposure and whether the detected rectangle is steady: many aiming faults start there.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Armor plate detection](#armor-plate-detection) · [Detection training](#detection-training) · [Aiming and prediction](#aiming-and-prediction) · [Control board link](#control-board-link) · [Onboard computer](#onboard-computer) · [Power rune](#power-rune) · [Radar and engineer vision](#radar-and-engineer-vision) · [Code, setup and test gear](#code-setup-and-test-gear)

## Armor plate detection

**A light bar splits into two pieces or has a hole after color channel subtraction.**  
Lower the exposure and close the aperture a little. The middle of the bar is overexposed and nearly white, so subtraction removes it. Raising the threshold can also keep the white area inside the bar. A hole is harmless if the bar stays in one piece: detect only the outermost contour. A camera with high dynamic range (about 60-70 dB was suggested) also helps. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/9021)</sub>

**Light bars are paired into false armor plates, or tighter limits lose distant plates.**  
Keep the geometric limits loose enough for distant plates, then reject false pairs in a second pass. Score light bar angle, height difference and aspect ratio, then classify the number: crop between the bars, apply a perspective transform and use an SVM. One user reported about 98% accuracy, and replies say the SVM adds very little time. Also check exposure and focus. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8570), [2](https://bbs.robomaster.com/article/7731), [3](https://bbs.robomaster.com/article/7625), [4](https://bbs.robomaster.com/article/6352)</sub>

**Detection works in the lab but fails under the lighting at the venue.**  
Do not tune for one brightness. Keep exposure and thresholds adjustable and do the final tuning on the actual field: staff warned that lighting at regionals is not strictly controlled. Use an adaptive threshold, or run the light bar search with several binarization thresholds on the same frame and remove duplicate bars before pairing. <sub>staff; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/5707), [2](https://bbs.robomaster.com/article/6367), [3](https://bbs.robomaster.com/article/6101), [4](https://bbs.robomaster.com/article/3351)</sub>

**Should we use a neural network or classical OpenCV for armor plates?**  
A 2024 reply advises going straight to a neural network, because classical vision did poorly in that year's event conditions. A GPU is not essential: one team reported over 100 FPS on an Intel i5 with OpenVINO in 2020, detecting armor color but not numbers. Classical detection is fast (about 300 fps on an i5 in one 2019 report), but that team's detection rate was only a little over 90%. <sub>2019 to 2024 · threads [1](https://bbs.robomaster.com/article/4995), [2](https://bbs.robomaster.com/article/7325), [3](https://bbs.robomaster.com/article/6179)</sub>

**What are the steps of a classical armor plate detector, and is HSV or RGB better?**  
Lower the exposure, threshold the light bar color, find contours, drop small ones, fit a rectangle or ellipse, keep long narrow shapes, then pair bars by angle and aspect ratio. HSV is easier to tune. RGB channel subtraction is faster on a weak computer or at high resolution. Skip contours with fewer than 5 points before ellipse fitting, or OpenCV throws an error. <sub>tested; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/5873), [2](https://bbs.robomaster.com/article/5933), [3](https://bbs.robomaster.com/article/5831), [4](https://bbs.robomaster.com/article/5274)</sub>

**The detection program runs at a low frame rate. What should we change first?**  
Build in release mode and profile. Then search only a small region around the plate's last position, and run capture and processing in separate threads. Do not call join() right after creating a std::thread: it blocks, so nothing runs in parallel. Most replies prefer C++, but Python is not much slower while the heavy work stays inside OpenCV and NumPy. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/7622), [2](https://bbs.robomaster.com/article/7595), [3](https://bbs.robomaster.com/article/6051), [4](https://bbs.robomaster.com/article/6111)</sub>

**Passing camera images between ROS nodes takes longer than the detection itself.**  
Use ROS2 composition to run all nodes in one process, which lowers communication delay. Uncompressed cv_bridge conversion is basically a memory copy, so the message transport is probably the larger cost. Some ROS2 DDS implementations also support shared memory transport, so you need not write your own. <sub>2022 · thread [1](https://bbs.robomaster.com/article/8724)</sub>

## Detection training

**How do we train a reliable armor plate network?**  
Let YOLO fully converge, avoid a very large batch size, use augmentation and negative samples, then collect failure cases and retrain on them. If keypoints are unstable, check the dataset first, then the loss function, then the weights between task losses. Add parameters only after that. This is the advice of Shenzhen University's RobotPilots (2025). <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/54091)</sub>

**Are there ready-made armor plate models, and which input size should we use?**  
Search GitHub for RobotDetectionModel (Shenzhen University; version 0526 is faster and more accurate than 0708) and AT_NN_Detector (2026, YOLO26n-Pose ONNX in 640x640 and 576x768, plus an AX650 version). For a 1440x1080 camera use 576x768 (height x width): it has the same 4:3 ratio, so no padding is wasted. The 2026 team reports about 200 FPS on an Orin NX Super. <sub>tested; 2025 to 2026 · threads [1](https://bbs.robomaster.com/article/1886180), [2](https://bbs.robomaster.com/article/54091)</sub>

**Training on the DJI ROCO (2019) dataset crashes or gives odd boxes.**  
Clean the files first. Some XML boxes lie outside the image (for example ymin -3.71), so clip or drop them. Some file names contain spaces, which break the darknet label script. Armor objects have no 'difficulty' field, so remove that lookup from voc_label.py. If the archive will not unpack on Windows, use 7-Zip, WinRAR or unzip inside WSL. <sub>tested; 2019 to 2020 · threads [1](https://bbs.robomaster.com/article/7078), [2](https://bbs.robomaster.com/article/6793), [3](https://bbs.robomaster.com/article/6751)</sub>

**What footage should we record for our own dataset, and how do we label the four corners?**  
Record red and blue, small and large plates, at 20 to 500 cm, from all sides, with fast motion, blur, partial occlusion, changing light and three exposures (EV -3, 0, +3). Film at 60 fps and drop frames later. For corners, a Shanghai Jiao Tong University member shared a Qt5 labeling tool as an AppImage for Ubuntu 18 and later; LabelRoboMaster is another. <sub>2016 to 2022 · threads [1](https://bbs.robomaster.com/article/8587), [2](https://bbs.robomaster.com/article/8234), [3](https://bbs.robomaster.com/article/2395)</sub>

## Aiming and prediction

**Auto-aim yaw and pitch jump although camera and target are still.**  
Draw the detected plate rectangle. If it jumps, fix the detection. If it is steady but the target position (x, y, z) still jumps, recalibrate the camera. Smooth what remains with a Kalman filter. <sub>2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8906), [2](https://bbs.robomaster.com/article/5313)</sub>

**The solvePnP distance to the armor plate is wrong.**  
Recalibrate with a proper board: fill the view first, then move back in many poses, but not too far, with good light and no glare. Check that 2D and 3D points are in the same order. For the rest, scale by the average ratio of real to computed distance; one user found this less robust at long range. Errors grow with distance: reports range from 100 mm at 10 m to jumps beyond about 4.5 m. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/5313), [2](https://bbs.robomaster.com/article/5941), [3](https://bbs.robomaster.com/article/5933)</sub>

**Shots group tightly but always land beside the plate center.**  
Check that the template or label crop is centered on the plate and that the reference laser is aligned. Then correct the camera-to-barrel offset on the vision side: measure it, apply a coordinate transform, and tune pitch and yaw compensation at several distances. If embedded control adds a pitch offset while vision keeps centering the plate, the barrel shakes. <sub>tested; 2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7439), [2](https://bbs.robomaster.com/article/6117), [3](https://bbs.robomaster.com/article/4440)</sub>

**Shots land behind a moving target. How do we add prediction?**  
Feeding, firing and flight add about 100 ms or more, so you must lead the target. Most replies use a Kalman filter with a high-frame-rate camera. The time step in the state transition matrix sets the look-ahead: for 10 frames, multiply the frame interval by 10. A simpler way: get angular speed w and acceleration a from the absolute target yaw and lead by w*t + 0.5*a*t^2. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8760), [2](https://bbs.robomaster.com/article/8600), [3](https://bbs.robomaster.com/article/7044), [4](https://bbs.robomaster.com/article/6225)</sub>

**How do we detect and hit a spinning robot, or one whose plate is turned away?**  
Use whole-robot state estimation: an extended Kalman filter tracks the visible plates and works out where the hidden ones are. Tongji's sp_vision_25 is an open example. To detect spinning simply, count plate switches that follow each other within a time limit and trigger at, for example, 5. Do not chase a plate at a steep angle; target the one that faces you more. <sub>2019 to 2025 · threads [1](https://bbs.robomaster.com/article/1296780), [2](https://bbs.robomaster.com/article/803315), [3](https://bbs.robomaster.com/article/8899), [4](https://bbs.robomaster.com/article/8502)</sub>

**Should we use a fitted trajectory curve or a ballistic solver for projectile drop?**  
Teams disagree, so test at your real ranges and angles. One team found a solver better than its curve fit; another saw its solver fail at high pitch and long range on hero and infantry. For a fit, film shots side-on with a tape measure for scale, fit y = ax^2 + bx + c at several pitch angles, then fit a, b and c against pitch. The result holds only for the tested muzzle speed. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/8987)</sub>

## Control board link

**How do we connect the onboard computer to the STM32 control board?**  
Use serial (UART). A USB-to-TTL adapter on the computer connects to the board's UART. RoboMaster staff called plain serial enough and also suggested trying a USB-to-CAN adapter. Run the vision on the onboard computer and send only results to the STM32, which is too slow for image processing. <sub>staff; 2015 to 2019 · threads [1](https://bbs.robomaster.com/article/5730), [2](https://bbs.robomaster.com/article/6547), [3](https://bbs.robomaster.com/article/4106), [4](https://bbs.robomaster.com/article/1630)</sub>

**What data should vision and the control board exchange?**  
Board to vision: frame timestamp, gimbal yaw and pitch, muzzle speed. Vision to board: the same timestamp, target absolute angle, angular velocity, angular acceleration and flight time. The board predicts over current time - returned timestamp + flight time. A millisecond counter is enough, since only relative time matters. Check byte order, signs, rounding and struct alignment. <sub>2022 to 2024 · threads [1](https://bbs.robomaster.com/article/9665), [2](https://bbs.robomaster.com/article/8998)</sub>

**Should vision send a pixel error or an angle?**  
Both work, but feedforward must match the control type. With incremental control, send the offset from the image center and add feedforward as an increment. With angle control, run solvePnP and use arctan(x/z) for yaw and arctan(y/z) for pitch. Usually embedded control converts the angle; one hero team instead sent encoder values and system time to the computer and did conversion and prediction there. <sub>2019 to 2021 · threads [1](https://bbs.robomaster.com/article/5313), [2](https://bbs.robomaster.com/article/6389), [3](https://bbs.robomaster.com/article/5377)</sub>

**The gimbal shakes or moves in steps when it follows vision targets.**  
Vision targets arrive as step inputs, unlike stick or mouse input, so process them before the gimbal loop, for example with a ramp. Define what the controller does between vision frames, such as keeping the gimbal's angular velocity close to the target's. Raise the vision rate too: with pure vision feedback, a faster gimbal loop gains nothing. <sub>2020 to 2022 · threads [1](https://bbs.robomaster.com/article/8998), [2](https://bbs.robomaster.com/article/6909)</sub>

**The serial link between computer and control board sends or receives wrong bytes.**  
Test the onboard computer alone. Connect its UART to a laptop through a USB-to-TTL adapter and watch the data in a serial terminal. If the bytes are already wrong there, the fault is on the computer side: compare your port setup with a known working serial example. If a simple read returns one byte at a time, use a receive thread with a buffer. <sub>2016 · threads [1](https://bbs.robomaster.com/article/2464), [2](https://bbs.robomaster.com/article/2231)</sub>

## Onboard computer

**Which onboard computer should a new team buy?**  
An Intel NUC or similar mini PC is the most common answer; for about 1500 yuan, a NUC11 with an i5 was judged good enough (2025). For a Jetson, first check that your camera has a driver for it. Replies call a Raspberry Pi too weak or marginal for match vision, though those reports are from 2015-2020. Avoid a stripped laptop: it is awkward to mount and its battery is strictly not allowed. <sub>2015 to 2025 · threads [1](https://bbs.robomaster.com/article/714457), [2](https://bbs.robomaster.com/article/7978), [3](https://bbs.robomaster.com/article/7218), [4](https://bbs.robomaster.com/article/6110)</sub>

**The onboard computer restarts or vision drops out after a jump, landing or hard vibration.**  
Check the supply first: a slow power module may not ride through short voltage dips even if rated 9-36 V. A four-switch buck-boost copes better than a buck, though one team found a buck good enough. Then check the wiring and replace the DC barrel plug with an XT30. Also check the slip ring: one team's dropouts stopped after they mounted it flexibly instead of rigidly. <sub>tested; 2021 to 2025 · threads [1](https://bbs.robomaster.com/article/761350), [2](https://bbs.robomaster.com/article/8454)</sub>

**Is there something smaller and cheaper than a Jetson NX or NUC?**  
A 2026 team open-sourced an AX650 carrier board (18 TOPS INT8): about 60 g, 9-48 V through XT30 or USB PD, with USB 3.2, MIPI CSI and a serial port matching the type C board. They report over 300 FPS recognition and about 1600 yuan per set before memory prices rose. The produced version has some design flaws, and the revised files had not been built or tested. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1883967)</sub>

**The vision program does not start at boot, or starts but cannot open the serial port or camera.**  
Add the program to Ubuntu's Startup Applications, or call your shell script from /etc/rc.local with its full path and without sudo, since rc.local runs as root. Set the permissions for the serial port and other devices beforehand; otherwise the program starts but cannot open them. Check after a reboot: on one Manifold neither method worked for jetson_clocks.sh, though running it by hand did. <sub>2019 · threads [1](https://bbs.robomaster.com/article/6775), [2](https://bbs.robomaster.com/article/5627)</sub>

**The camera reports "device or resource busy", or the program crashes at random during capture.**  
For the busy error, set the resolution before starting the stream, or close the device first, and make sure no other program holds the camera. For random crashes, check each frame before processing and skip empty ones: if (src.empty()) continue; <sub>2019 · thread [1](https://bbs.robomaster.com/article/5777)</sub>

**How do we put an old DJI Manifold 2-G into recovery mode and set it up again?**  
For the Manifold 2-G (2019-2021 era): connect the expansion unit, then the Micro-B USB 3.0 port to an Ubuntu host, then power. While the DJI logo shows, hold RCV, then also RST, and release both after 2 s. If lsusb on the host lists an NVIDIA device, recovery mode is active; if not, check the cables and repeat. A new unit needs no flashing. Mount the 128 GB drive in Ubuntu before use. <sub>2021; older gear · threads [1](https://bbs.robomaster.com/article/7996), [2](https://bbs.robomaster.com/article/7950)</sub>

## Power rune

**Is there current open-source power rune code we can run without a robot?**  
Yes: github.com/SZURPVision/RP-26Rune (2026) covers detection, 3D pose, prediction, trajectory and fire control. It was verified on Ubuntu 22.04 with CMake 3.22+ and C++20 and needs OpenCV, OpenVINO 2024+, Eigen3, Sophus, Ceres, Boost and glog. Run ./run_demo.sh for the included video and simulated control data; add --headless without a desktop. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1942229)</sub>

**Which exposure and detection method work for the power rune?**  
Teams differ. RobotPilots (2026) use the widest aperture and exposure 2500, with no unit given, so check your camera driver. One 2024 team prefers classical vision: 5 ms exposure, 12 mm lens, crop, subtract channels, threshold. It found hand-labeled key points imprecise and measured 20-30 ms inference on a NUC. If the rune's colors change, usually only the preprocessing needs new values. <sub>2019 to 2026 · threads [1](https://bbs.robomaster.com/article/1942229), [2](https://bbs.robomaster.com/article/371982), [3](https://bbs.robomaster.com/article/6232)</sub>

**The power rune center (R mark) is small and often misdetected.**  
Do not search the whole image. Detect the fan blade first, since its features are much stronger, then look for the center only in a small region at its known position relative to the blade. Another way is to fit a circle to several target positions and take its center. Prediction needs this center. <sub>2019 · threads [1](https://bbs.robomaster.com/article/6367), [2](https://bbs.robomaster.com/article/5640)</sub>

**How do we predict the small and large power rune?**  
Small rune: use a fixed angular speed. Large rune: take the angle of the line from center to target in each frame and divide the change by the frame time. Then fit the motion with the strongest peak of a Fourier spectrum, or use an extended Kalman or particle filter. Check the real frame rate of practice videos: one 60 FPS clip was made from 30 FPS footage, so neighboring frames were identical. <sub>2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8597), [2](https://bbs.robomaster.com/article/7803), [3](https://bbs.robomaster.com/article/7845)</sub>

**How do we build a practice power rune, and what does it cost?**  
Reported costs: about 600 RMB without frame and motor (2022, simple light effects), about 1000 yuan (2022), and about 6,000 RMB for Southeast University's powerrune24 on GitHub, which includes the 2025 light effects. Make the blades replaceable, since the design changes. An M3508's own gearbox is not quite enough reduction: add a timing belt stage. <sub>tested; 2022 to 2024 · threads [1](https://bbs.robomaster.com/article/21094), [2](https://bbs.robomaster.com/article/9260), [3](https://bbs.robomaster.com/article/9100)</sub>

**Our practice rune flickers in the camera image or misses projectile hits.**  
Run the LED PWM at about 5 kHz; a team reports no visible flicker at that rate. For hits, use mechanical keyboard switches with keycaps: one hit gives a low level of about 2-3 ms, and blue switches worked well. If load cells with HX711 miss hits, the plate is probably absorbing the energy, so change how it is mounted over the sensor or add a push-button switch. <sub>tested; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/9100), [2](https://bbs.robomaster.com/article/7847)</sub>

## Radar and engineer vision

**Can a radar station work with one camera, or do we need a LiDAR or distance measurement?**  
One camera and a laptop can be enough: HKUST averaged 1618.3 s of vulnerability time per match in the RM2025 repechage. It casts rays onto a 3D field model, which handles uneven ground. The minimap needs a field position, not a distance. Code: github.com/hkustenterprize/RM2025-Radar-Algorithm. For LiDAR plus camera, see rm_radar (Harbin Institute of Technology, 2024). A 2023 stereo attempt gave weak results. <sub>tested; 2023 to 2025 · threads [1](https://bbs.robomaster.com/article/761138), [2](https://bbs.robomaster.com/article/767577), [3](https://bbs.robomaster.com/article/18691), [4](https://bbs.robomaster.com/article/9469)</sub>

**The radar station's anti-drone laser misses when the target distance changes.**  
Make the beam coaxial with the camera. A laser mounted beside it is only on target at the calibrated distance. Put a half-silvered mirror at 45 degrees in front of the camera and adjust the laser's reflecting surface with three screws. Each path loses about 50% of its light; a dichroic mirror loses less but is expensive. Add an opening or absorber for the stray beam. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1883343)</sub>

**How can an engineer robot find the 6DoF pose of the 2026 energy unit?**  
The open project RCIA_Benmao_Vision on GitHub uses a RealSense D435, YOLO detection, SAM segmentation, FoundationPose for the first pose, then model tracking that re-initializes when needed. It needs Ubuntu 22.04, ROS2 Humble, Python 3.10 and an NVIDIA GPU with CUDA. A reader suggested a YOLO segmentation model to produce the mask directly. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1893539)</sub>

## Code, setup and test gear

**Which complete open-source auto-aim project should we start from?**  
Without ROS: github.com/TongjiSuperPower/sp_vision_25 (2025) has camera drivers, board protocol, calibration, detection, whole-robot estimation and fire decisions; about 100 FPS in C++. ROS-based: github.com/CSU-FYT-Vision/FYT2024_vision on x86 with Ubuntu 22. For Jetson: OpenRM-2024 and TJURM-2024 from Tianjin University, with 180 fps reported on a Xavier NX. <sub>2024 to 2025 · threads [1](https://bbs.robomaster.com/article/803315), [2](https://bbs.robomaster.com/article/19374), [3](https://bbs.robomaster.com/article/20426)</sub>

**OpenCV fails to build while downloading files, or xfeatures2d (SIFT/SURF) is missing.**  
Use opencv and opencv_contrib in exactly the same version. If the ippicv download fails, fetch the .tgz yourself and replace the web address in opencv/3rdparty/ippicv/ippicv.cmake with file:// plus your local folder. If xfeatures2d reports patented algorithms, turn on OPENCV_ENABLE_NONFREE in CMake and rebuild with contrib. <sub>tested; 2015 to 2020 · threads [1](https://bbs.robomaster.com/article/7007), [2](https://bbs.robomaster.com/article/5463), [3](https://bbs.robomaster.com/article/1170)</sub>

**How do we make a handheld armor plate for testing auto-aim when robots may not shoot?**  
Build HKUST's design (github.com/hkustenterprize/RM2025-Portable-Armor): 3528 red/blue LEDs, white PETG cover, black PETG body, brightness close to the official plate. Do not shoot at it. Fix the USB-C socket and switch with UV glue. For the sticker, ask a print shop for 50# synthetic paper, removable adhesive, single-color print and matte lamination. <sub>staff; 2024 to 2025 · threads [1](https://bbs.robomaster.com/article/765552), [2](https://bbs.robomaster.com/article/9590), [3](https://bbs.robomaster.com/article/9591)</sub>
