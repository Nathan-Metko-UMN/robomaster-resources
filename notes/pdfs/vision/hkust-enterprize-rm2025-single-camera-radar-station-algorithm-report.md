# HKUST ENTERPRIZE RM2025 single-camera radar station algorithm report

<!-- source: https://bbs.robomaster.com/wiki/4577/761138 -->
<!-- section: vision/radar -->
<!-- about: HKUST's 2025 single-camera radar station: three-stage detection, ray casting onto the field mesh, and a fixed 10-robot tracker, with pseudocode and match results. -->

Open-source report (August 2025) by the ENTERPRIZE team of HKUST on its RoboMaster 2025 radar station: one high-resolution camera, a three-stage neural network, ray casting onto the field mesh, and a custom tracker. It was used in the 2025 repechage (revival) round.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/46bab51e5a444271a3f4e10fb86e8d081754315293521/HKUST_ENTERPRIZE_RM2025_Radar%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A-1.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/761138) · 32 pages · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2025

## Key points

- Result: the forum post title gives an average of 1618.3 s of vulnerability time on opponents per game, with a best of 1912.1 s. The team says it ranked first in the repechage for both average vulnerability time and extra damage.
- Detection has three stages: YOLOv12-s at 1280x1280 finds robots, YOLOv12-n at 192x192 finds armor plates with color or dead state, and MobileNet-v2 at 64x64 reads the plate pattern. The team claims over 99.99% accuracy for the last stage.
- Each network was trained on about 20,000-30,000 images from official match photos, replays, other teams' radar videos and community datasets. Photos with real occlusion helped more than artificial masking.
- To label quickly, they built a Qt tool inspired by LabelMe: label a few images, train a rough model, let it pre-label the rest, correct by hand, then retrain.
- Positioning casts a ray from the camera through the pixel onto the official 3D field mesh (Open3D) and takes the first hit. This gives X, Y and Z and handles slopes and steps, unlike a separate homography per height layer.
- Calibration needs only 6 hand-clicked points and OpenCV solvePnP, against 12 points for a three-layer homography, which suits the 3-minute setup. They accept a mean reprojection error below 8 pixels.
- The tracker keeps a fixed list of 10 robots, 5 per side, instead of creating and deleting tracks. Hungarian matching combines plate history over 30 frames, box overlap, BoT-SORT track ID and 3D distance.
- A robot is confirmed after 3 hits and dropped after 10 misses, though the guessing pseudocode gives a default of 5. Dead plates still count toward that robot's identity.
- When a robot is lost, the system guesses its location from preset points, scored by direction of travel and distance. The idea comes from Chengdu University's Ultra team, with a 2D Kalman filter added for velocity. Guesses never time out.
- Hardware: a Hikvision CS200 camera (5472x3648) and an RTX 3060 or better is advised. Laptop RTX 5070 and RTX 4060 GPUs both ran at about 10 fps.
- Admitted weaknesses: robots just behind high ground can be misplaced by nearly the maximum allowed error, results depend heavily on calibration clicks, and data collection and training are costly for small teams.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Overview, comparison with other teams' radars, system diagram |
| 5-8 | Dataset sources and semi-automatic labeling |
| 8-9 | Three-stage detection networks and input sizes |
| 9-12 | Camera model and ray casting math |
| 12 | Six-point solvePnP calibration |
| 13-14 | Ray casting compared with layered homography |
| 14-16 | Tracking problems and design choices |
| 16-20 | Track states and full tracker pseudocode |
| 21-23 | Class IDs, matching score formula, thresholds |
| 23-26 | Position guessing for lost robots, with pseudocode |
| 26 | GPU and camera requirements |
| 27-28 | Match results |
| 29 | Future plans and known weaknesses |
| 31-32 | References and dataset links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
