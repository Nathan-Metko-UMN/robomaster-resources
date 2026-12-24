# System_Identification: gimbal motor identification and PID tuning in MATLAB (team not stated)

<!-- source: https://github.com/Skylark0924/System_Identification -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: MATLAB and Simulink tutorial for identifying a 6623 gimbal motor from a 0 to 10 Hz sweep and tuning its speed and position PID, with sample yaw data and a text guide for pitch. -->

A tutorial with MATLAB scripts, one sweep data set and Simulink models for identifying a gimbal and tuning its PID loops, using a 6623 motor as the example. The yaw workflow has data and a model. The pitch workflow is described only in text. By Skylark0924; robot type is not stated.

[Repository](https://github.com/Skylark0924/System_Identification) · MATLAB · license: not stated · last change 2019-03-12

## What you need

- Gimbal with a 6623 motor, mounted on the robot with its real load
- IMU giving yaw, pitch and yaw rate
- J-Link debugger wired over SWD (used in place of ST-LINK)
- J-Scope for 500 Hz logging
- MATLAB with System Identification Toolbox (version not stated)
- Simulink with PID Tuner
- `sisotool` for the pitch compensator
- Excel (the author used Excel 365) to convert CSV to `.xlsx`
- Your own robot firmware; the author's `RM_frame` is not included

## Build and run

1. Run `sweep_wave_script_txt.m` to write a 0 to 10 Hz sweep, amplitude 1500, sampled at 500 Hz, to a txt file.
2. Feed the sweep to the yaw motor as its current command (`GMY.Intensity`). Keep the real load mounted and make sure the gimbal does not reach a hard stop.
3. In the firmware, multiply current, yaw rate and yaw angle by 1000 and cast to int so J-Scope can read them. Set the debugger port to `SW`, load the `.axf` file in J-Scope and log at 500 Hz.
4. Export to CSV, convert to `.xlsx`, divide the values by 1000 and pick one full sweep. The sample uses `B3083:D15582` of `0126_1502.xlsx`, loaded in `mydata.m`.
5. In the System Identification app, import time domain data, estimate a 4th-order discrete state-space model and drag `ss1` to the workspace. A second model from sweep and yaw rate can be made for `mydataplot.m`.
6. Run `mydataplot.m` to create `input1` (time and yaw rate) and `input2` (time and angle), then open `test5_RegularPID.slx`.
7. Tune the speed loop with `Tune...` and `Update Block`, then the position loop the same way. Copy the gains to the firmware and fine-tune on the robot.
8. Pitch: sweep the target angle with the initial PID active, identify the closed loop Phi, compute G = Phi/(1 - Phi), import G in `sisotool`, design a compensator and write it in C.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Skylark0924/System_Identification/blob/master/readme.md) | Full procedure in Chinese, with theory, yaw and pitch sections |
| [`sweep_wave_script_txt.m`](https://github.com/Skylark0924/System_Identification/blob/master/sweep_wave_script_txt.m) | Generates the sweep signal as a txt file |
| [`0126_1502.xlsx`](https://github.com/Skylark0924/System_Identification/blob/master/0126_1502.xlsx) | Sample yaw log: sweep signal, angular speed and angle |
| [`mydata.m`](https://github.com/Skylark0924/System_Identification/blob/master/mydata.m) | Uses the selected range of the sample log |
| [`mydataplot.m`](https://github.com/Skylark0924/System_Identification/blob/master/mydataplot.m) | Creates the Simulink inputs and is used to compare models with the data |
| [`test5_RegularPID.slx`](https://github.com/Skylark0924/System_Identification/blob/master/test5_RegularPID.slx) | Simulink model with a position loop feeding a speed loop around `ss1` |
| [`test2.slx`](https://github.com/Skylark0924/System_Identification/blob/master/test2.slx) | Second Simulink model, not explained in the README |
| [`img/`](https://github.com/Skylark0924/System_Identification/tree/master/img) | README screenshots of wiring, tool settings and plots |

## Good to know

- The README reports a fit of about 99.96% for the 4th-order discrete yaw model. It describes no check against a separate data set.
- Yaw is identified open loop. Pitch is identified closed loop because the off-center weight of the projectile magazine stops the axis from lifting under a bare current sweep.
- The selected sample range has 12,500 rows, which is one full sweep, or 25 s at 500 Hz.
- The sample sweep is inverted because the gimbal was hitting a hard stop on one side. The author says a normal positive sweep can be used otherwise.
- The author notes abnormal data at the start of the example run, visible in the final input and output plot.
- For another robot, record your own sweep and identify again: the model depends on the motor and its load. Variable names such as `GMY.Intensity` and `imu.wz` belong to the author's firmware.
- The file list shows no separate pitch data set or `sisotool` session, and the README gives no C code for the compensator.
- The README text gives no final PID gains and no MATLAB version. The values may be in screenshots or model files, which were not checked.
- No license is stated. The last change was on 2019-03-12.

## Known problems and fixes

- **Does an off-center gimbal mass bias the identification data and make the symmetric model inaccurate?** The data here is from the yaw axis in open loop, with target current as input and angular velocity (not angle) as output. The follow-up doubt about the angle ending near center after the sweep was not answered. ([issue 2](https://github.com/Skylark0924/System_Identification/issues/2))
- **Excitation signal script: changing the sweep from 6 Hz to 10 Hz still gives an FFT that cuts off at 6 Hz** The script is set to 6 Hz, not the 0-10 Hz range the reporter expected, and editing the value to 10 did not move the cutoff in the FFT plot. No cause or fix is shown in the thread, so check the spectrum of your signal before using it. ([issue 1](https://github.com/Skylark0924/System_Identification/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
