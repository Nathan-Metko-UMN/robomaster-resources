# armor-ulm: YOLO26-based armor plate and corner detector, Dream Chaser (BIT)

<!-- source: https://github.com/zz17360039377-sys/armor-ulm -->
<!-- section: vision/armor-detection -->
<!-- about: YOLO26-based armor plate detector from Dream Chaser (BIT) with weights; outputs box, 7 robot classes, color and 4 corner points in one pass. -->

Training framework and trained weights for a RoboMaster armor plate detector by the Dream Chaser team, Beijing Institute of Technology. One forward pass returns the box, 7 robot classes, red/blue/gray color and 4 corner points. It covers detection only; the README describes no tracking or aiming code.

[Repository](https://github.com/zz17360039377-sys/armor-ulm) · Python · DreamChaser (Beijing Institute of Technology) · license: AGPL-3.0 · last change 2026-11-09 · **[Code tour](../code-tours/zz17360039377-sys-armor-ulm.md)**

## What you need

- Ultralytics YOLO26 with YOLO-ULM blocks; by its name, `ultralytics-ulm/` holds this code
- For `.onnx` weights: a runtime that supports opset 17, fp32, dynamic height and width
- Input: 1x3xHxW RGB image, divided by 255, letterboxed with gray value 114. Ultralytics does this automatically for `.pt`; for `.onnx`, do it yourself

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zz17360039377-sys/armor-ulm/blob/master/README.md) | Input and output tensor layout, label format, demo, credits |
| `docs/output-decode.md` | Full description of how to decode the output tensor |
| `docs/dataset-format.md` | Label format for training data |
| [`weights/`](https://github.com/zz17360039377-sys/armor-ulm/tree/master/weights) | Trained weights; the README describes `.pt` and `.onnx` formats |
| [`ultralytics-ulm/`](https://github.com/zz17360039377-sys/armor-ulm/tree/master/ultralytics-ulm) | By its name, the Ultralytics code with the YOLO-ULM blocks added |
| [`examples/`](https://github.com/zz17360039377-sys/armor-ulm/tree/master/examples) | Demo material, including the annotated clip `examples/demo/orphie_7m35s-7m40s_det.mp4` (1280x1024, 143 frames, 5 s) |

## Good to know

- The README gives no install, training, export or inference commands, and no Python, PyTorch or CUDA versions. Check `docs/` and `examples/` for them first.
- Output shape is (B, 26, A), with A = 8400 at 640 input and 3549 at 416. Channels: 0:4 box, 4:11 robot classes, 11:23 four corners as (x, y, v), 23:26 color.
- Boxes (cx, cy, w, h) and corners are already decoded, with boxes in input image pixels, so do not apply DFL decoding again. Class scores and corner `v` already have sigmoid applied.
- Color output differs by file type: `.pt` gives sigmoid values, `.onnx` gives raw logits. Apply sigmoid yourself if you need color scores from the ONNX model.
- Each label holds color id, robot id, cx, cy, w, h, then four (x, y, v) corners. This is not the standard YOLO detection label, so existing datasets need conversion.
- The network adds the `D3C2f` and `RepDown` blocks from the YOLO-ULM paper (CVPR 2026). The authors wrote these and the FoCIoU loss themselves from sections 3.1 to 3.3 of the paper.
- No accuracy or speed figures are given. The authors compared against other teams' open-source weights but chose not to publish the results, so benchmark it on your own footage.
- Part of the training data was labeled with open-source weights from the RobotPilots team, Shenzhen University. The README does not mention a dataset download.
- Code and weights are AGPL-3.0, inherited from Ultralytics. The README says closed-source commercial use needs an Ultralytics Enterprise License.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
