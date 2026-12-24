# pcd2pgm: convert PCD point clouds to 2D grid maps for navigation

<!-- source: https://github.com/LihanChen2004/pcd2pgm -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Known problems and fixes from the issue threads of LihanChen2004/pcd2pgm. -->

ROS 2 Humble node that reads a PCD file, applies pass-through and radius outlier filters, and publishes an occupancy grid that can be used as a PGM navigation map. The result can be previewed in RViz. C++ with PCL.

[Repository](https://github.com/LihanChen2004/pcd2pgm) · C++ · Polar bear (Shenzhen MSU-BIT University) · license: Apache-2.0 · last change 2026-12-21

## Known problems and fixes

- **Slopes are wrongly marked as obstacles; how to navigate in an area with ramps?** Out of scope: this package only flattens a point cloud map into a 2D grid map. The owner points to SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav for navigation. ([issue 1](https://github.com/LihanChen2004/pcd2pgm/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
