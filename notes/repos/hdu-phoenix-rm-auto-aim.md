# HDU PHOENIX 2024 auto-aim for armor plates and power rune

<!-- source: https://github.com/HDU-PHOENIX/rm_auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of HDU-PHOENIX/rm_auto_aim. -->

ROS 2 C++ workspace with separate packages for armor aiming, power rune, sensors and shooter, plus setup, run and debug scripts. Repository is archived, last push December 2024. The team's newer auto-aim is Sc_vision (2026).

[Repository](https://github.com/HDU-PHOENIX/rm_auto_aim) · C++ · PHOENIX (Hangzhou Dianzi University) · 2024 · license: not stated · last change 2024-12-05 · **[Code tour](../code-tours/hdu-phoenix-rm-auto-aim.md)**

## Known problems and fixes

- **How to make the armor plate PnP solution more stable** Use averaged points as PnP input instead of raw corners: midpoints of the lines joining light bar corners, which acts roughly as a filter. Closed with a reference to commit 97a2674f; no measured gain given. ([issue 18](https://github.com/HDU-PHOENIX/rm_auto_aim/issues/18))
- **When should auto-aim send the fire command to the lower controller?** A reply gives this rule: can_shoot is '1' when abs(YawAndPitch[0]) < 0.004 and abs(YawAndPitch[1]) < 0.005, otherwise '0'. Another member argued that firing decisions should stay out of the auto-aim module. ([issue 4](https://github.com/HDU-PHOENIX/rm_auto_aim/issues/4))
- **How to avoid mixing up calibration parameters when cameras are swapped** Proposal: one JSON file per camera named by its serial number, with the camera node publishing CameraInfo. The last reply instead changes the Python calibration script to save results straight into config.yaml. ([issue 17](https://github.com/HDU-PHOENIX/rm_auto_aim/issues/17))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
