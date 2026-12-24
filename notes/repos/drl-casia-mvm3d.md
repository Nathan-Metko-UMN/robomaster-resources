# MVM3D: multi-camera 3D robot detection dataset, network and paper

<!-- source: https://github.com/DRL-CASIA/MVM3D -->
<!-- section: vision/datasets -->
<!-- about: Known problems and fixes from the issue threads of DRL-CASIA/MVM3D. -->

Images from two synced 640x480 cameras over the ICRA 2021 AI Challenge field (4.49 x 8 m), 1 to 4 robots per frame, with position, heading, class and box labels. Part of the data is public. Inference code included; no training guide yet.

[Repository](https://github.com/DRL-CASIA/MVM3D) · Python · Neurons (Institute of Automation, Chinese Academy of Sciences) · 2021 · license: MIT · last change 2022-09-06

## Known problems and fixes

- **infer.py fails: ModuleNotFoundError: No module named 'codes.models.persp_trans_detector'** Wrong import path, since fixed in the repository. In an older copy, change the import in infer.py from codes.models.persp_trans_detector to codes.models.PPN. ([issue 9](https://github.com/DRL-CASIA/MVM3D/issues/9))
- **What is the predefined orientation in feature perspective pooling, and must orientation be moved to BEV before NMS?** Predefined orientation means zero degrees in bird's-eye view, i.e. no rotation. Converting to BEV before NMS is not needed; location, orientation and confidence come out together after NMS. Convert before visualization. ([issue 7](https://github.com/DRL-CASIA/MVM3D/issues/7))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
