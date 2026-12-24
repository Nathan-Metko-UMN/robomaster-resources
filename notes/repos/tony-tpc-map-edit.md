# map_edit: RViz2 plugin for editing navigation maps, Origin (ECUST), season 2026

<!-- source: https://github.com/Tony-tpc/map_edit -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: RViz2 plugin for ROS 2 that edits PGM/YAML navigation maps with a brush, shows PCD clouds as a height-filtered reference, and draws polygon zones saved as YAML. -->

A ROS 2 plugin for RViz2 that edits PGM/YAML navigation maps by hand and draws polygon zones such as no-go areas. It suits robots that navigate autonomously, mainly the sentry. By Tony-tpc, adapted from the ros_map_edit project. All features in the README are marked done except further GIMP-like tools.

[Repository](https://github.com/Tony-tpc/map_edit) · C++ · Origin (East China University of Science and Technology) · 2026 · license: not stated · last change 2026-10-29

## What you need

- ROS 2 with RViz2 (distribution not stated)
- colcon and rosdep
- yaml-cpp, used for the region files
- A navigation map as a YAML file with its PGM image, or a running node that publishes `/map`
- Optional: a `.pcd` point cloud as an editing reference

## Build and run

1. Clone into a workspace: `mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src && git clone https://github.com/Tony-tpc/map_edit && cd ..`
2. Install dependencies: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`
3. Build and start: `colcon build --symlink-install`, then `. install/setup.bash` and `ros2 launch map_edit map_edit.launch.py`
4. Load a map: pick its YAML file with the panel's open-local-map button, or start your navigation nodes and let RViz2 pick up `/map`.
5. Edit with `MapEraserTool`: left button paints black, right button paints white, Up/Down changes brush size, Shift plus either button draws a straight line, Ctrl+Z undoes, Ctrl+Y or Ctrl+Shift+Z redoes.
6. Optional: load a `.pcd` file in the point cloud group of the panel and set the minimum and maximum Z sliders (0.05 m steps) to show only the heights you need.
7. Draw zones with `Region Tool`: Shift + left click adds vertices, right click finishes (3 or more needed). To move a vertex, left click the region to select it, then drag the vertex. Save zones to YAML from the panel.
8. Save the map with the panel's save-to-local button. It writes both the `.pgm` and `.yaml` files. Reload the map in your navigation node to use it.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Tony-tpc/map_edit/blob/master/readme.md) | Usage guide in Chinese, with the region YAML format and version notes |
| [`launch/map_edit.launch.py`](https://github.com/Tony-tpc/map_edit/blob/master/launch/map_edit.launch.py) | Launch file for the editor |
| [`rviz/default.rviz`](https://github.com/Tony-tpc/map_edit/blob/master/rviz/default.rviz) | RViz2 display configuration |
| [`src/map_edit_panel.cpp`](https://github.com/Tony-tpc/map_edit/blob/master/src/map_edit_panel.cpp) | Side panel source |
| [`src/map_eraser_tool.cpp`](https://github.com/Tony-tpc/map_edit/blob/master/src/map_eraser_tool.cpp) | Black and white brush tool |
| [`src/region_tool.cpp`](https://github.com/Tony-tpc/map_edit/blob/master/src/region_tool.cpp) | Polygon region tool |
| [`src/pcd_loader.cpp`](https://github.com/Tony-tpc/map_edit/blob/master/src/pcd_loader.cpp) | PCD point cloud loading |
| [`src/tool_manager.cpp`](https://github.com/Tony-tpc/map_edit/blob/master/src/tool_manager.cpp) | Tool manager source |
| [`plugin_description.xml`](https://github.com/Tony-tpc/map_edit/blob/master/plugin_description.xml) | Plugin declaration for RViz2 |
| [`package.xml`](https://github.com/Tony-tpc/map_edit/blob/master/package.xml) | ROS 2 package manifest; check the dependencies here |

## Good to know

- Edits are published on `/map_edit` and do not affect running navigation. They take effect only after you save the map and the navigation node reloads the PGM.
- The filtered point cloud is published on `/map_edit_pcd`, colored blue (low) to red (high). Its default frame is `map`; you can change it in the panel, for example to `odom`.
- Each region in the YAML has `id`, `frame_id`, `type` (an integer whose meaning you define), `points` in world coordinates and `notes`. Extra string attributes such as `speed_limit` can be added.
- The README describes no navigation node that reads the region YAML. Plan to write that link yourself if zones should affect path planning.
- Load a map before opening a region file. Regions with fewer than 3 vertices are not saved.
- Version 1.27 added the region tool and multi-step undo and redo, and moved region data from JSON to YAML. Version 1.28 added the PCD point cloud view.
- The README does not name a tested ROS 2 distribution or Ubuntu version.
- No license is stated. Ask the author before reusing or redistributing the code.
- The README and the panel button names it quotes are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
