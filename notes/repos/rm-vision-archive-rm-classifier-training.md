# rm_classifier_training: armor plate number classifier training scripts for rm_vision (2023)

<!-- source: https://github.com/rm-vision-archive/rm_classifier_training -->
<!-- section: vision/deployment -->
<!-- about: Python scripts to record armor plate images from ROS 2, build a 9-class dataset with CIFAR-100 negatives, and train the rm_vision number classifier. -->

Small set of Python scripts for collecting armor plate pattern images and training the classifier used by the rm_vision auto-aim project. It covers 9 classes, including a negative class filled from CIFAR-100. No dataset or trained model is in the file list.

[Repository](https://github.com/rm-vision-archive/rm_classifier_training) · Python · 2023 · license: Apache-2.0 · last change 2023-06-16

## What you need

- Python 3
- ROS 2 with `ros2 bag` (distribution not stated)
- A camera with a running ROS 2 camera node (model not stated)
- A running rm_vision detector that publishes `/detector/number_img`
- Armor plates carrying each pattern to be recorded
- CIFAR-100 dataset, downloaded separately, for negative samples

## Build and run

1. Download and unpack CIFAR-100 from https://www.cs.toronto.edu/~kriz/cifar.html, then process it with `process_cifra100.py` to make negative samples.
2. Start the camera node and the detector.
3. Place an armor plate in view, move it out to the intended recognition distance, and check that the detected corner points are accurate.
4. Tilt and turn the plate. If the corners stay accurate, record one bag for that class: `ros2 bag record /detector/number_img -o <output_path>`
5. Extract the images from each bag: `python3 extract_bag.py <bag_path> <output_images_path>`
6. Sort the images into `datasets/` with the subfolders `1`, `2`, `3`, `4`, `5`, `6outpost`, `7guard`, `8base` and `9negative`.
7. Run `mlp_training.py` to train the classifier.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/README.md) | Data collection steps, dataset folder layout and training entry point (Chinese) |
| [`extract_bag.py`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/extract_bag.py) | Extracts images from a recorded ROS 2 bag into a folder |
| [`process_cifra100.py`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/process_cifra100.py) | Processes the CIFAR-100 download for use as negative samples (file name is spelled this way) |
| [`mlp_training.py`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/mlp_training.py) | Training script for the classifier |
| [`test_transform.py`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/test_transform.py) | Not described in the README; the name suggests a check of the image transforms |
| [`LICENSE`](https://github.com/rm-vision-archive/rm_classifier_training/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- The training images come from the detector's own output topic, so the detector must already find plate corners accurately at the distance you plan to use.
- The 9 classes are numbers 1 to 5, outpost, guard (sentry), base and negative. If your season uses other plate patterns, you need to change the classes and record new data.
- The README gives no accuracy figures, image counts, training time or hyperparameters.
- Python package versions are not listed and there is no requirements file, so check the imports in each script before installing.
- The README does not say what format the trained model is saved in or how to load it into rm_vision.
- The README gives no command-line arguments for `process_cifra100.py` or `mlp_training.py`. Read both scripts for paths and settings before running them.
- This copy is in the rm-vision-archive organization and was created and last changed on 2023-06-16. The README calls it a submodule of https://github.com/chenjunnn/rm_vision.
- Licensed under Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
