# ArmorPredict: Windows test bench for Kalman armor plate prediction, NUDT Junlin 2022

<!-- source: https://github.com/djfijj/ArmorPredict -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Windows C++ test bench from NUDT's Junlin team (2022) for tuning Kalman prediction of an armor plate's x pixel position with Singer and current statistical models. -->

Windows C++ program for testing motion models and tuning parameters for auto-aim armor plate prediction. It detects plates and predicts their x pixel position with a Kalman filter. It is the prediction part of the 2022 tracking code from the vision group of team Junlin, National University of Defense Technology.

[Repository](https://github.com/djfijj/ArmorPredict) · C++ · JunLin (National University of Defense Technology) · 2022 · license: Custom: RoboMaster team exchange only, no commercial use, reposting needs author consent and credit · last change 2022-07-02

## What you need

- Windows
- Visual Studio (version not stated)
- OpenCV 3.x
- Eigen3
- gnuplot (recommended, for automatic plots)
- MATLAB (optional, alternative for plotting results)

## Build and run

1. Install OpenCV 3.x and Eigen3. Install gnuplot too if you want automatic plots.
2. Open `Project1.sln` in Visual Studio.
3. In the project property pages, set the paths to match your OpenCV and Eigen locations.
4. Put five space-separated values in `read.txt`, in this order: target maneuver frequency a, time interval T, then Kalman parameters P, Q, R.
5. Set the command-line parameters as needed: `enemy_color` (0 blue, 1 red), `save_video`, `show_armor_box`, `show_armor_boxes`, `show_light_blobs`.
6. Build and run. The program shows live curves of predicted position and speed.
7. Check `result.txt` for measured, predicted and updated values plus converged and diverged delayed predictions. With video saving on, output goes to `result.avi`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/djfijj/ArmorPredict/blob/master/README.md) | Chinese README: features, dependencies, build steps, file formats and debug parameters |
| [`Project1.sln`](https://github.com/djfijj/ArmorPredict/blob/master/Project1.sln) | Visual Studio solution, the starting point for the build |
| [`Project1/`](https://github.com/djfijj/ArmorPredict/tree/master/Project1) | Project folder opened by the solution; its contents were not listed |
| [`picture/`](https://github.com/djfijj/ArmorPredict/tree/master/picture) | Image folder; contents were not listed |

## Good to know

- Prediction covers only the plate's x-axis pixel coordinate. The README describes no y-axis, depth, 3D pose or trajectory compensation.
- Two motion models are available for comparison: the Singer model and the current statistical model. The README does not say how to switch between them.
- The program simulates embedded control delay by predicting the plate position a short time ahead, then judges whether the filter has converged.
- In `result.txt`, each frame's delayed prediction is stored as either converged or diverged, and the other column is set to 0. Ignore those zeros when plotting.
- The README says the plots show plate position predicted ahead of time and high-error points separated out as diverged. It gives no error figures, frame rate or delay value.
- Plate detection uses feature matching. The README does not state the camera, the input video source or its format.
- The README does not give units or example values for a, T, P, Q and R, or the exact command-line syntax.
- No license is stated. The repository was created and last changed on 2022-07-02.
- The README links a demo video on Bilibili and lists two WeChat contacts.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
