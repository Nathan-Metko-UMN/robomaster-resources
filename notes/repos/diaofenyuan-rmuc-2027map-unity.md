# RMUC 2027 field: Unity 3D model and 2D radar map pack (Ambition, Shenyang Ligong Univ.)

<!-- source: https://github.com/diaofenyuan/RMUC_2027map_unity -->
<!-- section: autonomy/simulation -->
<!-- about: Unity 2022.3 model of the RMUC 2027 field from the official V1.0.0 STEP file, plus 2800 x 1500 px radar station maps with a height mask; not verified on a real field. -->

A Unity project and prefab of the RMUC 2027 field, converted from the official V1.0.0 STEP file, plus a separate 2D map pack for the radar station. It is meant for simulation, perception testing and visualization. It contains no robot code, and its accuracy has not been checked on a real field.

[Repository](https://github.com/diaofenyuan/RMUC_2027map_unity) · C# · Ambition (Shenyang Ligong University) · 2027 · license: CC BY-NC 4.0 · last change 2026-10-23

## What you need

- Unity Editor 2022.3.62f1 (4af31df58517); other versions open it but trigger a project upgrade
- Built-in render pipeline (not URP or HDRP); no third-party packages
- Git LFS for the two large model files, 382 MB together
- Windows 10 or 11 for the one-click script; the project itself is cross-platform
- Several GB of free disk for the Unity `Library/` folder after first import

## Build and run

1. Install Git LFS, then run `git lfs install`.
2. Clone: `git clone https://github.com/diaofenyuan/RMUC_2027map_unity.git`. If the large files are only text pointers, run `git lfs pull`.
3. For the 2D maps only, skip the large models: `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/diaofenyuan/RMUC_2027map_unity.git` (Bash syntax).
4. On Windows, double-click the `.bat` file in the root folder. It finds Unity, opens `Project/` and loads the field scene after import.
5. If the script cannot find Unity, set `RMVF_UNITY_EXE`, or create `unity_path.txt` in the root with the full path to `Unity.exe` on the first line.
6. Manual route: add `Project/` in Unity Hub, open it with 2022.3.62f1, then open `Assets/Rmvf/Scenes/U1Field.unity` from the Project panel.
7. Wait for the first import, usually several minutes. The scene may look incomplete until it finishes.

## Where things are

| Path | What is there |
|---|---|
| `map/README.md` | 2D map guide: coordinates, mask meaning, radar station usage and limits |
| [`map/`](https://github.com/diaofenyuan/RMUC_2027map_unity/tree/main/map) | 13.2 MB of 2800 x 1500 px maps: base image, red/blue half coloring, three-color height mask, overlay preview |
| `Project/Assets/Rmvf/Scenes/U1Field.unity` | Field scene with a camera and a directional light |
| `Project/Assets/Rmvf/Prefabs/OfficialField.prefab` | The only field prefab: 81 instances of 40 part definitions |
| `Project/Assets/Field/field_visual_m.fbx` | Display mesh, 185 MB, 7,071,310 triangles, 42 materials (Git LFS) |
| `Project/Assets/Field/field_geometry_m.ply` | Point set from the same geometry, 197 MB, 7,048,495 vertices (Git LFS) |
| `Project/Assets/Field/field_geometry.json` | Instance count, bounding box and the millimeter-to-meter transform |
| `reference/field.json` | Field and simulated sensor configuration |
| `Project/Assets/Rmvf/Editor/OpenFieldOnLoad.cs` | Editor script that loads the field scene on first open; safe to remove |

## Good to know

- Coordinates are an internal simulation choice, not the rulebook or referee system frame. Check anchor points yourself before combining them with another system.
- The field is marked `map_ready = false`: do not use it to accept mapping, localization or fusion accuracy.
- Units are meters and degrees. Field to Unity conversion is `Unity(x, y, z) = Field(-y, z, x)`. Z = 0 is the ground polyline height on the center axis, chosen by the author.
- The nominal play area is 28 x 15 m, but the model keeps the outer CAD base plate, about 28 x 16.003 m, and the 1.5 degree tilt on both sides.
- The mesh was made with OCCT 7.8 at 2.0 mm chord length and exported with Blender 4.2.3. Collision uses static non-convex mesh colliders per instance, not one convex hull.
- One degenerate CAD face out of 110,586 has no triangles. It is recorded in `field_geometry.json`.
- The 2D maps come from rulebook Figure 4-1, with white margins removed and the image stretched to 28 x 15 m at the inner edge of the barriers.
- No camera intrinsics, radar extrinsics, time sync data, ROS nodes or LiDAR plugin are included. Sensor values in `reference/field.json` are for simulation only.
- No open-source license. The README says field geometry belongs to the organizer, limits use to competition-related simulation research and teaching, and asks users to check terms before redistribution or commercial use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
