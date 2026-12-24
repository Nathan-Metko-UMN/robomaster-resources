# Object Detection from Theory to Practice (Vision Training 12), CSU FYT, 2024 season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Beginner lesson on CNN object detectors, from LeNet to YOLOX, with steps for labeling data and training YOLOv5. -->

Lesson 12 of the vision training course by team FYT, Central South University, for the 2024 season (dated 2023-12-23). It explains how CNN object detectors evolved, then walks through labeling data and training YOLOv5. It is a general lesson with no armor plate data or robot test results.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD12-%E7%9B%AE%E6%A0%87%E6%A3%80%E6%B5%8B%E4%BB%8E%E7%90%86%E8%A7%A3%E5%88%B0%E5%AE%9E%E6%88%98.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 20 pages · FYT, Central South University · 2024

## Key points

- Main idea: a modern detector is a backbone (extracts features), a neck (mixes scales) and a head (outputs classes and boxes). The lesson says YOLOv5 to v8 all share this layout and differ mostly in which parts they combine.
- Backbone history runs LeNet-5, AlexNet, VGG, GoogLeNet, ResNet, MobileNet, with the one idea each added. LeNet-5 comes with full PyTorch code.
- Why MobileNet is light: going from 3 to 16 channels takes 432 parameters with a normal 3x3 convolution, but 75 with a depthwise plus pointwise pair.
- Small targets get lost because deep layers drop fine detail. FPN passes global context down to the detailed layers, and PAN adds a path back up. This is useful background for detecting distant targets.
- Head design: YOLOv2 added three preset anchor boxes per grid cell to improve box accuracy. YOLOX went back to anchor-free and split classification and box prediction into separate branches.
- YOLO label format: one .txt per image with the same name, one line per box, five numbers (class plus box position and size, normalized to the image). The label file must sit in the same folder as the image.
- Labeling uses labelImg: set the image and save folders, switch the format to YOLO, press W to draw a box and A/D to change image. The lesson splits data 9:1 into training and validation sets.
- Example training run: YOLOv5s from pretrained yolov5s.pt weights, 300 epochs, batch size 32. Too many epochs can overfit; too large a batch runs out of GPU memory. Use best.pt from the runs folder with detect.py to test.
- Check before reusing the split script: it expects folders named 'images' and 'label', imports sympy without needing it, and the usage line misspells the file name as 'spilit_data.py'.
- Our caution: the YOLOv1 explanation (1+4+25 values per cell) is not how the original works. The paper's 30 values are two boxes of 5 values each plus 20 classes.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Machine learning basics and key terms |
| 2-3 | LeNet-5 with PyTorch code, AlexNet |
| 4-6 | VGG, GoogLeNet, ResNet |
| 7-8 | MobileNet and parameter count example |
| 8-10 | From classification to detection, two-stage methods, YOLOv1 |
| 11 | Anchor-based, anchor-free and decoupled heads |
| 12-13 | Non-maximum suppression and IoU |
| 13-14 | Multi-scale detection, FPN and PAN |
| 15-16 | Dataset formats and folder layout |
| 16-17 | Labeling with labelImg |
| 17-18 | Python script to split the dataset |
| 19-20 | YOLOv5 training and inference commands |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
