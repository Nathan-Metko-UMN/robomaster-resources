# RMVision: armor plate detect-then-track experiments in C++ (author miracle629, 2018-2019)

<!-- source: https://github.com/miracle629/RMVision -->
<!-- section: vision/armor-detection -->
<!-- about: C++ experiments that detect armor plates with an OpenCV cascade and compare template, KCF and Staple tracking, with notes on speed and failure modes. -->

A set of separate C++ experiments that find armor plates with an OpenCV cascade classifier and follow them with template matching, KCF or Staple tracking. The team and target robot are not stated. It is a collection of trials, not a full auto-aim system.

[Repository](https://github.com/miracle629/RMVision) · C++ · license: not stated · last change 2019-02-25

## What you need

- OpenCV (version not stated)
- C++ compiler (version not stated)
- Windows for `Cascade_Staple`
- CUDA or OpenCL support for the matching parts of `Cascade_Speedup_Detect`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/miracle629/RMVision/blob/master/README.md) | Chinese notes on each variant, its speed and its failure modes |
| [`cascade.xml`](https://github.com/miracle629/RMVision/blob/master/cascade.xml) | Cascade classifier file at the top level; the README does not describe its training |
| [`cascade_TM_judge_color_beta/`](https://github.com/miracle629/RMVision/tree/master/cascade_TM_judge_color_beta) | Cascade detection with a red/blue check in BGR or HSV; can save board images and locations to study lost tracks and missed frames |
| [`Cascade_Template/`](https://github.com/miracle629/RMVision/tree/master/Cascade_Template) | Cascade plus color histogram template matching; the fastest variant |
| [`Cascade_KCF/`](https://github.com/miracle629/RMVision/tree/master/Cascade_KCF) | Cascade plus KCF tracking inside a moving 150-pixel search window |
| [`Cascade_KCF-Template/`](https://github.com/miracle629/RMVision/tree/master/Cascade_KCF-Template) | KCF and template matching together; a track counts only if both results overlap |
| [`Cascade_Staple/`](https://github.com/miracle629/RMVision/tree/master/Cascade_Staple) | Cascade plus Staple tracker, which combines HOG-based KCF with color learning; Windows build |
| [`Cascade_Speedup_Detect/`](https://github.com/miracle629/RMVision/tree/master/Cascade_Speedup_Detect) | Standalone detection program that tries CUDA, OpenCL and other OpenCV speedups on the cascade |

## Good to know

- The cascade works on grayscale images, so it cannot tell red from blue armor plates. A separate color check in BGR or HSV is needed.
- Template matching reached 1300 fps on the author's test video; the computer and resolution are not given. It searches an area four times the last bounding box, reruns the cascade every set number of frames, and is sensitive to light level.
- OpenCV's KCF needs the same search frame size at init and update. The author crops a 150-pixel-sided region around the last bounding box instead of searching the full image, which raises both frame rate and accuracy.
- KCF can fail on one frame and keep failing on the next ones while its update still reports success. Requiring overlap with template matching reduces this but does not remove it.
- Changing most double calculations to int gave 1.8x the frame rate in the KCF version and 2.8x in the KCF plus template version.
- The Staple version builds only on Windows. The author forked an Ubuntu port that uses fftw3 and Eigen, but it had an unsolved build problem on the TX2.
- CUDA cascade weight files and CPU cascade weight files are not interchangeable.
- The README mentions SVM and YOLO detectors, but every folder it describes uses the cascade. It gives no build steps, camera setup, training data, or detection accuracy figures.
- No license is stated, and the last change was 2019-02-25. Check `cascade.xml` against current armor plates before relying on it.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
