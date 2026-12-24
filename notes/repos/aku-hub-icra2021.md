# ICRA2021: sentry-post camera perception for the RoboMaster AI Challenge (2021)

<!-- source: https://github.com/AKU-hub/ICRA2021 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Perception code for two fixed depth cameras in the 2021 AI Challenge, using CenterNet2 at about 5 fps to find robots and armor plates, plus color, ID, position and facing. -->

Perception code from team "Tongzhou Gongji de Gege" for the 2021 ICRA RoboMaster AI Challenge. Two fixed arena cameras detect robots and armor plates, then report color, ID, position and facing. The README covers only perception, not the team's localization, navigation, decision or planning work.

[Repository](https://github.com/AKU-hub/ICRA2021) · Python · 2021 · license: not stated · last change 2022-08-07

## What you need

- Two depth cameras at opposite corners of the arena (model not stated)
- Onboard robot cameras in the team's full system: Daheng industrial camera and USB camera (models and counts not stated)
- Python; packages listed in `requirements.txt` (versions not given in the README)
- CenterNet2 detector
- ResNet18 classifiers for color/ID and for facing
- Augmentation: Albumentations, Imagecorruptions, Mosaic, Mixup

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AKU-hub/ICRA2021/blob/master/README.md) | Design write-up in Chinese: camera setup, detector choice, facing classifier, post-processing, results |
| [`requirements.txt`](https://github.com/AKU-hub/ICRA2021/blob/master/requirements.txt) | Python dependency list |
| [`demo.py`](https://github.com/AKU-hub/ICRA2021/blob/master/demo.py) | Demo script, judging by its name; usage is not documented in the README |
| [`predictor.py`](https://github.com/AKU-hub/ICRA2021/blob/master/predictor.py) | Prediction code, judging by its name |
| [`train_net.py`](https://github.com/AKU-hub/ICRA2021/blob/master/train_net.py) | Training entry point, judging by its name |
| [`train_robot.sh`](https://github.com/AKU-hub/ICRA2021/blob/master/train_robot.sh) | Shell script, apparently for training on the robot dataset |
| [`test_robot.sh`](https://github.com/AKU-hub/ICRA2021/blob/master/test_robot.sh) | Shell script, apparently for testing on the robot dataset |
| [`train_voc2007.sh`](https://github.com/AKU-hub/ICRA2021/blob/master/train_voc2007.sh) | Shell script, apparently for training on VOC2007 |
| [`configs/`](https://github.com/AKU-hub/ICRA2021/tree/master/configs) | Configuration files, judging by the name |
| [`centernet/`](https://github.com/AKU-hub/ICRA2021/tree/master/centernet) | Detector code, judging by the name |
| [`datasets/`](https://github.com/AKU-hub/ICRA2021/tree/master/datasets) | Dataset folder; contents not described, so check whether any images are included |
| [`tools/`](https://github.com/AKU-hub/ICRA2021/tree/master/tools) | Helper scripts, judging by the name |

## Good to know

- The README has no install, training or run steps, and does not mention trained weights or a dataset download. Start from `requirements.txt` and the shell scripts.
- CenterNet2 runs at about 5 fps. The team accepted this because the fixed cameras mainly serve tactics and cases where onboard cameras lose the enemy, so accuracy mattered more than speed.
- DeepSORT tracking was tried first for robot IDs but lost targets behind obstacles. The final design detects the ID labels on armor plates directly, with IDs 1 and 2 and colors red, blue and black (black means a destroyed robot).
- A ResNet18 classifier on 64x64 crops rechecks the class and adds about 1% by the team's tests. Color augmentation was left out because color identifies the side.
- A second ResNet18 sorts facing into 8 classes from 64x64 robot crops, with 80.3% to 94.6% accuracy per class. Facing matters because side and back hits did 2x and 3x the front damage.
- Post-processing takes robot color from the armor plate and accepts a plate only if its box lies inside a robot box. Position also prefers the plate, since robot boxes include background that disturbs depth readings.
- The team claims over 90% AP at the real arena and about 99% or better after post-processing. Its own test images came from a basement field and were of poorer quality.
- It targets the AI Challenge: one or two robots per side on a 5.1 m x 8.1 m field. A fusion module merges data from both fixed cameras and the team's two robots to output all 4 robots.
- No license is stated. The README reports a first prize in the China competition and warns that some of the described methods were developed afterwards and not used in matches.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
