# Radar station by LiDAR point cloud clustering, HIT Shenzhen (Nangong Xiaoying), 2024 season

<!-- source: https://bbs.robomaster.com/wiki/91166/19786 -->
<!-- section: vision/radar -->
<!-- about: HIT Shenzhen's 2024 radar station: locating robots by DBSCAN clustering of LiDAR points, with ICP calibration, tracking, speed tests and hardware list. -->

35-slide talk (August 2024) by the Harbin Institute of Technology (Shenzhen) team on its 2024 radar station. It finds robots directly in LiDAR points by clustering, instead of running a first neural network to detect robots in the camera image. The slides are marked CC BY-NC 4.0.

[Chinese PowerPoint file](https://bbs-web-static.robomaster.com/bbs-prod/d54b53cb25dd4a4197f65af75313ff60/%E4%B8%80%E7%A7%8D%E5%9F%BA%E4%BA%8E%E7%82%B9%E4%BA%91%E8%81%9A%E7%B1%BB%E7%9A%84%E9%9B%B7%E8%BE%BE%E7%AE%97%E6%B3%95.pptx) · [Forum post](https://bbs.robomaster.com/wiki/91166/19786) · 35 slides · Nangong Xiaoying, Harbin Institute of Technology (Shenzhen) · 2024

## Key points

- Why change: in the usual two-network design, the first network (whole-robot detection) gives false detections that are hard to remove, suffers badly from occlusion, and needs a labeled dataset.
- LiDAR depth-map positioning, as in Shanghai Jiao Tong's early open-source radar, mixes foreground and background points, so robot positions jump. Clustering is meant to solve this and the detection problem together.
- The method relies on dense LiDAR: Livox Mid-70 at 100,000 points/s and Livox HAP at 452,000 points/s, with points accumulated over 0.1 s.
- Calibration aligns the scan to the official field model with ICP, first by hand and then automatically. It replaces PnP, which needs dozens of pixel-accurate points and is poor at long range. Preset manual values can make it fully automatic.
- A grid map removes background and scattered points before clustering. DBSCAN was chosen; K-means and Gaussian mixtures were marked down because they need the number of clusters in advance.
- DBSCAN tuning: set minPts from the real point count when only a robot's head is visible (for example behind the ring-shaped high ground), and set the search radius to the average robot radius.
- Tracking matches clusters between frames by IOU, then runs a 2D Kalman filter. The high frame rate makes position and velocity converge quickly, so they can be used for prediction.
- Robot identity comes from an armor plate network. Each result adds weight to a track and robot-type pair, and Hungarian matching on the weight matrix keeps labels stable despite wrong detections or track swaps.
- The team tried estimating robot centers from armor plate normals to improve matching, but left it out in 2024 because the error was large for distant robots.
- Speed: a recorded regional match with two LiDARs (550,000 points/s in total) played at 15x reached over 700 frames/s in the point cloud part. The armor plate network runs at 100+ FPS on an 11th-gen Intel NUC.
- The bottleneck is neighbor search inside DBSCAN, even with a KD-tree. Load jumped after the match ended, when people walked onto the field, so good background filtering matters.
- Match computer: Lenovo Legion Y900P 2022 (i7-12700H, RTX 3070), with an 11th-gen Intel NUC as the cheaper option. Sensors listed: Livox HAP and Mid-70, Hikrobot CS060 cameras (6, 8, 12 mm lenses) and a CA016 (4 mm).

## Where to look

| Slides | Topic |
|---|---|
| 3-4 | Timeline of open-source radar projects, 2021 to 2024, with repository names |
| 5-8 | Problems with two-network detection and existing positioning methods |
| 9-11 | Idea: find robots directly in dense LiDAR points |
| 12-18 | Calibration: PnP problems, then manual plus automatic ICP |
| 19 | Grid map background filter |
| 20-22 | Choice of clustering algorithm, DBSCAN tuning, robots close together |
| 23 | IOU frame matching and Kalman filter |
| 24-25 | Armor plate normals and Hungarian matching for robot identity |
| 26-27 | Third-party tools: camera-LiDAR calibration and Open3D |
| 28 | Earlier projects with related ideas |
| 29-31 | Speed tests and bottleneck analysis |
| 32-33 | LiDARs, cameras, lenses and computers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
