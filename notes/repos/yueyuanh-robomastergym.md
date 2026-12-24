# RoboMasterGym: Isaac Gym demo scenes for auto-aim and ore exchange (2025)

<!-- source: https://github.com/Yueyuanh/RoboMasterGym -->
<!-- section: autonomy/simulation -->
<!-- about: Isaac Gym demo with scenes for auto-aim at a spinning robot and engineer ore exchange, plus an STL mesh reduction script; no reinforcement learning yet. -->

A demo that connects RoboMaster robot models, assets and rules to the Isaac Gym simulator. Two scenes are marked done: auto-aim at a spinning robot and automatic ore exchange by an engineer. It has no reinforcement learning framework or algorithm yet. The author wrote it as an undergraduate; no team is named.

[Repository](https://github.com/Yueyuanh/RoboMasterGym) · Python · 2025 · license: MIT · last change 2025-05-25

## What you need

- Isaac Gym (version not stated in the README)
- Conda, for the environment file `rlgpu_conda_env.yml`
- Python
- Open3D, for the STL mesh reduction script

## Build and run

1. Shrink the meshes of a URDF export: `python simplify_stl.py <input_dir> <output_dir> <ratio>`, ratio 0.0 to 1.0. The README does not give the script's folder or say which end of the range reduces more.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Yueyuanh/RoboMasterGym/blob/main/README.md) | Status list, pictures of the scenes, mesh reduction command, author's notes and sources (Chinese) |
| [`python/`](https://github.com/Yueyuanh/RoboMasterGym/tree/main/python) | Python code, by its name; contents not listed in the material reviewed |
| [`assets/`](https://github.com/Yueyuanh/RoboMasterGym/tree/main/assets) | Simulation assets, by its name; contents not listed in the material reviewed |
| [`doc/`](https://github.com/Yueyuanh/RoboMasterGym/tree/main/doc) | Documentation folder, by its name; contents not listed in the material reviewed |
| [`rlgpu_conda_env.yml`](https://github.com/Yueyuanh/RoboMasterGym/blob/main/rlgpu_conda_env.yml) | Conda environment file |
| [`LICENSE`](https://github.com/Yueyuanh/RoboMasterGym/blob/main/LICENSE) | MIT license |

## Good to know

- The README gives no install steps and no command to start the auto-aim or ore exchange scene. Look in `python/` for the entry scripts.
- Still open on the to-do list: automatic power rune shooting, wheel-legged training, sentry navigation and tactical simulation. The author may add a framework such as LeggedGym later.
- A power rune model and an RMUC field model are included. The power rune comes straight from the official model and its details still need work.
- Known problem: the collision body of the field terrain is simplified on import, and this is not fixed. Check contact behavior before using the field for driving tests.
- Detailed SolidWorks URDF exports can have so many STL faces that Isaac Gym loads slowly or fails. The Open3D script reduces a whole folder of meshes to avoid this.
- The author sees little practical value in end-to-end control from camera images alone, because simulated images differ too much from real ones, and suggests a middle layer that joins classical control and neural network vision.
- No training results, performance figures or tests on a real robot are reported.
- Sources credited: the RM2024 engineer mechanical design from Shanghai Jiao Tong University's team, and the official RMU 2025 field drawings and armor plate stickers.
- The repository is under the MIT license. The README does not state separate terms for the credited third-party models. The last change was on 2025-05-25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
