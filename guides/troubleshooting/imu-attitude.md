# IMU and attitude: common problems

This page covers IMU drift, heating, calibration, mounting and sensor fusion on RoboMaster boards. First check: is the board rigidly fixed, level and completely still while the gyro calibrates at power-on?

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Yaw drift and heating](#yaw-drift-and-heating) · [Calibration](#calibration) · [Mounting and axes](#mounting-and-axes) · [Sensor fusion](#sensor-fusion) · [Magnetometer](#magnetometer) · [Wrong or frozen readings](#wrong-or-frozen-readings)

## Yaw drift and heating

**Yaw drifts or the robot slowly spins at rest, and a real 90 degree turn does not read 90 degrees.**  
Keep the board level and still at power-on, average the gyro output and subtract it as the zero offset. Repeat whenever the robot is stationary. Then hold the IMU at a constant temperature. Some drift always remains, because the accelerometer corrects roll and pitch but not yaw. The official type A board example drifts like this on good boards too. <sub>tested, staff; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/9148), [2](https://bbs.robomaster.com/article/8985), [3](https://bbs.robomaster.com/article/6139), [4](https://bbs.robomaster.com/article/5767)</sub>

**Does the IMU need heating, and how do I control it?**  
Yes. A DJI engineer said closed-loop temperature control is necessary. Drive the heating resistor next to the IMU with PWM (duty cycle sets the heat) and run a PID loop that holds a constant temperature above ambient. This reduces temperature drift but does not remove it. One user of a 2015 MPU6050 gimbal board reported little effect there. <sub>staff; 2015 to 2020 · threads [1](https://bbs.robomaster.com/article/6909), [2](https://bbs.robomaster.com/article/4773), [3](https://bbs.robomaster.com/article/380)</sub>

**The gimbal still creeps to one side after offset removal and heating. What next?**  
Log motor commands, motor feedback and gyro values to see which one moves. Change the control loop so that drift cannot move the gimbal without a command, for example stop following the gyro after a period with no remote input. Tuning kp and ki of the AHRS filter may also help. Last option: a separate lower-drift gyro. Allow time for bring-up; one team ran out. <sub>staff; 2018 to 2019 · threads [1](https://bbs.robomaster.com/article/5767), [2](https://bbs.robomaster.com/article/4773)</sub>

## Calibration

**Must the gyro be calibrated at every power-up, or can a stored offset be reused?**  
You can reuse a stored offset. The official code saves the zero offset to flash, and you can rely on that value and skip calibration at startup. Calibrating at each start gives better stability after power-up, so do it when the robot can sit still. <sub>staff; 2018 to 2020 · threads [1](https://bbs.robomaster.com/article/6909), [2](https://bbs.robomaster.com/article/4773)</sub>

**Pitch fluctuates when the robot spins flat about its Z axis, and more at higher speed.**  
Suspect poor calibration. Run the board's calibration mode, which calibrates the whole gyro and not only the pitch axis. After power-on, wait a while before you move the gimbal. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6090)</sub>

## Mounting and axes

**The gimbal swings or spins wildly right after power-on.**  
Keep hands clear on first power-up: one team started with the control board loose, the gimbal swung wildly and injured a member's hand. Fix the IMU board rigidly to the gimbal before power-on. Then check which IMU axis matches gimbal yaw and pitch. The type C board user manual shows the IMU location and axis directions; set the board orientation or the axis mapping in code to match. <sub>2017 to 2020 · threads [1](https://bbs.robomaster.com/article/7681), [2](https://bbs.robomaster.com/article/4691), [3](https://bbs.robomaster.com/article/3309)</sub>

**Where should the IMU board sit, and why use an IMU if the gimbal motors have encoders?**  
Bolt it rigidly to the gimbal, always in the same place. A loose board gives wrong readings and an unstable gimbal. Encoders only give the angle relative to the chassis; the gyro lets you hold aim relative to the ground while the chassis turns. If you use the raw gyro reading as yaw rate, correct it with the pitch angle. <sub>2017 to 2018 · threads [1](https://bbs.robomaster.com/article/4244), [2](https://bbs.robomaster.com/article/3309)</sub>

**What are the linearity value and the matrix in the official gyro example, and how do I check axis signs?**  
The linearity value is the scale factor between measured and true values. The matrix corrects for board mounting; there are 24 possible orientations, each with its own matrix. To check axes, use the accelerometer frame from the datasheet as reference, rotate the board about one axis at constant speed, see which gyro channel changes, and invert its sign if needed. <sub>2015 to 2021 · threads [1](https://bbs.robomaster.com/article/8594), [2](https://bbs.robomaster.com/article/133)</sub>

## Sensor fusion

**Mahony attitude on the type C board (BMI088) drifts at rest and gives wrong angles after moving.**  
Make the real update rate equal sampleFreq (1000.0f). Do not run the filter in a free-running while(1). Set TIM1 to 1000 Hz, put the IMU read and MahonyAHRSupdateIMU in HAL_TIM_PeriodElapsedCallback() and start it with HAL_TIM_Base_Start_IT(&htim1). The official example runs it in a task. This made one user's data roughly correct, but still not as good as the official code. <sub>tested; 2022 · thread [1](https://bbs.robomaster.com/article/8937)</sub>

**Which IMU, filter and update rate are enough for gimbal attitude?**  
Most balancing infantry teams that answered use the BMI088, usually the one on the type C board. A complementary filter on gyro and accelerometer is enough for one team; a Kalman filter also works. The official MPU6500 code reads at 1 kHz. MPU6050/MPU9250 DMP output stops at 200 Hz: one reply called that enough, but another team suspected wrong DMP yaw at high angular rate. <sub>tested; 2018 to 2023 · threads [1](https://bbs.robomaster.com/article/9299), [2](https://bbs.robomaster.com/article/5287), [3](https://bbs.robomaster.com/article/4802), [4](https://bbs.robomaster.com/article/4301)</sub>

**How do I design a low-pass filter for noisy gyro data and run it on an STM32?**  
Run fdatool in MATLAB. Example: Chebyshev Type II low-pass, minimum order, Fs 1000 Hz, Fpass 50 Hz, Fstop 60 Hz, which gives order 17. Choose Edit > Convert to Single Section, then Targets > Generate C Header. Run the filter at a fixed rate equal to Fs, in a timer interrupt, the data-receive interrupt or an RTOS task with a stable period. <sub>2019 · thread [1](https://bbs.robomaster.com/article/4064)</sub>

## Magnetometer

**Should I fuse the magnetometer (IST8310) to fix yaw? Angles jump when I add it.**  
Leave it out by default. It only corrects yaw, and magnetic interference from nearby objects or robot parts makes it inaccurate. Replies say most teams hardly use it; a calibrated gyro and accelerometer can give good attitude. A 2016 reply suggests fusing it against drift. If you try it, calibrate it (uncalibrated Z does not just change sign when the board is flipped) and test it on a real field. <sub>2016 to 2022 · threads [1](https://bbs.robomaster.com/article/9150), [2](https://bbs.robomaster.com/article/6589), [3](https://bbs.robomaster.com/article/4802), [4](https://bbs.robomaster.com/article/4784)</sub>

**The IST8310 behind an MPU6500 (type A or 2017 STM32F427 board) returns no data or a wrong ID.**  
Drive the magnetometer RST (RSTN) pin high first, then set up the MPU6500 I2C master, which reads the IST8310 for you. The ID should be 0x10. If it is still wrong, check your microsecond and millisecond delay functions. One user on an older MPU6500 board got data only after writing 0x00 to MPU6500_I2C_MST_DELAY_CTRL in MPU_Auto_Read_IST_config(). <sub>tested; 2017 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/4120), [2](https://bbs.robomaster.com/article/4149), [3](https://bbs.robomaster.com/article/3496), [4](https://bbs.robomaster.com/article/3095)</sub>

## Wrong or frozen readings

**Gyro values do not change in the Keil debugger.**  
Turn on periodic window update in the View menu; without it the watched values stay frozen. Then check that the pins configured in the code match your board. These checks were suggested for a new type A board; nobody confirmed that either one fixed it. <sub>2020 · thread [1](https://bbs.robomaster.com/article/6915)</sub>

**The accelerometer shows gravity as about 2 m/s2, but angle and angular rate look right (MPU6500).**  
Match the scale factor to the accelerometer range. The range can be 2, 4, 8 or 16 g and is set by a macro in the driver's header file. In this case a raw value a little over 1000 was divided by 4096, which gave about 0.2 g. Use the sensitivity that belongs to the range you set. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5809)</sub>

**The gimbal nods or the gyro misbehaves only at some battery levels.**  
Suspect the power supply of the sensor board. One team's gimbal nodded with a full battery and worked with a half-empty one; the cause was a faulty batch of self-made gyro boards that failed at the higher voltage. Test custom boards at full battery voltage before a match. <sub>tested; 2019 · thread [1](https://bbs.robomaster.com/article/6105)</sub>
