# Code tour: rm-map-tools: split and export RoboMaster arena CAD (team not known, season 2027)

<!-- source: https://github.com/hxyulin/rm-map-tools -->
<!-- section: autonomy/simulation -->
<!-- about: Rust and Python tools that split the official RoboMaster arena STEP file into parts and export them as GLB, SDF, URDF, MJCF or USD for simulators. -->

A Rust command-line tool splits the official arena STEP file into standalone parts on a PC. Python scripts then build GLB, SDF, URDF, MJCF or USD assets. It is not robot firmware. Splitting is implemented; the 2027 simulator assets have no joint bindings yet. Prepared assets are in the GitHub releases.

[Repository](https://github.com/hxyulin/rm-map-tools) · 2027 · license: MIT / Apache-2.0 · commit `fe85977` of 2026-10-24

## How it runs

1. `source/download.py fetch <file>` downloads the official STEP file, resumes interrupted transfers and verifies checksums. CAD files are not stored in Git.
2. `rm-map-tools index` calls `Index::build` in `crates/step21/src/index.rs`: it memory-maps the file and cuts it into about 4 chunks per thread with `chunk_bounds`.
3. `scan_chunk` in `crates/step21/src/scan.rs` records each entity's ID, type, byte range and outgoing references. `Index::save` writes them to a `.p21idx` sidecar for reuse.
4. `Model::new` in `crates/step21/src/model.rs` derives products, shape representations, the assembly tree, bodies and colors. `inspect` in `crates/rm-map-tools/src/main.rs` prints these and can write JSON.
5. `Splitter::closure` in `crates/step21/src/split.rs` follows references from one product, then adds styles, layers and other entities that point back at it, in up to 6 rounds.
6. `split_package` in `crates/rm-map-tools/src/main.rs` runs products in parallel. It writes `parts/<name>-<id>.stp` with original entity text, except shared lists filtered to the part, plus the `parts.json` manifest.
7. For 2027 maps, `scripts/build_2027_release.py --prepare` runs download, index, inspect and split, then calls `python/p21index.py` and `python/export_source_package.py` for each source.
8. `verify_package` and `verify_simulators` in the same script check the raw packages: file hashes, triangle counts, CAD validation, mesh paths and USD stages.
9. `optimize` then simplifies each visual and collision GLB (1 mm error, 2 mm sampled limit, locked borders) and rebuilds the full map from the parts. `verify_package` runs again on the result.
10. `archive` writes four zip files: CAD, optimized GLB, simulators and viewer. The script also writes `validation-summary.json` and `SHA256SUMS.txt`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/README.md) | Quick start, export formats, Nix shell and links to the guides |
| [`docs/`](https://github.com/hxyulin/rm-map-tools/tree/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/docs) | Guides: `getting-started.md`, `exporting.md`, `simplification.md`, `architecture.md`, `rm2027.md`; Chinese pages in `docs/zh/` |
| [`source/`](https://github.com/hxyulin/rm-map-tools/tree/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/source) | `download.py` and `SOURCES.json`, which lists file names, checksums and download links |
| [`crates/rm-map-tools/src/main.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/rm-map-tools/src/main.rs) | Command line: `index`, `inspect`, `split`, and the `parts.json` manifest |
| [`crates/step21/src/lib.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/step21/src/lib.rs) | Overview of the STEP library layers, with a full worked example |
| [`crates/step21/src/scan.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/step21/src/scan.rs) | Byte-level scanner for STEP entities, strings and comments |
| [`crates/step21/src/index.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/step21/src/index.rs) | `Index`, the memory-mapped entity table, and the `.p21idx` format |
| [`crates/step21/src/model.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/step21/src/model.rs) | `Model`: products, assembly tree, bodies, face colors and bounding boxes |
| [`crates/step21/src/split.rs`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/crates/step21/src/split.rs) | `Splitter`: which entities belong to a part, and how shared lists are filtered |
| [`scripts/build_2027_release.py`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/scripts/build_2027_release.py) | End-to-end 2027 build: prepare, export, simplify, verify and archive |
| [`scripts/build_hierarchy_release.py`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/scripts/build_hierarchy_release.py) | Packages the RMUC 2027 field as one hierarchical STEP file with checksums |
| [`rules/`](https://github.com/hxyulin/rm-map-tools/tree/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/rules) | JSON policies pinned to exact CAD checksums, such as `sources-2027.json` and `hierarchy-rmuc2027.json` |
| [`python/robot_armor.py`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/python/robot_armor.py) | Finds armor plate faces in a robot GLB and exports their mount poses |
| [`python/robot_materials.py`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/python/robot_materials.py) | Assigns display materials to unpainted robot parts by name and size |
| [`python/preview/build_viewer.py`](https://github.com/hxyulin/rm-map-tools/blob/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/python/preview/build_viewer.py) | Packs mesh bundles into one self-contained HTML viewer |
| [`benchmarks/`](https://github.com/hxyulin/rm-map-tools/tree/fe859777e5ee7a311f2a7d7cd1ea9f798a585233/benchmarks) | Dated experiments and review pages; read these only for the history of a decision |

## To run it on your robot

- New map or season: copy an entry in `rules/sources-2027.json` and set `id`, `source` and `source_sha256`; the exporter may need its other fields too. Add the file name, URL and checksum to `source/SOURCES.json`.
- Hierarchical CAD release: supply a policy like `rules/hierarchy-rmuc2027.json`. `scripts/build_hierarchy_release.py` needs its `source_sha256` to match your STEP file, that file listed in `source/SOURCES.json`, and no uncommitted source changes.
- STEP files from other CAD programs: the model targets AP203/AP214 files from Creo and ST-Developer. Check `BODY_TYPES`, `REP_TYPES` and `TOPO_TYPES` in `crates/step21/src/model.rs`.
- Mesh detail: change `error_mm=1`, `sampled_limit_mm=2` and `deviation_samples=512` in `optimize` in `scripts/build_2027_release.py`, then use a fresh work directory.
- Your own robot's armor plates: edit `MODULE_NAME` and the size limits in `identify_armor` in `python/robot_armor.py`. It matches Chinese CAD part names and expects a Y-up GLB in meters.
- Your own robot's materials: edit `classify` and `PALETTE` in `python/robot_materials.py`. The rules use Chinese part names and sizes in mm for specific wheels and armor modules.
- Single road component export: `python/build_vector_component.py` defaults to `red-road-surface/body-3789460` and `rules/roles-rmuc2027-terrain.json`. Pass `--component` and `--roles` for others.

## Worth reusing

- `crates/step21`: a Rust library for indexing and splitting very large STEP files without a CAD kernel. Uses `memmap2`, `rayon`, `memchr` and `thiserror`.
- `crates/step21/src/decode.rs`: small helpers that decode STEP strings, including escaped Chinese names, and read numbers. Needs only `memchr`.
- `frame_from_face` in `python/robot_armor.py`: fits a pose to a thin plate from its points (+x outward, +y width, +z up). Needs only NumPy.
- `triangle_components` in `python/robot_reference_geometry.py`: separates a mesh into connected pieces, welding points on a 1 micron grid. Needs NumPy and SciPy.
- `benchmarks/2026-09-11-mesh-simplification/check_deviation.py`: samples the distance in mm between two mesh packages. Needs VTK, NumPy, SciPy and `python/gltf_scene.py`.

## Watch out

- The code is MIT or Apache-2.0, but the official CAD and all geometry derived from it stay under DJI / RoboMaster terms. See `NOTICE.md` before you share exported models.
- 2027 simulator files hold the source rest pose only: no mechanical joint bindings, joint limits or match controllers. The release checks do not test dynamics or load a target simulator.
- The optimized GLB zip has simplified visual and collision meshes; the simulator and viewer zips keep unsimplified ones. The optimized collision meshes have no convex decomposition, so test contact behavior in your simulator.
- `Index::load` checks only the STEP file's size, not its contents. The sidecar also stores the path as you typed it, so a relative path fails from another folder.
- `split --products` needs exact product names separated by commas. Unknown names are dropped without a warning, and `--limit 0` means no limit.
- The `peak rss` figure is the current memory from `ps`, not the peak. On systems other than Unix it always prints 0.
- Several `benchmarks/` scripts read `../rm-simulator/local-assets/field` and old `out/` folders that are not in this repository, so they will not run from a fresh clone.
- `python/robot_armor.py` reports AM12 modules, but its scoring note keeps the small detector for them. `identify_zhulong` works only for one robot with fixed solid IDs 3, 6, 81 and 82.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
