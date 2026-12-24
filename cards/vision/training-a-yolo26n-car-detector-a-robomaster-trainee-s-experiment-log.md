# Training a YOLO26n car detector: a RoboMaster trainee's experiment log

<!-- source: https://github.com/promissory-note/promissory-note-s-test-storage-from-DUXING-rm-laboratory -->
<!-- section: vision/deployment -->
<!-- about: Trainee report comparing input size, epochs and pseudo-labels when training YOLO26n to detect RoboMaster robots. -->

A 6-page homework report from the fourth training session of a RoboMaster lab (named DUXING in the repository), dated October 2026. A trainee trains YOLO26n to find whole robots ("car" class) in an RM2025 image set and compares six training setups.

[Chinese PDF](https://raw.githubusercontent.com/promissory-note/promissory-note-s-test-storage-from-DUXING-rm-laboratory/main/%E3%80%8A%E8%AE%B0%E4%B8%80%E6%AC%A1%E8%AE%AD%E7%BB%83yolo26n%E6%A8%A1%E5%9E%8B%E7%9A%84%E7%BB%8F%E5%8E%86%E3%80%8B.pdf) · [Repo](https://github.com/promissory-note/promissory-note-s-test-storage-from-DUXING-rm-laboratory) · 6 pages

## Key points

- Data: 1,511 labeled images with 6,855 boxes in one class (car), split at random 8:1:1 into 1,208 train, 151 validation and 152 test images. Another 302 images came unlabeled.
- Final choice: 960 px input, batch 16, 50 epochs. It scored mAP50 0.959 and mAP50-95 0.650 on validation, and 0.954 and 0.651 on the held-out test set, so there was no sign of overfitting to the validation set.
- Training longer gave the largest mAP50 gain: going from 20 to 50 epochs at 640 px raised validation mAP50 from 0.908 to 0.945 and recall from 0.807 to 0.893.
- Larger input mostly improved box tightness. At 50 epochs, validation mAP50-95 was 0.621 at 640 px, 0.650 at 960 px and 0.657 at 1280 px, while mAP50 stopped improving after 960 px.
- Pseudo-labeling did not pay off. Labeling the 302 spare images with the trained model, fixing them by hand and adding them to training (1,509 images) left validation mAP50 at 0.957 against 0.959 without them.
- The author's explanation is that the extra images were too similar to the originals and added some label noise, so they brought little new information.
- Memory limits on an 8 GB GPU: 1280 px input only fit batch 8, and 2048 px only fit batch 1. Bigger inputs were also slower, with shrinking gains.
- LabelImg crashed with newer PyQt5 as soon as the cursor entered the image, because of a float-to-int mismatch. Correcting the drawing code in canvas.py fixed it.
- Method advice: change one factor at a time, compare on the same validation set, judge by validation mAP instead of training loss, and watch for validation loss rising again.
- Limits: the report gives no inference speed or onboard computer test, and it detects whole robots, not armor plates. Both 1280 px runs used batch 8 while all the others used batch 16, so comparing 1280 px with smaller inputs does not isolate input size.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Task, dataset size, split and pseudo-labeling plan |
| 2-3 | Training loop steps, loss functions and a short comparison of unsupervised learning methods |
| 4 | Validation results for six training setups and main conclusions |
| 4-5 | Held-out test set results |
| 5 | Problems met: LabelImg crash, GPU memory limits, reading the metrics |
| 5-6 | Conclusion and final model choice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
